# Devavala's Betting Model

Simulates a football, basketball or tennis match thousands of times, then works out how often a bet builder lands and what price it is worth.

**It is not proven to beat bookmakers.** The tennis model has been [checked against 5,696 past matches](docs/TENNIS_TEST.md), but not against bookmakers' prices. The football [season stats](docs/SEASON_STATS_TEST.md) have been checked on 2,496 past matches, but the football and basketball bet prices have not been tested yet. Prices are only as good as the averages you enter.

## Structure

- [`PROMPTING.md`](PROMPTING.md): what to say to an AI using this repo, with a switch to turn prompt help on or off
- [`AGENTS.md`](AGENTS.md): the instructions the AI follows
- `agents/`: three roles, each with `skills/` (how to do the job) and `references/` (details to look up)
- `tasks/`: step-by-step recipes, one `TASK.md` per job
- `data/games/`: the stats and averages for each game analysed so far
- `docs/`: the [guide](docs/GUIDE.md), [how the model works](docs/METHOD.md), the [tennis test](docs/TENNIS_TEST.md), the [season stats test](docs/SEASON_STATS_TEST.md) and a [second-opinion prompt](docs/SECOND_OPINION_PROMPT.md)
- `betting_model/`: the simulators and pricing code
- `tests/`: run with `pip install pytest`, then `python -m pytest`

## Tasks

| Task | What it does |
|---|---|
| [Build a bet builder](tasks/build-bet-builder/TASK.md) | Researches a game, sets the averages and compares builders |
| [Find target odds](tasks/find-target-odds/TASK.md) | Looks for a builder near the price you want |
| [Price a slip](tasks/price-a-slip/TASK.md) | Works out what a slip is worth |
| [Pre-game check](tasks/pre-game-check/TASK.md) | Rechecks line-ups and prices |
| [Check results](tasks/check-results/TASK.md) | Settles the legs and updates your private record |

## Agents

| Agent | Skills | References |
|---|---|---|
| Game researcher | [Football](agents/game-researcher/skills/football-research.md), [basketball](agents/game-researcher/skills/basketball-research.md), [tennis](agents/game-researcher/skills/tennis-research.md), [line-ups and odds](agents/game-researcher/skills/lineup-and-odds-checks.md) | [Stats to collect](agents/game-researcher/references/stats-to-collect.md) |
| Bet builder analyst | [Set the averages](agents/bet-builder-analyst/skills/set-the-averages.md), [price builders](agents/bet-builder-analyst/skills/price-bet-builders.md), [pick per fixture](agents/bet-builder-analyst/skills/pick-per-fixture.md) | [Game files](agents/bet-builder-analyst/references/game-file-format.md), [leg wording](agents/bet-builder-analyst/references/leg-wording.md), [settings](agents/bet-builder-analyst/references/model-settings.md) |
| Results checker | [Check results](agents/results-checker/skills/check-results.md), [keep a record](agents/results-checker/skills/keep-a-record.md) | [Settling rules](agents/results-checker/references/settling-rules.md) |

**Using an AI assistant?** Give it this repo and say: "Run `tasks/build-bet-builder/TASK.md` for Arsenal vs Fulham." It needs web search and Python. See [how to prompt it](PROMPTING.md).

## Set up

Needs Python 3.10 or newer.

```sh
pip install -r requirements.txt
```

## Use it

```sh
# Price the builders saved in a game file (10 runs of 100,000 games)
python -m betting_model compare data/games/2026-12-31-suns-76ers.json

# Chance of each leg on its own
python -m betting_model legs data/games/2026-12-31-suns-76ers.json

# Find two player legs + one general leg at a fair price of 4.5 to 5.5
python -m betting_model search data/games/2026-12-31-suns-76ers.json --min 4.5 --max 5.5

# Compare past picks with what the model expected
python -m betting_model record
```

**Football averages from real stats**

For the Premier League, La Liga, Serie A, Ligue 1 and Bundesliga, the `stats` command works out each team's expected shots, corners, fouls, cards and goals, allowing for the opponent:

```sh
# Get the match stats once, next to this repo. Run "git pull" in that folder to update them.
git clone --depth 1 https://github.com/datasets/football-datasets ../football-datasets

python -m betting_model stats ../football-datasets/datasets/la-liga Espanol Barcelona --line corners 4.5
```

Add `--json` to print the numbers ready to paste into a game file.

**Reading the result**

- **Chance:** how often every leg landed in the same simulated game.
- **Fair price:** 1 divided by the chance. Below this price, the model says to skip the bet.
- **If the inputs are off:** the chance when averages, spread and total are nudged up and down. If this range is wide, trust the bet less.
- **Offered:** add `"odds": 4.0` to a builder to see whether the bookmaker's price beats the fair price.

## Add a new game

1. Copy the closest file in `data/games/` and rename it.
2. Replace the team and player averages. Record where they came from under `sources`, and anything you guessed under `notes`.
3. Write the builders in plain words:
   - `Barnes shots over 1.5`, `Booker points over 29.5`, `Maxey threes over 2.5`
   - `match corners over 8.5`, `Suns points over 109.5`, `match points under 226.5`
   - `Shelton aces over 7.5`, `match games under 22.5`, `Shelton win set 1`
   - `both teams to score`, `Arsenal win`, `Arsenal or draw`, `Suns -3.5`
4. Run `compare`. Check line-ups and injuries again just before the game.
5. Add the result to your own record (see below), **including losing picks and picks you didn't bet**.

The model does not fetch odds or news. You enter them.

## Keep your own record

Create `results/track_record.csv` with these columns, then run the `record` command. Git ignores the `results/` folder, so your picks are not uploaded.

```csv
date,game,legs,chance,result
2027-01-01,Team A vs Team B,Player X 20+ pts; Team A win,0.25,lost
```

Most builders at these prices lose. Only bet what you can afford to lose.
