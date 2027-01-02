# Model settings

The football and basketball settings are estimates, not values fitted to past games, unless marked. The tennis settings were fitted to real matches; see [the tennis test](../../../docs/TENNIS_TEST.md). Change them in the code only with evidence, and run the tests afterwards.

## Football (`betting_model/football.py`)

| Setting | Value | Meaning |
|---|---|---|
| `SWING` | 0.18 | How much attacking pressure varies between matches |
| Effect on the other side | -0.5 | How far one side being on top trims the other |
| Corners that follow pressure | 50% | The rest does not depend on who is on top |
| Spread of fouls | 68 | How much fouls vary between matches. Measured on 2026-27 matches; higher means steadier |

## Football season stats (`betting_model/season_stats.py`)

| Setting | Value | Meaning |
|---|---|---|
| `HALF_LIFE` | 300 | Days until a match counts half as much |
| `PULL` | 40 | How strongly a team is pulled towards the league average |
| `blend` weight | 0.25 | Share given to the stats when mixed with the bookmaker's line. A judgement, not tested |

The first two were picked on real matches; see [the season stats test](../../../docs/SEASON_STATS_TEST.md).

## Basketball (`betting_model/basketball.py`)

| Setting | Value | Meaning |
|---|---|---|
| `MARGIN_SD` | 12.5 | How far the final margin strays from the spread |
| `TOTAL_SD` | 18 | How far total points stray from the line |
| `SHOT_SHARING` | -0.15 | How strongly teammates compete for shots |
| `BLOWOUT` | 20 | Winning margin that counts as a blowout |
| `BLOWOUT_MINUTES` | 0.93 | Share of normal output listed players keep in a blowout |

## Tennis (`betting_model/tennis.py`)

| Setting | Men | Women | Meaning |
|---|---|---|---|
| `FORM` | 0.048 | 0.054 | How far serve points won stray from expected on the day |
| `SEESAW` | -0.6 | -0.6 | When one player is above their level, the other is usually below |
| `ACE_LUCK` | 0.35 | 0.50 | How much ace rates vary between matches |
| `FAULT_LUCK` | 0.30 | 0.30 | How much double fault rates vary between matches |
| `ACE_FORM` | 0.8 | 0.8 | How closely aces follow serving well on the day |
| `FAULT_FORM` | -0.4 | -0.4 | Double faults fall when a player serves well |

Typical tour averages, January 2023 to May 2026:

| Surface | Men: serve points won | Men: ace rate | Women: serve points won | Women: ace rate |
|---|---|---|---|---|
| Hard | 0.647 | 0.091 | 0.570 | 0.042 |
| Clay | 0.621 | 0.054 | 0.552 | 0.028 |
| Grass | 0.660 | 0.096 | 0.587 | 0.048 |

Calculated from data by Jeff Sackmann / Tennis Abstract, licensed CC BY-NC-SA 4.0.

## Nudges used for "if the inputs are off"

| Input | Typical nudge |
|---|---|
| Football team attack | 8% |
| Football player shots | 10%, on top of the team's |
| Corners and fouls | 8% |
| Cards | 10% |
| Basketball spread | 1.5 points |
| Basketball total | 3 points |
| Basketball player averages | 7% |
| Tennis serve and return points won | 1 percentage point each |
| Tennis aces and double faults | 10% |

The range shown is the middle 80% of 100 nudged versions.

See [how the model works](../../../docs/METHOD.md) for the full picture.
