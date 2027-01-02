---
name: set-the-averages
description: Turn researched stats into the expected numbers for one game and write the game file. Use after research and before running the model.
---

# Set the averages

This step matters most. More simulations cannot fix a wrong average.

## Football
**For the Premier League, La Liga, Serie A, Ligue 1 or Bundesliga, start with the `stats` command** in [football research](../../game-researcher/skills/football-research.md). It already allows for the opponent, so skip step 1. Where the bookmaker has a line for the same stat, mix the two: 25% stats, 75% the average that fits the bookmaker's line (`season_stats.blend`). That split is a judgement, so say so in `notes`.

1. **Team shots, shots on target, goals, corners and fouls:** blend what the team makes with what the opponent allows. Halfway between the two is a fair start.
2. **Goals:** lean on xG more than recent scorelines.
3. **Players:** start from their season average, then adjust for expected minutes and the opponent.
4. **Cards:** blend the referee's average with both teams' averages.

## Basketball
1. **Spread and total:** use the bookmaker's lines.
2. **Players:** start from the season average. Move it towards recent form only when there is a reason, such as a missing teammate or more minutes.
3. **Swing:** about 0.25 for a steady main scorer, about 0.35 for a streaky or lower-usage player. These are estimates.

## Tennis
1. **Serve and return points won:** use the last 12 months, on this surface if there are enough matches. The model combines each player's serve with the opponent's return.
2. **Tour average:** use the figure for the surface from [model settings](../references/model-settings.md).
3. **Win chance:** set `home_win_chance` from the bookmaker's prices. Season averages ignore who the player faced, so this matters.
   - Chance = (1 ÷ first price) ÷ (1 ÷ first price + 1 ÷ second price)
   - For 1.50 and 2.60: 0.667 ÷ (0.667 + 0.385) = 0.63
4. **Aces and double faults:** use the rate per serve point. Raise or lower the ace rate a little if the opponent allows many or few.

If you use the bookmaker's win chance, the model cannot tell you that the winner's price is wrong. Use it for the other legs and for combinations.

## Keep it honest
- Keep adjustments small and write the reason under `notes`.
- Mark every guess as a guess.
- Do not change an average to make a favourite bet look better.
- Do not use anything that happened after the game started.

## Write the file
Copy the closest file in `data/games/` and follow the [game file format](../references/game-file-format.md).

Next: [price bet builders](price-bet-builders.md).
