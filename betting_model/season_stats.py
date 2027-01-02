"""Team averages from real match stats, for football game files.

Reads season files in the football-data.co.uk layout, one folder per league, as in
https://github.com/datasets/football-datasets (public domain). Each team gets an
attack and a defence rating for every stat, so the averages allow for the opponent.
"""
import csv
import datetime as dt
from pathlib import Path

import numpy as np

COLUMNS = {
    "goals": ("FTHG", "FTAG"), "shots": ("HS", "AS"), "shots_on_target": ("HST", "AST"),
    "corners": ("HC", "AC"), "fouls": ("HF", "AF"),
}
STATS = (*COLUMNS, "cards")
HALF_LIFE = 300  # days until a match counts half as much
PULL = 40        # how strongly a team is pulled towards the league average


def _number(text):
    return int(float(text))


def load(folder, before=None, seasons=3):
    """Matches from the newest season files in a league folder, oldest first.

    `before` is a date such as 2027-01-02. Matches on or after it are left out, so a
    forecast never uses its own result. A red card counts as two cards.
    """
    files = sorted(Path(folder).glob("season-*.csv"), key=_season_start, reverse=True)
    if not files:
        raise ValueError(f"no season-*.csv files in {folder}")
    before = dt.date.fromisoformat(before) if before else dt.date.max
    rows = []
    for path in files:
        with open(path, encoding="utf-8", errors="replace", newline="") as f:
            for r in csv.DictReader(f):
                try:
                    row = {"date": dt.date.fromisoformat(r["Date"]), "season": path.stem,
                           "home": r["HomeTeam"], "away": r["AwayTeam"]}
                    for stat, (h, a) in COLUMNS.items():
                        row[stat] = _number(r[h]), _number(r[a])
                    row["cards"] = (_number(r["HY"]) + 2 * _number(r["HR"]),
                                    _number(r["AY"]) + 2 * _number(r["AR"]))
                except (KeyError, ValueError, TypeError):
                    continue  # a match with missing stats
                if row["date"] < before:
                    rows.append(row)
        if len({r["season"] for r in rows}) == seasons:
            break
    if not rows:
        raise ValueError(f"no usable matches in {folder}")
    return sorted(rows, key=lambda r: r["date"])


def _season_start(path):
    """season-2627.csv -> 2026, season-9900.csv -> 1999."""
    digits = path.stem.split("-")[-1][:2]
    if not digits.isdigit():
        raise ValueError(f"cannot read the season from {path.name}")
    return int(digits) + (1900 if int(digits) >= 90 else 2000)


def team_name(rows, name):
    """Match a team name to the spelling in the files."""
    teams = sorted({r["home"] for r in rows} | {r["away"] for r in rows})
    for t in teams:
        if t.lower() == name.strip().lower():
            return t
    raise ValueError(f"no team called {name!r}. Use one of: {', '.join(teams)}")


def averages(rows, home, away, on=None):
    """Expected numbers for home v away: {stat: (home, away)}."""
    home, away = team_name(rows, home), team_name(rows, away)
    teams = sorted({r["home"] for r in rows} | {r["away"] for r in rows})
    at, n = {t: i for i, t in enumerate(teams)}, len(teams)
    on = dt.date.fromisoformat(on) if on else rows[-1]["date"]
    # one line per team per match: attack, opponent's defence, base level, home boost
    x = np.zeros((2 * len(rows), 2 * n + 2))
    weight = np.empty(len(x))
    for i, r in enumerate(rows):
        h, a = at[r["home"]], at[r["away"]]
        x[2 * i, [h, n + a, 2 * n, 2 * n + 1]] = 1
        x[2 * i + 1, [a, n + h, 2 * n]] = 1
        weight[2 * i:2 * i + 2] = 0.5 ** ((on - r["date"]).days / HALF_LIFE)
    pull = np.diag([float(PULL)] * (2 * n) + [1e-6, 1e-6])
    h, a = at[home], at[away]
    out = {}
    for stat in STATS:
        y = np.array([r[stat] for r in rows], float).ravel()
        b = np.zeros(2 * n + 2)
        b[2 * n] = np.log(max(y.mean(), 0.1))
        for _ in range(50):  # Newton steps for a Poisson fit
            mu = np.exp(np.clip(x @ b, -5, 5))
            step = np.linalg.solve((x.T * (weight * mu)) @ x + pull,
                                   x.T @ (weight * (y - mu)) - pull @ b)
            b += step
            if np.abs(step).max() < 1e-8:
                break
        out[stat] = (float(np.exp(b[2 * n] + b[2 * n + 1] + b[h] + b[n + a])),
                     float(np.exp(b[2 * n] + b[a] + b[n + h])))
    return out


def blend(market, stats, weight=0.25):
    """Mix a bookmaker-implied average with a stats average.

    The default leans on the bookmaker, whose line also knows the team news. The
    0.25 is a judgement, not a tested figure.
    """
    if not 0 <= weight <= 1:
        raise ValueError("weight must be between 0 and 1")
    return (1 - weight) * market + weight * stats


def record(rows, team, stat, side, line, against=False):
    """How often a team went over or under a line this season: (landed, games)."""
    if stat not in STATS:
        raise ValueError(f"stat must be one of {', '.join(STATS)}")
    if side not in ("over", "under"):
        raise ValueError("side must be over or under")
    team, latest = team_name(rows, team), rows[-1]["season"]
    values = [r[stat][(r["home"] != team) != against] for r in rows
              if r["season"] == latest and team in (r["home"], r["away"])]
    landed = sum(v > line if side == "over" else v < line for v in values)
    return landed, len(values)
