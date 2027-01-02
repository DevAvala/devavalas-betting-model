"""Read legs written in plain words, then price and compare bet builders."""
import itertools
import json
import re

import numpy as np

from . import basketball, football, tennis

SPORTS = {"football": football, "basketball": basketball, "tennis": tennis}
STATS = {
    "shots on target": "sot", "sot": "sot", "shots": "shots", "goals": "goals",
    "corners": "corners", "cards": "cards", "fouls": "fouls", "points": "points",
    "rebounds": "rebounds", "assists": "assists", "threes": "threes",
    "games": "games", "sets": "sets", "aces": "aces", "double faults": "double faults",
    "breaks": "breaks", "tie-breaks": "tie-breaks",
}
_LINE = re.compile(
    r"^(?P<who>.+?) (?P<stat>%s) (?P<side>over|under) (?P<line>\d+(?:\.\d+)?)$"
    % "|".join(sorted(STATS, key=len, reverse=True)),
    re.I,
)


def load(path):
    with open(path, encoding="utf-8") as f:
        game = json.load(f)
    if game.get("sport") not in SPORTS:
        raise ValueError(f"sport must be one of {sorted(SPORTS)}")
    return game


def simulate(game, n, seed):
    return SPORTS[game["sport"]].simulate(game, n, seed)


def subject(leg):
    """Who the leg is about, so a builder doesn't use one player twice."""
    m = _LINE.match(leg.strip())
    return m["who"].lower() if m else leg.strip().lower()


def leg_hits(sim, game, leg):
    """True/False for each simulated game. Examples:

    Barnes shots over 1.5 | match corners over 8.5 | both teams to score
    Phoenix Suns win | Arsenal or draw | Phoenix Suns -3.5
    Sinner aces over 7.5 | Sinner -3.5 (games) | Sinner -1.5 sets | Sinner win set 1
    """
    text = leg.strip()
    m = _LINE.match(text)
    if m:
        key = m["stat"].lower()
        names = {k[0].lower(): k[0] for k in sim}
        who = names.get(m["who"].lower())
        if (who, STATS[key]) not in sim:
            raise ValueError(f"no simulated numbers for: {leg!r}")
        line = float(m["line"])
        if line == int(line):
            raise ValueError(f"use a half line such as {int(line)}.5 in {leg!r}")
        values = sim[who, STATS[key]]
        return values > line if m["side"].lower() == "over" else values < line
    low = text.lower()
    home, away = game["home"]["name"], game["away"]["name"]
    margin = sim["margin", "home"]
    if low == "both teams to score" and game["sport"] == "football":
        return (sim[home, "goals"] > 0) & (sim[away, "goals"] > 0)
    if low == "draw" and game["sport"] == "football":
        return margin == 0
    winner = sim.get(("set margin", "home"), margin)  # tennis is won on sets
    for name, sign in ((home, 1), (away, -1)):
        lead = sign * margin
        if low == f"{name} win".lower():
            return sign * winner > 0
        if game["sport"] == "tennis":
            if low == f"{name} win set 1".lower():
                return sign * sim["first set", "home"] > 0
            m = re.match(re.escape(name) + r" ([+-]\d+\.5) sets$", text, re.I)
            if m:
                return sign * winner + float(m[1]) > 0
        if low == f"{name} or draw".lower() and game["sport"] == "football":
            return lead >= 0
        m = re.match(re.escape(name) + r" ([+-]\d+\.5)$", text, re.I)
        if m:
            return lead + float(m[1]) > 0
    raise ValueError(f"cannot read leg: {leg!r}")


def chance(sim, game, legs):
    """Share of simulated games in which every leg lands together."""
    return float(np.logical_and.reduce([leg_hits(sim, game, x) for x in legs]).mean())


def compare(game, builders, runs=10, n=100_000, stress=100, seed=1000):
    """Price builders over several runs and under uncertain inputs."""
    if not builders:
        raise ValueError("this game has no builders; add some or use the search command")
    sims = [simulate(game, n, seed + i) for i in range(runs)]
    table = np.array([[chance(s, game, b["legs"]) for s in sims] for b in builders])
    wins = np.bincount(table.argmax(0), minlength=len(builders))
    rng = np.random.default_rng(seed)
    vary = SPORTS[game["sport"]].vary
    tests = np.empty((stress, len(builders)))
    for i in range(stress):
        g = vary(game, rng)
        s = simulate(g, 20_000, seed + 10_000 + i)
        tests[i] = [chance(s, g, b["legs"]) for b in builders]
    rows = []
    for i, b in enumerate(builders):
        p = float(table[i].mean())
        row = {
            "legs": b["legs"], "chance": p, "low_run": float(table[i].min()),
            "high_run": float(table[i].max()), "fair_price": 1 / p if p else float("inf"),
            "runs_won": int(wins[i]), "odds": b.get("odds"),
        }
        if stress:
            row["stress_low"], row["stress_high"] = map(
                float, np.quantile(tests[:, i], [0.1, 0.9])
            )
        if row["odds"]:
            row["return_per_1"] = p * row["odds"]
        rows.append(row)
    return sorted(rows, key=lambda r: -r["chance"])


def search(game, low, high, n=300_000, seed=99):
    """All builders (two player legs + one general leg) in a fair-price range."""
    if not 1 < low <= high:
        raise ValueError("prices must satisfy 1 < min <= max")
    legs = game.get("legs", {})
    if not legs.get("players") or not legs.get("general"):
        raise ValueError("this game needs legs.players and legs.general to search")
    sim = simulate(game, n, seed)
    hits = {x: leg_hits(sim, game, x) for x in legs["players"] + legs["general"]}
    found = []
    for a, b in itertools.combinations(legs["players"], 2):
        if subject(a) == subject(b):
            continue
        both = hits[a] & hits[b]
        for g in legs["general"]:
            p = float((both & hits[g]).mean())
            if p and low <= 1 / p <= high:
                separate = hits[a].mean() * hits[b].mean() * hits[g].mean()
                found.append({"legs": [a, b, g], "chance": p, "fair_price": 1 / p,
                              "help": float(p / separate)})
    return sorted(found, key=lambda r: -r["help"])
