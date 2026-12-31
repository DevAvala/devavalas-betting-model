# How the model works

## Football

For each simulated match:

1. Each side gets a random amount of attacking pressure. When one side is on top, the other tends to shoot less.
2. Pressure sets shots. Shots become shots on target, and shots on target become goals.
3. Corners partly follow pressure. Cards are drawn separately.

## Basketball

1. The final margin and total are drawn around the bookmaker's spread and total.
2. Player points, threes and assists rise and fall with the team's score. Rebounds do not.
3. Teammates compete for the same shots, and starters lose some minutes in blowouts.

## Why legs are not multiplied

Legs in one game affect each other. A big Booker night helps the Suns' total, so those legs land together more often than multiplying suggests. The model counts the simulated games in which every leg lands.

## Weak spots

- **Inputs matter most.** More simulations do not fix a wrong average. Ten runs agreeing only means the maths is stable.
- **Some settings are estimates,** not fitted to past games: how much players vary, how strongly teammates compete, and how pressure moves shots and corners.
- **Cards ignore the match situation,** and only one card count is modelled. Check how your bookmaker counts reds.
- **Overtime, foul trouble and early substitutions** are not modelled separately.
- **It has not been tested on past games.** That is the most useful next step.

## Keeping a record

Builders from the same game win and lose together. Judge the model by the number of games, not builders.
