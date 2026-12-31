# Model settings

These are estimates, not values fitted to past games. Change them in the code only with evidence, and run the tests afterwards.

## Football (`betting_model/football.py`)

| Setting | Value | Meaning |
|---|---|---|
| `SWING` | 0.18 | How much attacking pressure varies between matches |
| Effect on the other side | -0.5 | How far one side being on top trims the other |
| Corners that follow pressure | 50% | The rest does not depend on who is on top |

## Basketball (`betting_model/basketball.py`)

| Setting | Value | Meaning |
|---|---|---|
| `MARGIN_SD` | 12.5 | How far the final margin strays from the spread |
| `TOTAL_SD` | 18 | How far total points stray from the line |
| `SHOT_SHARING` | -0.15 | How strongly teammates compete for shots |
| `BLOWOUT` | 20 | Winning margin that counts as a blowout |
| `BLOWOUT_MINUTES` | 0.93 | Share of normal output listed players keep in a blowout |

## Nudges used for "if the inputs are off"

| Input | Typical nudge |
|---|---|
| Football team attack | 8% |
| Football player shots | 10%, on top of the team's |
| Corners | 8% |
| Cards | 10% |
| Basketball spread | 1.5 points |
| Basketball total | 3 points |
| Basketball player averages | 7% |

The range shown is the middle 80% of 100 nudged versions.

See [how the model works](../../../docs/METHOD.md) for the full picture.
