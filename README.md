# Does the NFL's best team actually win the Super Bowl?

Usually not. I rated every NFL team in the last 27 regular seasons, and the top-rated team won the Super Bowl only **7 times**.

![Where each Super Bowl champion ranked](images/champions.png)

## What I found

- The top-rated team won 7 of 27 Super Bowls. Other versions of the model give 6 to 9.
- The 2011 Giants and 2012 Ravens won it all while ranked 12th.
- Top-rated teams won 39 of 59 playoff games, about two in three. They need three or four wins in a row, so most fall short.
- Records can mislead. In 2025, Seattle, New England and Denver all finished 14-3. The model ranks them 1st, 6th and 10th, because it accounts for opponents and score margins.

## How it works

Each game becomes one equation:

`home rating - away rating + home edge = score margin`

A season has up to 272 games and 32 teams, so no set of ratings fits every game exactly. I use least squares to find the ratings with the smallest total squared error. Ratings average to zero, so +5 means five points better than an average team.

I fit each season separately, using regular season games only. Then I check where the Super Bowl winner ranked.

This is close to a known method, the Simple Rating System, with home field added.

## Testing it

| Version | Top-rated team won |
|---|---|
| Main model | 7 of 27 |
| Blowouts capped at 14 points | 7 of 27 |
| Blowouts capped at 21 points | 9 of 27 |
| Late games count more | 6 of 27 |
| Capped at 21 and late games count more | 7 of 27 |

## Limits

- It only sees final scores, so it knows nothing about injuries or lineup changes.
- 27 seasons is a small sample.
- The 2026 ratings stop at Dec 27, 2026, before the season ended.

![2026 team ratings](images/ratings_2026.png)

## Run it

```
pip install -r requirements.txt
python ratings.py
python make_charts.py
```

- `ratings.py`: the model, the checks and the results
- `make_charts.py`: the charts on this page
- `data/games.csv`: game results since 1999, with only the columns used here. The Raiders, Chargers and Rams changed cities, so the code gives each one a single name.

## Data

[nflverse/nfldata](https://github.com/nflverse/nfldata) by Lee Sharpe.

I used AI tools to help write the code.
