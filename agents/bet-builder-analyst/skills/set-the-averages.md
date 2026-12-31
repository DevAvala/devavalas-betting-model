---
name: set-the-averages
description: Turn researched stats into the expected numbers for one game and write the game file. Use after research and before running the model.
---

# Set the averages

This step matters most. More simulations cannot fix a wrong average.

## Football
1. **Team shots, shots on target, goals and corners:** blend what the team makes with what the opponent allows. Halfway between the two is a fair start.
2. **Goals:** lean on xG more than recent scorelines.
3. **Players:** start from their season average, then adjust for expected minutes and the opponent.
4. **Cards:** blend the referee's average with both teams' averages.

## Basketball
1. **Spread and total:** use the bookmaker's lines.
2. **Players:** start from the season average. Move it towards recent form only when there is a reason, such as a missing teammate or more minutes.
3. **Swing:** about 0.25 for a steady main scorer, about 0.35 for a streaky or lower-usage player. These are estimates.

## Keep it honest
- Keep adjustments small and write the reason under `notes`.
- Mark every guess as a guess.
- Do not change an average to make a favourite bet look better.
- Do not use anything that happened after the game started.

## Write the file
Copy the closest file in `data/games/` and follow the [game file format](../references/game-file-format.md).

Next: [price bet builders](price-bet-builders.md).
