---
name: keep-a-record
description: Record finished picks privately and compare them with what the model expected. Use after checking results, or when someone asks how the model is doing.
---

# Keep a record

## Add the result
Create `results/track_record.csv` if it does not exist:

```csv
date,game,legs,chance,result
2027-01-01,Team A vs Team B,Player X 20+ pts; Team A win,0.25,lost
```

- `chance` is what the model said **before** the game, as a decimal.
- `result` is `won` or `lost`. Leave out void builders.
- Record losing picks and picks you did not bet. A record of winners only proves nothing.

Git ignores `results/`, so the file stays on your computer. **Never put it anywhere else in the repo.**

## Compare
```sh
python -m betting_model record
```

## Read it fairly
- Compare how many won with how many the model expected.
- Builders from one game win and lose together, so count games, not builders.
- Fewer than 50 games is far too few to judge.
- Do not change the model because of one good or bad night.
