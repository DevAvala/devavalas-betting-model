"""Command line: legs, compare, search and record."""
import argparse
import csv
import json
import sys

from . import builder


def _pct(x):
    return f"{100 * x:.1f}%"


def _legs(args):
    game = builder.load(args.game)
    sim = builder.simulate(game, 300_000, args.seed)
    legs = list(game.get("legs", {}).get("players", [])) + list(
        game.get("legs", {}).get("general", []))
    for b in game.get("builders", []):
        legs += [x for x in b["legs"] if x not in legs]
    print(f"{'Chance':>7} {'Fair price':>11}  Leg")
    for leg in legs:
        p = builder.chance(sim, game, [leg])
        print(f"{_pct(p):>7} {(1 / p if p else float('inf')):>11.2f}  {leg}")


def _compare(args):
    game = builder.load(args.game)
    rows = builder.compare(game, game.get("builders", []), seed=args.seed)
    if args.json:
        print(json.dumps(rows, indent=2))
        return
    print(f"{game['name']} ({game['date']}): 10 runs of 100,000 games\n")
    for i, r in enumerate(rows, 1):
        print(f"{i}. " + " + ".join(r["legs"]))
        print(f"   chance {_pct(r['chance'])} (runs {_pct(r['low_run'])} to {_pct(r['high_run'])})"
              f" | fair price {r['fair_price']:.2f} | won {r['runs_won']}/10 runs")
        print(f"   if the inputs are off: {_pct(r['stress_low'])} to {_pct(r['stress_high'])}")
        if r["odds"]:
            verdict = "at or above fair price" if r["return_per_1"] >= 1 else "BELOW fair price"
            print(f"   offered {r['odds']:.2f}: {verdict}, average return "
                  f"{r['return_per_1']:.2f} per 1.00 staked")
    print("\nThese are estimates. The range matters more than small gaps between builders.")


def _search(args):
    game = builder.load(args.game)
    found = builder.search(game, args.min, args.max, seed=args.seed)
    print(f"{len(found)} builders with a fair price of {args.min} to {args.max}. "
          "Sorted by how much the legs help each other.\n")
    for r in found[: args.top]:
        print(f"{_pct(r['chance']):>6}  fair {r['fair_price']:.2f}  help x{r['help']:.2f}  "
              + " + ".join(r["legs"]))


def _record(args):
    with open(args.file, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    expected = sum(float(r["chance"]) for r in rows)
    won = sum(r["result"] == "won" for r in rows)
    games = len({r["game"] for r in rows})
    print(f"{len(rows)} builders from {games} game(s): {won} won, model expected {expected:.1f}.")
    print("Builders from the same game win and lose together, so count games, not builders.")
    if games < 50:
        print(f"{games} game(s) is far too few to judge the model.")


def main(argv=None):
    p = argparse.ArgumentParser(prog="betting_model", description=__doc__)
    sub = p.add_subparsers(required=True)
    for name, fn, text in (("legs", _legs, "chance of every leg on its own"),
                           ("compare", _compare, "price the builders saved in a game file"),
                           ("search", _search, "find builders in a price range")):
        s = sub.add_parser(name, help=text)
        s.add_argument("game")
        s.add_argument("--seed", type=int, default=1000)
        s.set_defaults(run=fn)
        if name == "compare":
            s.add_argument("--json", action="store_true")
        if name == "search":
            s.add_argument("--min", type=float, default=3.6)
            s.add_argument("--max", type=float, default=4.6)
            s.add_argument("--top", type=int, default=15)
    s = sub.add_parser("record", help="compare past picks with what the model expected")
    s.add_argument("file", nargs="?", default="results/track_record.csv")
    s.set_defaults(run=_record)
    args = p.parse_args(argv)
    try:
        args.run(args)
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
