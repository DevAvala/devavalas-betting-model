# Devavala's Betting Model

Simulates a football or basketball game thousands of times, then works out how often a bet builder lands and what price it is worth.

**It is not proven yet.** It has not been tested on past games. Prices are only as good as the player and team averages you enter.

## Set up

Needs Python 3.10 or newer.

```sh
pip install -r requirements.txt
```

## Use it

```sh
# Price the builders saved in a game file (10 runs of 100,000 games)
python -m betting_model compare games/2026-12-31-suns-76ers.json

# Chance of each leg on its own
python -m betting_model legs games/2026-12-31-suns-76ers.json

# Find two player legs + one general leg at a fair price of 4.5 to 5.5
python -m betting_model search games/2026-12-31-suns-76ers.json --min 4.5 --max 5.5

# Compare past picks with what the model expected
python -m betting_model record
```

**Reading the result**

- **Chance:** how often every leg landed in the same simulated game.
- **Fair price:** 1 divided by the chance. Below this price, the model says to skip the bet.
- **If the inputs are off:** the chance when averages, spread and total are nudged up and down. If this range is wide, trust the bet less.
- **Offered:** add `"odds": 4.0` to a builder to see whether the bookmaker's price beats the fair price.

## Add a new game

1. Copy the closest file in `games/` and rename it.
2. Replace the team and player averages. Record where they came from under `sources`, and anything you guessed under `notes`.
3. Write the builders in plain words:
   - `Barnes shots over 1.5`, `Booker points over 29.5`, `Maxey threes over 2.5`
   - `match corners over 8.5`, `Suns points over 109.5`, `match points under 226.5`
   - `both teams to score`, `Arsenal win`, `Arsenal or draw`, `Suns -3.5`
4. Run `compare`. Check line-ups and injuries again just before the game.
5. Add the result to your own record (see below), **including losing picks and picks you didn't bet**.

The model does not fetch stats or odds. You enter them.

## Keep your own record

Create `results/track_record.csv` with these columns, then run the `record` command. Git ignores the `results/` folder, so your picks are not uploaded.

```csv
date,game,legs,chance,result
2027-01-01,Team A vs Team B,Player X 20+ pts; Team A win,0.25,lost
```

## What's here

| Path | What it is |
|---|---|
| `betting_model/` | The football and basketball simulators, and the pricing |
| `games/` | Inputs for the games analysed so far |
| `docs/METHOD.md` | How it works, and its weak spots |
| `docs/SECOND_OPINION_PROMPT.md` | Prompt for asking another AI to check a game |
| `tests/` | Run with `pip install pytest`, then `python -m pytest` |

Most builders at these prices lose. Only bet what you can afford to lose.
