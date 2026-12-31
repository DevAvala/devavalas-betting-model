"""Tennis simulator: points on serve -> games -> sets -> match, plus aces and
double faults.

Each player's chance of winning a point on serve comes from their own serving
and the opponent's returning. Everything else follows from the scoring rules.
Settings were fitted to 2022-2024 tour matches; see docs/TENNIS_TEST.md.
"""
import functools

import numpy as np

# How far serve points won stray from expected on the day.
FORM = {"atp": 0.048, "wta": 0.054}
SEESAW = -0.6  # when one player is above their level, the other is usually below
# How much ace and double fault rates vary between matches, beyond chance.
ACE_LUCK = {"atp": 0.35, "wta": 0.50}
FAULT_LUCK = {"atp": 0.30, "wta": 0.30}
# How closely those rates follow how well the player serves on the day.
ACE_FORM, FAULT_FORM = 0.8, -0.4


def serve_chances(game):
    """Expected share of serve points won by each player in this match."""
    home, away = game["home"], game["away"]
    returns = 1 - game["tour_serve_points_won"]  # what an average returner wins
    return tuple(
        a["serve_points_won"] - (b["return_points_won"] - returns)
        for a, b in ((home, away), (away, home))
    )


def _service_game(rng, p):
    """Points won and lost by the server in one ordinary game."""
    q = 1 - p
    u = rng.random(p.size)
    ends = np.cumsum([p**4, 4 * p**4 * q, 10 * p**4 * q**2,
                      q**4, 4 * q**4 * p, 10 * q**4 * p**2], axis=0)
    kind = (u >= ends).sum(0)  # 0-2 held, 3-5 broken, 6 went to deuce
    won = np.array([4, 4, 4, 0, 1, 2, 3])[kind]
    lost = np.array([0, 1, 2, 4, 4, 4, 3])[kind]
    deuce = np.flatnonzero(kind == 6)
    if deuce.size:
        p, q = p[deuce], q[deuce]
        settled = p**2 + q**2  # chance that the next two points end the game
        level = rng.geometric(settled) - 1
        held = rng.random(deuce.size) < p**2 / settled
        won[deuce] += level + 2 * held
        lost[deuce] += level + 2 * ~held
    return won, lost


def play(rng, serve, best_of, final_set_tiebreak=7):
    """Play one match for each entry of serve = (home chances, away chances)."""
    p = np.array(serve, dtype=float)
    n = p.shape[1]
    if not ((p > 0) & (p < 1)).all():
        raise ValueError("serve points won must be between 0 and 1")
    games, sets, breaks, won, lost = (np.zeros((2, n), int) for _ in range(5))
    tiebreaks, first_set = np.zeros(n, int), np.zeros(n, int)
    server = rng.integers(0, 2, n)
    need = best_of // 2 + 1
    for number in range(best_of):
        live = np.flatnonzero(sets.max(0) < need)
        score = np.zeros((2, n), int)
        for _ in range(12):
            if not live.size:
                break
            s = server[live]
            w, l = _service_game(rng, p[s, live])
            held = w > l
            won[s, live] += w
            lost[s, live] += l
            breaks[1 - s, live] += ~held
            score[np.where(held, s, 1 - s), live] += 1
            server[live] = 1 - s
            a, b = score[:, live]
            live = live[(np.maximum(a, b) < 6) | (np.abs(a - b) < 2)]
        live = live[(score[:, live] == 6).all(0)]
        tiebreaks[live] += 1
        first = server[live]
        target = final_set_tiebreak if number == best_of - 1 else 7
        points, k, at = np.zeros((2, live.size), int), 0, np.arange(live.size)
        while at.size:
            s = first[at] ^ ((k + 1) // 2 % 2)  # one serve, then two each
            i = live[at]
            hit = rng.random(at.size) < p[s, i]
            won[s, i] += hit
            lost[s, i] += ~hit
            points[np.where(hit, s, 1 - s), at] += 1
            a, b = points[:, at]
            at, k = at[(np.maximum(a, b) < target) | (np.abs(a - b) < 2)], k + 1
        score[points.argmax(0), live] += 1
        server[live] = 1 - first
        played = score.any(0)
        games += score
        sets[0] += played & (score[0] > score[1])
        sets[1] += played & (score[1] > score[0])
        if number == 0:
            first_set = np.sign(score[0] - score[1])
    return {"games": games, "sets": sets, "breaks": breaks, "won": won, "lost": lost,
            "tiebreaks": tiebreaks, "first_set": first_set}


def day_form(rng, expected, tour):
    """Each player's serve chances on the day, for arrays of expected chances."""
    z = rng.standard_normal((2, len(expected[0])))
    z[1] = SEESAW * z[0] + np.sqrt(1 - SEESAW**2) * z[1]
    return np.clip(np.asarray(expected) + FORM[tour] * z, 0.2, 0.95)


def rare_points(rng, rate, luck, link, form, points, share):
    """Aces (from serve points won) or double faults (from serve points lost)."""
    z = link * form + np.sqrt(1 - link**2) * rng.standard_normal(points.size)
    rate = rate * np.exp(luck * z - luck**2 / 2)
    return rng.binomial(points, np.clip(rate / share, 0, 1))


def _format(game):
    tour, best_of = str(game.get("tour", "")).lower(), game.get("best_of", 3)
    if tour not in FORM:
        raise ValueError("tour must be atp or wta")
    if best_of not in (3, 5):
        raise ValueError("best_of must be 3 or 5")
    return tour, best_of, game.get("final_set_tiebreak", 7)


@functools.lru_cache(maxsize=256)
def _gap(first, second, wanted, tour, best_of, final_set_tiebreak):
    """Shift in serve chances that gives the first player the wanted win chance."""
    low, high, n = -0.2, 0.2, 40_000
    for step in range(11):
        middle = (low + high) / 2
        rng = np.random.default_rng(step)
        p = day_form(rng, [np.full(n, first + middle), np.full(n, second - middle)], tour)
        sets = play(rng, p, best_of, final_set_tiebreak)["sets"]
        if (sets[0] > sets[1]).mean() < wanted:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def anchor(game):
    """Copy of the game with serving moved to match home_win_chance, if given."""
    wanted = game.get("home_win_chance")
    if wanted is None:
        return game
    if not 0.03 <= wanted <= 0.97:
        raise ValueError("home_win_chance must be between 0.03 and 0.97")
    shift = _gap(*serve_chances(game), wanted, *_format(game))
    g = {k: v for k, v in game.items() if k != "home_win_chance"}
    for side, sign in (("home", 1), ("away", -1)):
        won = game[side]["serve_points_won"] + sign * shift
        g[side] = {**game[side], "serve_points_won": won}
    return g


def simulate(game, n, seed):
    """Return {(subject, stat): array of n simulated values}."""
    tour, best_of, final_set_tiebreak = _format(game)
    game = anchor(game)
    expected = serve_chances(game)
    if not all(0.35 < x < 0.9 for x in expected):
        raise ValueError("serve points won come out at "
                         f"{expected[0]:.2f} and {expected[1]:.2f}; check the inputs")
    rng = np.random.default_rng(seed)
    p = day_form(rng, [np.full(n, x) for x in expected], tour)
    m = play(rng, p, best_of, final_set_tiebreak)
    out = {}
    for i, side in enumerate(("home", "away")):
        player = game[side]
        name = player["name"]
        form = (p[i] - expected[i]) / FORM[tour]
        for stat in ("games", "sets", "breaks"):
            out[name, stat] = m[stat][i]
        if "ace_rate" in player:
            out[name, "aces"] = rare_points(
                rng, player["ace_rate"], ACE_LUCK[tour], ACE_FORM, form, m["won"][i], p[i])
        if "double_fault_rate" in player:
            out[name, "double faults"] = rare_points(
                rng, player["double_fault_rate"], FAULT_LUCK[tour], FAULT_FORM, form,
                m["lost"][i], 1 - p[i])
    home, away = game["home"]["name"], game["away"]["name"]
    for stat in ("games", "sets", "breaks", "aces", "double faults"):
        if (home, stat) in out and (away, stat) in out:
            out["match", stat] = out[home, stat] + out[away, stat]
    out["match", "tie-breaks"] = m["tiebreaks"]
    # Handicaps use games; the winner is decided on sets.
    out["margin", "home"] = out[home, "games"] - out[away, "games"]
    out["set margin", "home"] = out[home, "sets"] - out[away, "sets"]
    out["first set", "home"] = m["first_set"]
    return out


def vary(game, rng):
    """Copy of the game with its uncertain inputs nudged, for stress tests."""
    game = anchor(game)
    g = {**game}
    for side in ("home", "away"):
        player = {**game[side]}
        for key in ("serve_points_won", "return_points_won"):
            player[key] += rng.normal(0, 0.01)
        for key in ("ace_rate", "double_fault_rate"):
            if key in player:
                player[key] *= rng.lognormal(0, 0.10)
        g[side] = player
    return g
