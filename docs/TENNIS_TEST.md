# How the tennis model did on past matches

**Short answer:** its chances were close to what really happened. This does **not** show that it beats bookmakers, because it was not compared with their prices.

## How it was tested

- Settings were chosen on 2022 to 2024 matches.
- They were then checked on 5,696 best-of-three matches from January 2025 to May 2026: 2,720 men's and 2,976 women's.
- Each forecast used only stats from earlier tournaments, adjusted for the surface and the opponents faced.
- Matches that ended early, and players with little recent data, were left out.
- After a first look at 2025 and 2026, one weakness was fixed using 2022 to 2024 data: players hit more aces on days they serve well. The numbers below are from after that fix.

## Single legs

| Leg | Men: said | Men: happened | Women: said | Women: happened |
|---|---|---|---|---|
| Favourite wins | 62.1% | 63.5% | 61.6% | 65.0% |
| Favourite wins set 1 | 59.9% | 60.7% | 59.6% | 61.3% |
| Favourite -3.5 games | 43.1% | 44.8% | 48.3% | 50.6% |
| Over 20.5 games | 60.3% | 60.3% | 49.8% | 50.9% |
| Over 22.5 games | 47.2% | 46.1% | 39.3% | 39.7% |
| Over 2.5 sets | 36.9% | 36.1% | 34.4% | 35.1% |
| At least one tie-break | 39.4% | 38.5% | 24.5% | 24.5% |
| Favourite aces, over 5.5 (men) or 2.5 (women) | 47.9% | 51.8% | 48.2% | 52.3% |
| Favourite double faults over 2.5 | 41.0% | 40.5% | 60.5% | 61.7% |

"Favourite" means the player the model preferred.

## Legs together

| Builder | Men: said | Men: happened | Men: if multiplied | Women: said | Women: happened | Women: if multiplied |
|---|---|---|---|---|---|---|
| Favourite wins + under 22.5 games | 35.4% | 36.7% | 33.1% | 39.7% | 41.7% | 37.6% |
| Favourite wins + over 20.5 games | 34.8% | 35.8% | 37.1% | 28.1% | 30.5% | 30.4% |
| Tie-break + over 22.5 games | 29.8% | 27.9% | 19.0% | 17.5% | 17.1% | 9.7% |
| Favourite -3.5 + favourite aces | 20.5% | 22.4% | 20.2% | 26.0% | 27.6% | 23.4% |
| Favourite wins + favourite aces + over 20.5 games | 21.8% | 23.7% | 18.3% | 17.4% | 19.6% | 14.8% |
| Favourite wins + favourite double faults over 2.5 | 21.3% | 21.8% | 25.2% | 32.8% | 36.6% | 37.0% |

Judged match by match, simulating the legs together gave a smaller error than multiplying them in 9 of these 12 rows.

## What it is good and bad at

- **Best:** aces and double faults, where it beat a plain average by the most.
- **Weak:** total games and number of sets. The overall rate is right, but it can barely tell which matches will be long.
- **A little shy about favourites.** They won slightly more often than it said, mostly in the women's game.
- **Plain season averages do worse.** On the 2022 to 2024 men's matches, unadjusted averages picked winners clearly less well. That is why the game file can take the bookmaker's win chance. That option could not be tested here, because the data has no odds.
- **Best-of-five matches** were not part of this check.

## Data credit

Match data was compiled by Jeff Sackmann / [Tennis Abstract](https://www.tennisabstract.com/) and read from an [archive copy](https://github.com/Aneeshers/tennis-sackmann-archive). It is licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), which allows non-commercial use with credit. The data itself is not included here.
