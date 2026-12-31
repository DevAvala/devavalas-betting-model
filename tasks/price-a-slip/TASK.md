---
slug: price-a-slip
title: Check what a slip is worth
steps:
- description: Read the legs and total price from the text or screenshot. Repeat them back and flag anything unclear or not covered by the model.
  agent_slug: bet-builder-analyst
  format_guide: "Numbered legs in the model's wording, then the offered price."
- description: Use the game's file in data/games/. If there is none, research the game and set its averages first.
  agent_slug: game-researcher
  format_guide: "The game file used and any late team news."
- description: Price the slip in a copy of the game file saved under results/, which Git ignores. Do not save anyone's slip in data/games/.
  agent_slug: bet-builder-analyst
  format_guide: "Chance, fair price, offered price, range if the inputs are off."
- description: Say whether the offered price beats the fair price, and which leg is most likely to lose it.
  agent_slug: bet-builder-analyst
  format_guide: "Good value, close to fair, or skip. Then one sentence on why."
---

# Check what a slip is worth

**Ask for it like this:** "Run `tasks/price-a-slip/TASK.md` on this screenshot."

This works for legs from one game. For a slip across several games, price each game separately.
