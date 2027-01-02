# Stats to collect

What each game-file entry needs, and what it does in the model.

## Football

| Entry | Collect | What it moves |
|---|---|---|
| `shots` | Team shots per game | Shots, then everything after them |
| `shots_on_target` | Team shots on target per game | Shots on target and goals |
| `goals` | Expected goals for this game | Goals, winner, both teams to score |
| `corners` | Team corners per game | Corners |
| `cards` | Cards expected in the match | Match cards |
| `fouls` (optional) | Team fouls per game | Fouls |
| player `shots` | Player shots in this game | Player shots and shots on target |
| player `on_target_rate` | Shots on target ÷ shots | Player shots on target |

## Basketball

| Entry | Collect | What it moves |
|---|---|---|
| `home_margin` | Points the home team is expected to win by | Winner, spread, team points |
| `total` | Expected points for both teams | Match and team points |
| player `points`, `threes`, `assists`, `rebounds` | Expected numbers for this game | That player's legs |
| player `swing` | How much scoring varies from night to night | How often high and low lines land |

## Tennis

| Entry | Collect | What it moves |
|---|---|---|
| `serve_points_won` | Share of points won on serve | Everything |
| `return_points_won` | Share of points won returning | Everything |
| `tour_serve_points_won` | Tour average on this surface | The balance between serve and return |
| `home_win_chance` | From the bookmaker's prices | Who wins, and by how much |
| `ace_rate` | Aces ÷ serve points | Aces |
| `double_fault_rate` | Double faults ÷ serve points | Double faults |

## Which source to trust

1. Official league, club or competition pages
2. Established stats sites that show how many games the number covers
3. Previews and betting articles, for team news or as a last resort

When two sources disagree, prefer the newer one with the larger sample, and record the disagreement under `notes`.
