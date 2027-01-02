# How the model works

## Football

For each simulated match:

1. Each side gets a random amount of attacking pressure. When one side is on top, the other tends to shoot less.
2. Pressure sets shots. Shots become shots on target, and shots on target become goals.
3. Corners partly follow pressure. Cards are drawn separately, and so are fouls if you enter them.

**Where the averages can come from.** For five big leagues, the `stats` command rates every team's attack and defence on shots, shots on target, goals, corners, fouls and cards. It uses real matches, with recent ones counting more, and allows for the opponent and for playing at home.

## Basketball

1. The final margin and total are drawn around the bookmaker's spread and total.
2. Player points, threes and assists rise and fall with the team's score. Rebounds do not.
3. Teammates compete for the same shots, and starters lose some minutes in blowouts.

## Tennis

1. Each player's chance of winning a point on serve comes from their serving and the opponent's returning.
2. If the bookmaker's win chance is given, both players' serving is shifted until the model agrees with it.
3. On the day, each player lands above or below that level. When one is up, the other is usually down.
4. Every game, set and tie-break is then played out under the scoring rules.
5. Aces come out of the serve points won and double faults out of those lost. Both follow how well the player serves on the day.

## Why legs are not multiplied

Legs in one game affect each other. A big Booker night helps the Suns' total, so those legs land together more often than multiplying suggests. The model counts the simulated games in which every leg lands.

## Weak spots

- **Inputs matter most.** More simulations do not fix a wrong average. Ten runs agreeing only means the maths is stable.
- **Some football and basketball settings are estimates,** not fitted to past games: how much players vary, how strongly teammates compete, and how pressure moves shots and corners.
- **Cards ignore the match situation,** and only one card count is modelled. Check how your bookmaker counts reds.
- **Overtime, foul trouble and early substitutions** are not modelled separately.
- **Football and basketball prices have not been tested on past games.** That is the most useful next step. The football averages have, with [these results](SEASON_STATS_TEST.md).
- **The season stats know nothing about line-ups, injuries or referees,** and are slow to notice league-wide changes.
- **Tennis has been,** with [these results](TENNIS_TEST.md), but not against bookmakers' prices.
- **Tennis injuries and retirements** are not modelled. Doubles are not covered.

## Keeping a record

Builders from the same game win and lose together. Judge the model by the number of games, not builders.
