import copy
import csv
import itertools
from pathlib import Path

import numpy as np
import pytest

from betting_model import builder, cli, season_stats

GAME = next((Path(__file__).parent.parent / "data" / "games").glob("*newcastle*.json"))
HEADER = ("Date HomeTeam AwayTeam FTHG FTAG HS AS HST AST HF AF HC AC HY AY HR AR").split()
CORNERS = {"Strong": 8, "Good": 6, "Fair": 5, "Weak": 3}


@pytest.fixture
def league(tmp_path):
    """Two made-up seasons in which each team has its own known corner rate."""
    rng = np.random.default_rng(1)
    for year in (25, 26):
        with open(tmp_path / f"season-{year}{year + 1}.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(HEADER)
            pairs = list(itertools.permutations(CORNERS, 2)) * 6
            for i, (h, a) in enumerate(pairs):
                date = f"20{year}-{8 + i // 28:02d}-{i % 28 + 1:02d}"
                w.writerow([date, h, a, 1, 1, 12, 10, 4, 3, 11, 12,
                            rng.poisson(CORNERS[h]), rng.poisson(CORNERS[a]), 2, 1, 0, 1])
    return tmp_path


def test_averages_find_the_real_rates(league):
    rows = season_stats.load(league)
    avg = season_stats.averages(rows, "Strong", "Weak")
    assert avg["corners"][0] == pytest.approx(8, rel=0.15)
    assert avg["corners"][1] == pytest.approx(3, rel=0.25)
    assert avg["shots"] == pytest.approx((12, 10), rel=0.01)
    assert avg["cards"] == pytest.approx((2, 3), rel=0.01)  # a red counts as two


def test_no_match_on_or_after_the_date_is_used(league):
    rows = season_stats.load(league, before="2026-09-01")
    assert max(r["date"] for r in rows).isoformat() == "2026-08-28"
    assert {r["season"] for r in rows} == {"season-2526", "season-2627"}
    early = season_stats.load(league, before="2026-02-01")
    assert {r["season"] for r in early} == {"season-2526"}


def test_matches_with_missing_stats_are_skipped(league):
    path = league / "season-2627.csv"
    with open(path, "a") as f:
        f.write("2026-12-01,Strong,Weak,1,1,,,4,3,11,12,5,5,2,1,0,1\n")
    assert str(season_stats.load(league)[-1]["date"]) < "2026-12-01"


def test_record_counts_this_season_only(league):
    rows = season_stats.load(league)
    now = [r for r in rows if r["season"] == "season-2627"]
    for team in CORNERS:
        made = [r["corners"][r["away"] == team] for r in now if team in (r["home"], r["away"])]
        faced = [r["corners"][r["home"] == team] for r in now if team in (r["home"], r["away"])]
        assert season_stats.record(rows, team, "corners", "over", 4.5) == (
            sum(x > 4.5 for x in made), 36)
        assert season_stats.record(rows, team, "corners", "under", 4.5, against=True) == (
            sum(x < 4.5 for x in faced), 36)


def test_blend_sits_between_the_two():
    assert season_stats.blend(6, 4) == pytest.approx(5.5)
    assert season_stats.blend(6, 4, weight=0) == 6
    with pytest.raises(ValueError):
        season_stats.blend(6, 4, weight=2)


def test_bad_names_and_folders_are_refused(league, tmp_path_factory):
    with pytest.raises(ValueError, match="Strong"):
        season_stats.averages(season_stats.load(league), "Nobody", "Weak")
    with pytest.raises(ValueError):
        season_stats.load(tmp_path_factory.mktemp("empty"))


def test_stats_command(league, capsys):
    args = ["stats", str(league), "strong", "Weak", "--date", "2026-12-31"]
    assert cli.main(args + ["--line", "corners", "4.5"]) == 0
    out = capsys.readouterr().out
    assert "Strong vs Weak" in out and "of 36" in out
    assert cli.main(args + ["--json"]) == 0
    assert '"shots_on_target"' in capsys.readouterr().out
    assert cli.main(["stats", str(league), "Nobody", "Weak"]) == 1


def test_fouls_are_optional_and_leave_other_numbers_alone():
    game = builder.load(GAME)
    plain = builder.simulate(game, 50_000, 1)
    extra = copy.deepcopy(game)
    extra["home"]["fouls"], extra["away"]["fouls"] = 11.0, 12.5
    sim = builder.simulate(extra, 50_000, 1)
    assert ("match", "fouls") not in plain
    for key, values in plain.items():
        assert (values == sim[key]).all()
    assert sim["match", "fouls"].mean() == pytest.approx(23.5, rel=0.01)
    assert 0 < builder.chance(sim, extra, ["match fouls over 22.5"]) < 1
