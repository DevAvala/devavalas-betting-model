---
name: football-research
description: Find the team and player numbers a football game file needs. Use before building or pricing any football bet builder.
---

# Football research

## 1. Confirm the game
- Exact teams, competition, date and kick-off time.
- Use pre-game information only. If the game has started, say so and stop.

## 2. Team numbers
**For the Premier League, La Liga, Serie A, Ligue 1 or Bundesliga, run this first.** It gives expected goals, shots, shots on target, corners, fouls and cards from real match stats:

```sh
git clone --depth 1 https://github.com/datasets/football-datasets ../football-datasets   # once
git -C ../football-datasets pull                                                         # each time
python -m betting_model stats ../football-datasets/datasets/la-liga Espanol Barcelona --date 2027-01-02
```

- The folders are `premier-league`, `la-liga`, `serie-a`, `ligue-1` and `bundesliga`.
- If a name is refused, pick the right spelling from the list it prints.
- Check the date of the last match it used. If it is more than two weeks old and the league was not on a break, say so.
- Add `--line corners 4.5` to see how often each team went over a line this season, or `--json` for a game file.

For other leagues, or anything missing, collect these per game for both sides, home and away separately if you can:
- Shots for and against
- Shots on target for and against
- Goals and expected goals (xG), for and against
- Corners for and against

Then find the referee's average cards and both teams' card averages.

## 3. Player numbers
For each attacker you may use:
- Shots per game, and shots on target per game
- Minutes per game, and whether they are expected to start
- Penalties and free kicks, if they take them

On-target rate = shots on target ÷ shots.

## 4. Team news
Follow [line-up and odds checks](lineup-and-odds-checks.md).

## 5. Hand over
Give the analyst every number with its source link and date. List what you could not find. **Never fill a gap with an invented number.**

Next: [set the averages](../../bet-builder-analyst/skills/set-the-averages.md).
