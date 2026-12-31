"""Basketball simulator: spread and total first, then player stats that follow.

Players score more when their team does, teammates compete for the same shots,
and starters lose minutes in blowouts.
"""
import numpy as np

MARGIN_SD = 12.5
TOTAL_SD = 18.0
SHOT_SHARING = -0.15  # correlation between teammates' scoring; an estimate
BLOWOUT = 20
BLOWOUT_MINUTES = 0.93


def simulate(game, n, seed):
    """Return {(subject, stat): array of n simulated values}."""
    rng = np.random.default_rng(seed)
    home, away = game["home"], game["away"]
    margin = rng.normal(game["home_margin"], MARGIN_SD, n)
    total = rng.normal(game["total"], TOTAL_SD, n)
    minutes = np.where(np.abs(margin) > BLOWOUT, BLOWOUT_MINUTES, 1.0)
    out = {("margin", "home"): margin, ("match", "points"): total}
    for team, points, expected in (
        (home, (total + margin) / 2, (game["total"] + game["home_margin"]) / 2),
        (away, (total - margin) / 2, (game["total"] - game["home_margin"]) / 2),
    ):
        out[team["name"], "points"] = points
        pace = np.clip(points / expected, 0.05, None)
        players = team.get("players", {})
        k = len(players)
        if not k:
            continue
        cov = np.full((k, k), SHOT_SHARING) + np.eye(k) * (1 - SHOT_SHARING)
        nights = rng.multivariate_normal(np.zeros(k), cov, n).T
        for night, (name, p) in zip(nights, players.items()):
            sd = p.get("swing", 0.30)
            hot = np.exp(sd * night - sd**2 / 2)
            if "points" in p:
                out[name, "points"] = np.round(p["points"] * pace * minutes * hot)
            if "threes" in p:
                out[name, "threes"] = rng.poisson(p["threes"] * pace * minutes * hot)
            for stat, follow in (("assists", pace), ("rebounds", 1.0)):
                if stat in p:
                    luck = rng.gamma(14, 1 / 14, n)
                    out[name, stat] = rng.poisson(p[stat] * follow * minutes * luck)
    return out


def vary(game, rng):
    """Copy of the game with its uncertain inputs nudged, for stress tests."""
    g = {
        **game,
        "home_margin": game["home_margin"] + rng.normal(0, 1.5),
        "total": game["total"] + rng.normal(0, 3),
    }
    for side in ("home", "away"):
        players = {}
        for name, p in game[side].get("players", {}).items():
            level = rng.lognormal(0, 0.07)
            players[name] = {k: v if k == "swing" else v * level for k, v in p.items()}
        g[side] = {**game[side], "players": players}
    return g
