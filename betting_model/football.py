"""Football simulator: shots -> shots on target -> goals, plus corners, cards and fouls.

Everything is drawn together for each simulated match, so legs that help or
hurt each other are priced correctly instead of being multiplied.
"""
import numpy as np

SWING = 0.18  # how much one side's attacking pressure varies from match to match


def _gamma(rng, shape, n):
    """Random multiplier with mean 1. A lower shape means more variation."""
    return rng.gamma(shape, 1 / shape, n)


def simulate(game, n, seed):
    """Return {(subject, stat): array of n simulated values}."""
    rng = np.random.default_rng(seed)
    home, away = game["home"], game["away"]
    h = rng.normal(0, SWING, n)
    a = -0.5 * h + rng.normal(0, SWING, n)  # one side on top trims the other
    pressure = {
        "home": np.exp(h - SWING**2 / 2),
        "away": np.exp(a - 1.25 * SWING**2 / 2),
    }
    out = {}
    for side, team in (("home", home), ("away", away)):
        push = pressure[side]
        players = team.get("players", {})
        other_shots = team["shots"] - sum(p["shots"] for p in players.values())
        other_sot = team["shots_on_target"] - sum(
            p["shots"] * p["on_target_rate"] for p in players.values()
        )
        if other_shots <= 0 or not 0 <= other_sot <= other_shots:
            raise ValueError(f"{team['name']}: player shots do not fit the team totals")
        shots = rng.poisson(other_shots * push)
        sot = rng.binomial(shots, other_sot / other_shots)
        for name, p in players.items():
            taken = rng.poisson(p["shots"] * push * _gamma(rng, 8, n))
            on_target = rng.binomial(taken, p["on_target_rate"])
            out[name, "shots"], out[name, "sot"] = taken, on_target
            shots, sot = shots + taken, sot + on_target
        conversion = team["goals"] / team["shots_on_target"]
        if not 0 <= conversion <= 1:
            raise ValueError(f"{team['name']}: goals cannot exceed shots on target")
        out[team["name"], "shots"], out[team["name"], "sot"] = shots, sot
        out[team["name"], "goals"] = rng.binomial(sot, conversion)
        out[team["name"], "corners"] = rng.poisson(
            team["corners"] * (0.5 + 0.5 * push) * _gamma(rng, 25, n)
        )
    for stat in ("shots", "sot", "goals", "corners"):
        out["match", stat] = out[home["name"], stat] + out[away["name"], stat]
    out["match", "cards"] = rng.poisson(game["cards"] * _gamma(rng, 15, n))
    out["margin", "home"] = out[home["name"], "goals"] - out[away["name"], "goals"]
    if "fouls" in home and "fouls" in away:  # optional, and last so other draws don't move
        for team in (home, away):
            out[team["name"], "fouls"] = rng.poisson(team["fouls"] * _gamma(rng, 68, n))
        out["match", "fouls"] = out[home["name"], "fouls"] + out[away["name"], "fouls"]
    return out


def vary(game, rng):
    """Copy of the game with its uncertain inputs nudged, for stress tests."""
    g = {**game, "cards": game["cards"] * rng.lognormal(0, 0.10)}
    for side in ("home", "away"):
        team = {**game[side]}
        level = rng.lognormal(0, 0.08)  # moves shots, on target and goals together
        for key in ("shots", "shots_on_target", "goals"):
            team[key] = team[key] * level
        team["corners"] = team["corners"] * rng.lognormal(0, 0.08)
        if "fouls" in team:
            team["fouls"] = team["fouls"] * rng.lognormal(0, 0.08)
        team["players"] = {
            k: {**p, "shots": p["shots"] * level * rng.lognormal(0, 0.10)}
            for k, p in team.get("players", {}).items()
        }
        g[side] = team
    return g
