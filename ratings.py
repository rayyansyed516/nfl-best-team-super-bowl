"""How often does the NFL's best team win the Super Bowl? Regular seasons 1999 to 2025, plus 2026 so far."""
import numpy as np
import pandas as pd

MOVED = {"OAK": "LV", "SD": "LAC", "STL": "LA"}      # same teams, new cities

games = pd.read_csv("data/games.csv")
games = games[games.result.notna()].copy()           # result = home score minus away score
games[["home_team", "away_team"]] = games[["home_team", "away_team"]].replace(MOVED)

def rate(season, cap=None, late=False):
    """Solve for one rating per team so that home - away + home edge is close to each real margin."""
    teams = sorted(set(season.home_team) | set(season.away_team))
    col = {t: i for i, t in enumerate(teams)}
    X = np.zeros((len(season) + 1, len(teams) + 1))
    y = np.zeros(len(season) + 1)
    for i, g in enumerate(season.itertuples()):
        X[i, col[g.home_team]] = 1
        X[i, col[g.away_team]] = -1
        X[i, -1] = g.location == "Home"
        y[i] = g.result if cap is None else np.clip(g.result, -cap, cap)
    X[-1, :-1] = 1                                   # ratings average to zero
    if late:                                         # later games count more
        w = np.append(np.sqrt(0.5 + season.week / season.week.max()), 1)
        X, y = X * w[:, None], y * w
    fit = np.linalg.lstsq(X, y, rcond=None)[0]
    return pd.Series(fit[:-1], teams).sort_values(ascending=False)

def champion(year):
    sb = games[(games.season == year) & (games.game_type == "SB")].iloc[0]
    return sb.home_team if sb.result > 0 else sb.away_team

def regular(year):
    return games[(games.season == year) & (games.game_type == "REG")]

YEARS = range(1999, 2026)
def ranks(**kw):
    return {y: list(rate(regular(y), **kw).index).index(champion(y)) + 1 for y in YEARS}

RANK = ranks()
NOW = rate(regular(2026))

MODELS = {
    "Main model": {},
    "Blowouts capped at 14 points": dict(cap=14),
    "Blowouts capped at 21 points": dict(cap=21),
    "Late games count more": dict(late=True),
    "Capped at 21 and late games count more": dict(cap=21, late=True),
}


def playoff_record(year):
    """Wins and games for the top-rated team in that season's playoffs."""
    top = rate(regular(year)).index[0]
    p = games[(games.season == year) & (games.game_type != "REG")]
    p = p[(p.home_team == top) | (p.away_team == top)]
    wins = sum((g.result > 0) == (g.home_team == top) for g in p.itertuples())
    return wins, len(p)


if __name__ == "__main__":
    print("Regular season games in finished seasons:", sum(len(regular(y)) for y in YEARS))
    print("\nHow often the top-rated team won the Super Bowl (27 seasons):")
    for name, options in MODELS.items():
        print(f"  {name}: {sum(r == 1 for r in ranks(**options).values())}")

    print("\nWhere each champion ranked:")
    for year, rank in RANK.items():
        print(f"  {year}  {champion(year):4} {rank}")

    records = [playoff_record(y) for y in YEARS]
    wins, played = sum(w for w, _ in records), sum(n for _, n in records)
    print(f"\nTop-rated teams won {wins} of {played} playoff games ({wins / played:.0%})")

    print("\n2026 ratings through Dec 27:")
    print(NOW.head(8).round(1).to_string())
