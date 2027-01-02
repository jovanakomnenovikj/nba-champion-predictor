import duckdb
import pandas as pd
from pathlib import Path

con = duckdb.connect()

con.execute("""
    ATTACH 'https://basketball-data.billmill.org/nba/nba.duckdb'
    AS nba
""")

regular_season = con.execute("""
    SELECT *
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    AND season < 2027
""").df()

regular_season = regular_season[
    [
        "season",
        "game_id",
        "team_id",
        "opp_team_id",
        "game_date",
        "home",
        "win",
        "pts",
        "plus_minus",
        "fgm",
        "fga",
        "fg3m",
        "fg3a",
        "ftm",
        "fta",
        "oreb",
        "dreb",
        "reb",
        "ast",
        "tov",
        "stl",
        "blk"
    ]
].copy()

regular_season = regular_season.dropna(
    subset=["home", "tov"]
).copy()

regular_season = regular_season[
    regular_season["tov"] >= 0
].copy()

regular_season["team_possessions"] = (
    regular_season["fga"]
    + 0.44 * regular_season["fta"]
    - regular_season["oreb"]
    + regular_season["tov"]
)

opponent_stats = regular_season[
    ["game_id", "team_id", "team_possessions"]
].copy()

regular_season = regular_season.merge(
    opponent_stats,
    left_on=["game_id", "opp_team_id"],
    right_on=["game_id", "team_id"],
    suffixes=("", "_opponent")
)

regular_season["opponent_points"] = (
    regular_season["pts"] - regular_season["plus_minus"]
)

regular_season["opponent_possessions"] = (
    regular_season["team_possessions_opponent"]
)

regular_season = regular_season[
    regular_season["opponent_possessions"] > 0
].copy()

regular_season["defensive_rating"] = (
    regular_season["opponent_points"]
    / regular_season["opponent_possessions"]
    * 100
)

output_path = Path(__file__).parent.parent / "data" / "processed" / "regular_season_clean.csv"
regular_season.to_csv(output_path, index=False)

print(f"Cleaned dataset shape: {regular_season.shape}")

print("\nDEFENSIVE RATING CHECK:")
print(
    regular_season[
        ["season", "team_id", "defensive_rating"]
    ].head(10)
) 