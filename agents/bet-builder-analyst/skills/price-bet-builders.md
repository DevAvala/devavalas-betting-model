---
name: price-bet-builders
description: Run the simulations, compare bet builders and explain the result. Use once a game file is ready, or when someone asks what a slip is worth.
---

# Price bet builders

## 1. Check each leg
```sh
python -m betting_model legs data/games/FILE.json
```
If a chance looks odd, recheck the average behind it before going on.

## 2. Compare the builders
```sh
python -m betting_model compare data/games/FILE.json
```
This does 10 runs of 100,000 games, then nudges the averages up and down.

## 3. Or search a price range
```sh
python -m betting_model search data/games/FILE.json --min 3.5 --max 5 --top 30
```
Each result has two different players and one general leg.

## 4. Read the result
- **Chance:** how often every leg landed in the same simulated game.
- **Fair price:** 1 ÷ chance. Below this price, skip the bet.
- **If the inputs are off:** a wide range means trust it less.
- **Runs won:** shows whether two builders are really different. If they swap places between runs, call it a tie.

## 5. Report it
Give the builder, its chance, its fair price, the range and the weakest assumption. Compare it with the bookmaker's price if you have one.

## Rules
- Run the model. Never make up a chance.
- Never multiply separate leg chances. Legs in one game affect each other.
- Never call a bet safe, sure or guaranteed.
- "Skip this game" is a good answer.
