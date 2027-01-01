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

output_path = Path(__file__).parent.parent / "data" / "processed" / "regular_season_clean.csv"
regular_season.to_csv(output_path, index=False)

print(f"Cleaned dataset shape: {regular_season.shape}")