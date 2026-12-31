# Game file format

One JSON file per game in `data/games/`, named `YYYY-MM-DD-home-away.json`. The numbers below only show the format.

## Football

```json
{
  "sport": "football",
  "name": "Home FC vs Away FC",
  "date": "2027-01-01",
  "notes": ["Anything you guessed or adjusted"],
  "sources": ["https://example.com/where-the-stats-came-from"],
  "home": {
    "name": "Home",
    "shots": 13.0, "shots_on_target": 4.5, "goals": 1.6, "corners": 5.5,
    "players": {"Striker": {"shots": 2.8, "on_target_rate": 0.4}}
  },
  "away": {
    "name": "Away",
    "shots": 11.0, "shots_on_target": 3.7, "goals": 1.2, "corners": 4.6,
    "players": {"Winger": {"shots": 2.1, "on_target_rate": 0.35}}
  },
  "cards": 4.2,
  "legs": {
    "players": ["Striker shots over 1.5", "Winger shots on target over 0.5"],
    "general": ["match corners over 8.5", "both teams to score"]
  },
  "builders": [
    {"legs": ["Striker shots over 1.5", "Winger shots on target over 0.5", "match corners over 8.5"], "odds": 4.0}
  ]
}
```

- Listed players' shots must add up to less than the team's shots.
- Goals cannot be higher than shots on target.

## Basketball

```json
{
  "sport": "basketball",
  "name": "Home Team vs Away Team",
  "date": "2027-01-01",
  "notes": [],
  "sources": [],
  "home": {
    "name": "Home",
    "players": {"Guard": {"points": 24.0, "assists": 6.0, "threes": 2.8, "swing": 0.27}}
  },
  "away": {
    "name": "Away",
    "players": {"Forward": {"points": 20.0, "rebounds": 8.0, "swing": 0.3}}
  },
  "home_margin": 3.5,
  "total": 224.5,
  "legs": {
    "players": ["Guard points over 21.5", "Forward rebounds over 6.5"],
    "general": ["Home win", "match points over 219.5"]
  },
  "builders": [
    {"legs": ["Guard points over 21.5", "Forward rebounds over 6.5", "Home win"]}
  ]
}
```

- `home_margin` is negative when the away team is favourite.
- Leave out any stat you will not bet on.
- `swing` is 0.30 if you leave it out.
- List at most seven players per team.

## Both sports

- `legs` is used by the `search` command, `builders` by `compare`.
- `odds` is optional. It is the bookmaker's price for the whole builder.
