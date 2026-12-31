---
slug: find-target-odds
title: Find a bet builder near a target price
steps:
- description: Use the game's file in data/games/. If there is none, do the first two steps of build-bet-builder.
  agent_slug: game-researcher
  format_guide: "The game file used and when its numbers were last checked."
- description: Run the search command with --max set to the target price and --min a little lower. A builder offered at the target is only good value if its fair price is lower than the target.
  agent_slug: bet-builder-analyst
  format_guide: "Up to 10 builders with chance and fair price."
- description: Add the best few to builders in the game file and run the compare command.
  agent_slug: bet-builder-analyst
  format_guide: "Table: builder, chance, fair price, range if the inputs are off."
- description: Ask for the bookmaker's real price on the top builders. Recommend one only if that price is above its fair price.
  agent_slug: bet-builder-analyst
  format_guide: "Builder, fair price, offered price, take or skip."
---

# Find a bet builder near a target price

**Ask for it like this:** "Run `tasks/find-target-odds/TASK.md` for Suns vs 76ers at 5.0 odds."
