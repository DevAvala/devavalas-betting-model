# Guide

Two ways to use this project. Both need the averages for the game you want.

## With an AI assistant

Best if you do not code. Use one that can open this repo, search the web and run Python.

1. Give it this repo.
2. Say what you want:
   - "Run `tasks/build-bet-builder/TASK.md` for Arsenal vs Fulham."
   - "Run `tasks/find-target-odds/TASK.md` for Suns vs 76ers at 5.0 odds."
   - "Run `tasks/price-a-slip/TASK.md` on this screenshot."
3. Look at the averages it used and where they came from.
4. Compare its fair price with your bookmaker's price.
5. Run `tasks/pre-game-check/TASK.md` once line-ups are out.

Not sure what to say? See [how to prompt it](../PROMPTING.md).

If it gives you a chance without running the model, ask it to run the model.

## By yourself

1. Install Python 3.10 or newer, then run `pip install -r requirements.txt`.
2. Try a saved game:
   ```sh
   python -m betting_model compare data/games/2026-12-31-suns-76ers.json
   ```
3. Copy that file, rename it and put in your own game. See the [game file format](../agents/bet-builder-analyst/references/game-file-format.md) and [leg wording](../agents/bet-builder-analyst/references/leg-wording.md).
4. Run `compare` on your file.

## How the folders fit together

- A **task** lists the steps for one job and who does each step.
- An **agent** is a role: researcher, analyst or results checker.
- A **skill** tells that agent how to do its step.
- A **reference** holds the details to look up, such as formats and settings.

Nothing here runs on a schedule. A task runs when you ask for it.

## Add your own

- **New skill:** add a `.md` file to an agent's `skills/` folder, starting with `name` and `description` like the others.
- **New task:** add `tasks/your-task/TASK.md`. Each step's `agent_slug` must match a folder in `agents/`.

## If something goes wrong

| Message | What to do |
|---|---|
| `no simulated numbers for` | The name or stat is missing from the game file |
| `use a half line` | Write 7.5 or 8.5, not 8 |
| `cannot read leg` | Check the leg wording page |
| `tour must be atp or wta` | Add `"tour": "atp"` for men or `"tour": "wta"` for women |
| `player shots do not fit the team totals` | The listed players have more shots than the team allows |
