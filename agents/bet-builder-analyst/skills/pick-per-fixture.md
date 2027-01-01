---
name: pick-per-fixture
description: Choose one pick for each fixture by simulating every option on the list and taking the one that lands most often. Use when given a list of football fixtures to turn into one slip.
---

# Pick one option per fixture

Work through the fixtures one at a time. Do not use the same kind of pick for every game out of habit: test the whole list each time and let the count decide.

## The options list
1. **Player stats:** shots, shots on target
2. **Game stats:** corners, bookings, first-half and second-half picks
3. **Team shots:** shots, shots on target
4. **Double chance**
5. **Overs and unders:** match goals, team goals
6. **1UP, 2UP and win either half**
7. **Combos:** two or more of these in the same game
8. **Handicap spreads**

## For each fixture
1. Make the game file with [set the averages](set-the-averages.md).
2. Get the bookmaker's current price for options from every group on the list.
3. **Drop every option priced below 1.30.**
4. Add the rest to `builders` in the game file, one option per entry with its `odds`. A combo is one entry with several legs.
5. Simulate the fixture 100 times and count how often each option lands:

```sh
python - data/games/FILE.json <<'EOF'
import sys
from betting_model import builder
game = builder.load(sys.argv[1])
sim = builder.simulate(game, 100, seed=1)
rows = [(builder.chance(sim, game, b["legs"]), b["odds"], " + ".join(b["legs"]))
        for b in game["builders"] if b.get("odds", 0) >= 1.30]
for p, odds, legs in sorted(rows, reverse=True):
    print(f"{round(100 * p):>3}/100  {odds:.2f}  {legs}")
EOF
```

6. **Nominate the option at the top:** the one that landed most often. If two tie, the higher price is listed first, so take that one.
7. Put it in the slip and move to the next fixture.

## What the model cannot simulate yet
First-half and second-half picks, 1UP, 2UP, win either half, one team's bookings, and player goals, assists, cards or fouls. Say these were not tested. Do not invent a count, and do not use the bookmaker's chance as if it were a simulation.

## Report it
- A table with one row per fixture: pick, price, count out of 100, and the runner-up.
- The total price, and the chance of the whole slip: multiply the picks' chances, one per game.
- Any fixture where nothing at 1.30 or above could be tested. Leave it out instead of forcing a pick.

## Keep in mind
- 100 runs is a small sample. An option that really lands 75% of the time will often show anything from 67 to 83, so a gap of a few counts is close to a tie.
- Taking the top count each time makes the picks look better than they are. Use the `legs` command (300,000 games) for the chance you report.
- Never call a pick safe, sure or guaranteed. Leave placing the bet to the user.
