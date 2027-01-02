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
- To bet on fouls, add `"fouls": 12.0` to both teams. Otherwise leave it out.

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

## Tennis

```json
{
  "sport": "tennis",
  "name": "First Player vs Second Player",
  "date": "2027-01-01",
  "tour": "atp",
  "surface": "hard",
  "best_of": 3,
  "final_set_tiebreak": 7,
  "notes": [],
  "sources": [],
  "tour_serve_points_won": 0.647,
  "home_win_chance": 0.63,
  "home": {
    "name": "First",
    "serve_points_won": 0.67, "return_points_won": 0.38,
    "ace_rate": 0.10, "double_fault_rate": 0.03
  },
  "away": {
    "name": "Second",
    "serve_points_won": 0.65, "return_points_won": 0.36,
    "ace_rate": 0.08, "double_fault_rate": 0.04
  },
  "legs": {
    "players": ["First aces over 6.5", "Second double faults over 2.5"],
    "general": ["First win", "match games over 21.5"]
  },
  "builders": [
    {"legs": ["First win", "First aces over 6.5", "match games over 21.5"]}
  ]
}
```

- `home` is simply the first player listed.
- `tour` is `atp` for men or `wta` for women. `surface` is for your notes; the model uses `tour_serve_points_won`.
- `home_win_chance` is optional but recommended. Leave it out to let the averages decide the winner.
- Use `"best_of": 5` for men's Grand Slam matches, and `"final_set_tiebreak": 10` for all Grand Slams.
- Rates are per serve point, so 10% is `0.10`.

## All sports

- `legs` is used by the `search` command, `builders` by `compare`.
- `odds` is optional. It is the bookmaker's price for the whole builder.
