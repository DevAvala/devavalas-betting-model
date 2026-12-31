import copy
from pathlib import Path

import numpy as np
import pytest

from betting_model import builder, cli, tennis

GAMES = sorted((Path(__file__).parent.parent / "data" / "games").glob("*.json"))
FOOTBALL = next(p for p in GAMES if "newcastle" in p.name)
BASKETBALL = next(p for p in GAMES if "suns" in p.name)


@pytest.mark.parametrize("path", GAMES, ids=lambda p: p.stem)
def test_every_leg_in_every_game_file_can_be_read(path):
    game = builder.load(path)
    sim = builder.simulate(game, 2000, 1)
    legs = [x for b in game["builders"] for x in b["legs"]]
    legs += [x for group in game.get("legs", {}).values() for x in group]
    for leg in legs:
        assert 0 < builder.leg_hits(sim, game, leg).mean() < 1, leg


def test_football_averages_match_the_inputs():
    game = builder.load(FOOTBALL)
    sim = builder.simulate(game, 300_000, 2)
    for side in ("home", "away"):
        t = game[side]
        for stat, key in (("shots", "shots"), ("sot", "shots_on_target"),
                          ("goals", "goals"), ("corners", "corners")):
            assert sim[t["name"], stat].mean() == pytest.approx(t[key], rel=0.02)
        for name, p in t["players"].items():
            assert sim[name, "shots"].mean() == pytest.approx(p["shots"], rel=0.02)
    assert sim["match", "cards"].mean() == pytest.approx(game["cards"], rel=0.02)


def test_basketball_averages_match_the_inputs():
    game = builder.load(BASKETBALL)
    sim = builder.simulate(game, 300_000, 3)
    assert sim["margin", "home"].mean() == pytest.approx(3.5, abs=0.15)
    assert sim["match", "points"].mean() == pytest.approx(219.5, abs=0.2)
    # Blowout minutes pull player averages down slightly.
    assert sim["Booker", "points"].mean() == pytest.approx(28.5, rel=0.03)


def test_football_counts_are_possible():
    sim = builder.simulate(builder.load(FOOTBALL), 50_000, 4)
    for who in ("Newcastle", "Forest"):
        assert (sim[who, "goals"] <= sim[who, "sot"]).all()
        assert (sim[who, "sot"] <= sim[who, "shots"]).all()
    assert (sim["Barnes", "shots"] <= sim["Newcastle", "shots"]).all()


def test_teammates_compete_for_shots():
    sim = builder.simulate(builder.load(BASKETBALL), 100_000, 5)
    near = np.abs(sim["76ers", "points"] - 108) < 2  # hold the team score steady
    r = np.corrcoef(sim["Maxey", "points"][near], sim["Brown", "points"][near])[0, 1]
    assert r < -0.05


def test_known_prices_are_reproduced():
    game = builder.load(BASKETBALL)
    sim = builder.simulate(game, 400_000, 6)
    a = ["Booker points over 27.5", "Maxey points over 19.5", "Suns points over 109.5"]
    b = ["Booker points over 24.5", "Maxey points over 24.5", "match points over 212.5"]
    assert builder.chance(sim, game, a) == pytest.approx(0.270, abs=0.006)
    assert builder.chance(sim, game, b) == pytest.approx(0.261, abs=0.006)


def test_over_under_and_results_add_up():
    game = builder.load(FOOTBALL)
    sim = builder.simulate(game, 20_000, 7)
    c = lambda *legs: builder.chance(sim, game, legs)
    assert c("match goals over 2.5") + c("match goals under 2.5") == pytest.approx(1)
    assert c("Newcastle win") + c("draw") + c("Forest win") == pytest.approx(1)
    assert c("Newcastle or draw") == pytest.approx(c("Newcastle win") + c("draw"))
    assert c("Forest +0.5") == pytest.approx(c("Forest or draw"))
    assert c("match goals over 2.5", "match goals under 2.5") == 0


def test_same_seed_gives_same_answer_and_input_is_untouched():
    game = builder.load(BASKETBALL)
    before = copy.deepcopy(game)
    kw = dict(runs=2, n=5000, stress=5)
    assert builder.compare(game, game["builders"], **kw) == builder.compare(
        game, game["builders"], **kw)
    assert game == before


def test_return_uses_the_offered_odds():
    game = builder.load(BASKETBALL)
    picks = [{**game["builders"][0], "odds": 4.0}, game["builders"][1]]
    rows = builder.compare(game, picks, runs=2, n=20_000, stress=0)
    priced = [r for r in rows if r["odds"]]
    assert len(priced) == 1
    assert priced[0]["return_per_1"] == pytest.approx(priced[0]["chance"] * 4.0)


def test_search_respects_price_and_uses_two_players():
    found = builder.search(builder.load(BASKETBALL), 3.6, 4.6, n=50_000)
    assert found
    for r in found:
        assert 3.6 <= r["fair_price"] <= 4.6
        assert builder.subject(r["legs"][0]) != builder.subject(r["legs"][1])


@pytest.mark.parametrize("leg", ["Nobody points over 9.5", "Booker points over 25",
                                 "Booker goals over 0.5", "something else"])
def test_bad_legs_are_refused(leg):
    game = builder.load(BASKETBALL)
    sim = builder.simulate(game, 100, 8)
    with pytest.raises(ValueError):
        builder.leg_hits(sim, game, leg)


def test_impossible_team_totals_are_refused():
    game = builder.load(FOOTBALL)
    game["home"]["shots"] = 2.0
    with pytest.raises(ValueError):
        builder.simulate(game, 100, 9)


def test_commands_run(capsys, tmp_path):
    record = tmp_path / "record.csv"
    record.write_text("date,game,legs,chance,result\n2027-01-01,A vs B,x; y,0.25,lost\n")
    assert cli.main(["legs", str(FOOTBALL)]) == 0
    assert cli.main(["search", str(FOOTBALL), "--top", "2"]) == 0
    assert cli.main(["record", str(record)]) == 0
    assert cli.main(["legs", "missing.json"]) == 1
    assert "Fair price" in capsys.readouterr().out


TENNIS = next(p for p in GAMES if "shelton" in p.name)


def tennis_game(**changes):
    game = {k: v for k, v in builder.load(TENNIS).items() if k != "home_win_chance"}
    return {**game, **changes}


def test_tennis_games_are_held_as_often_as_the_maths_says():
    p, q = 0.64, 0.36
    expected = p**4 * (1 + 4 * q + 10 * q**2) + 20 * p**3 * q**3 * p**2 / (p**2 + q**2)
    won, lost = tennis._service_game(np.random.default_rng(1), np.full(400_000, p))
    assert (won > lost).mean() == pytest.approx(expected, abs=0.003)
    assert (won / (won + lost)).min() >= 0
    assert won.sum() / (won + lost).sum() == pytest.approx(p, abs=0.002)


@pytest.mark.parametrize("best_of, tiebreak", [(3, 7), (5, 10)])
def test_tennis_scores_are_possible_and_fair(best_of, tiebreak):
    n = 60_000
    m = tennis.play(np.random.default_rng(2), np.full((2, n), 0.65), best_of, tiebreak)
    assert (m["sets"].max(0) == best_of // 2 + 1).all()
    assert (m["sets"][0] > m["sets"][1]).mean() == pytest.approx(0.5, abs=0.01)
    total, sets = m["games"].sum(0), m["sets"].sum(0)
    assert (total >= 6 * sets).all() and (total <= 13 * sets).all()
    assert (m["tiebreaks"] <= sets).all()


def test_tennis_matches_the_bookmakers_win_chance():
    for wanted in (0.25, 0.84):
        game = tennis_game(home_win_chance=wanted)
        sim = builder.simulate(game, 100_000, 3)
        assert builder.chance(sim, game, ["Shelton win"]) == pytest.approx(wanted, abs=0.012)


def test_tennis_aces_and_double_faults_match_the_inputs():
    game = tennis_game()
    m = builder.simulate(game, 200_000, 4)
    faults = {**game, "home": {**game["home"], "double_fault_rate": 0.072}}
    doubled = builder.simulate(faults, 200_000, 4)["Shelton", "double faults"].mean()
    assert doubled == pytest.approx(2 * m["Shelton", "double faults"].mean(), rel=0.03)
    assert 8 < m["Shelton", "aces"].mean() < 13  # sourced average is about 11


def test_tennis_legs_add_up():
    game = tennis_game()
    sim = builder.simulate(game, 50_000, 5)
    c = lambda *legs: builder.chance(sim, game, legs)
    assert c("Shelton win") + c("Shevchenko win") == pytest.approx(1)
    assert c("Shelton win set 1") + c("Shevchenko win set 1") == pytest.approx(1)
    assert c("Shelton -1.5 sets") == c("Shelton win", "match sets under 2.5")
    assert c("Shelton -1.5 sets") + c("Shevchenko +1.5 sets") == pytest.approx(1)
    assert c("Shelton -3.5") + c("Shevchenko +3.5") == pytest.approx(1)


@pytest.mark.parametrize("change", [{"tour": "itf"}, {"best_of": 4}, {"home_win_chance": 1.2}])
def test_bad_tennis_inputs_are_refused(change):
    with pytest.raises(ValueError):
        builder.simulate(tennis_game(**change), 100, 6)
