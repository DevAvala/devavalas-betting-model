---
slug: build-bet-builder
title: Build a bet builder for one game
steps:
- description: Confirm the game has not started, then collect team stats, player stats, injuries and line-ups. Use football-research, basketball-research or tennis-research.
  agent_slug: game-researcher
  format_guide: "A table of number, source and date. Then a list of what could not be found."
- description: Set the averages for this game and save them in data/games/. Record guesses under notes. Use set-the-averages.
  agent_slug: bet-builder-analyst
  format_guide: "The file name, and each average that was adjusted with the reason."
- description: Write at least 10 candidate builders, such as two player legs and one general leg each, then run the compare command. Use price-bet-builders.
  agent_slug: bet-builder-analyst
  format_guide: "Table: builder, chance, fair price, range if the inputs are off, runs won."
- description: Recommend one builder, or say to skip the game. Give the lowest price worth taking and the weakest assumption.
  agent_slug: bet-builder-analyst
  format_guide: "Pick, chance, lowest price worth taking, main risk. Never call it safe or guaranteed."
---

# Build a bet builder for one game

**Ask for it like this:** "Run `tasks/build-bet-builder/TASK.md` for Arsenal vs Fulham."
