# How the season stats did on past matches

**Short answer:** the averages from `betting_model stats` were closer to what really happened than plain averages, for every stat. This does **not** show that they beat bookmakers, because they were not compared with past prices.

## How it was tested

- 2,496 matches from the Premier League, La Liga, Serie A, Ligue 1 and Bundesliga: all of 2024-25, and 2026-27 up to 30 December 2026.
- Each forecast used only matches played before that day.
- The two settings were picked from four options using 2025-26 and 2026-27 matches, and the options scored almost the same. So 2024-25 is the cleanest check.

## Typical miss per team, per match

Lower is better. "Team average" is the team's own average over the last year, without allowing for the opponent.

| Stat | 2024-25: league average | 2024-25: team average | 2024-25: this model | 2026-27: league average | 2026-27: team average | 2026-27: this model |
|---|---|---|---|---|---|---|
| Shots | 5.19 | 5.03 | **4.57** | 5.72 | 5.50 | **5.14** |
| Shots on target | 2.42 | 2.30 | **2.21** | 2.57 | 2.48 | **2.35** |
| Corners | 2.83 | 2.82 | **2.68** | 2.86 | 2.80 | **2.69** |
| Fouls | 3.82 | 3.69 | **3.58** | 3.84 | 3.67 | **3.60** |
| Goals | 1.23 | 1.18 | **1.16** | 1.34 | 1.29 | **1.27** |
| Cards | 1.61 | 1.61 | **1.57** | 1.50 | 1.50 | **1.47** |

## What to watch

- **Single matches are still very random.** A better average only trims the miss a little.
- **It is slow to notice league-wide changes.** In 2026-27 teams took 14.2 shots per match and it expected 13.0. Blending with the bookmaker's line helps with this.
- **Cards** gained the least.
- **It knows nothing about line-ups, injuries or the referee.** Check those yourself.
- **The blend of 25% stats and 75% bookmaker is a judgement.** It could not be tested, because the data has no prices for corners, shots, fouls or cards.

## Data credit

Match stats come from [football-datasets](https://github.com/datasets/football-datasets), which is in the public domain (PDDL) and follows the football-data.co.uk layout. The data itself is not included here.
