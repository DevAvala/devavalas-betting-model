# Instructions for AI assistants

This repo prices same-game bet builders for football, basketball and tennis by simulating the game.

1. **Read [PROMPTING.md](PROMPTING.md) first.** Check whether prompt help is ON or OFF, and follow its instructions for the AI.
2. **Match the request to a task** and follow its steps:

   | Request | Task |
   |---|---|
   | Build a builder | [build-bet-builder](tasks/build-bet-builder/TASK.md) |
   | Find a builder near a price | [find-target-odds](tasks/find-target-odds/TASK.md) |
   | Pick from a list of fixtures | [pick-per-fixture](agents/bet-builder-analyst/skills/pick-per-fixture.md) (a skill) |
   | Check what a slip is worth | [price-a-slip](tasks/price-a-slip/TASK.md) |
   | Check again before the game | [pre-game-check](tasks/pre-game-check/TASK.md) |
   | Check results | [check-results](tasks/check-results/TASK.md) |

3. **Use the skills** in `agents/<agent_slug>/skills/` for each step, and the pages in `references/` for formats and settings.

## Always

- Run the model. Never make up a chance, stat or price. If you cannot run Python or search the web, say so.
- Say where the averages came from and which ones are guesses.
- Never call a bet safe, sure or guaranteed.
- Keep personal slips and results in `results/`, which Git ignores.
