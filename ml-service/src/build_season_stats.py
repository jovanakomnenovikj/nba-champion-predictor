import pandas as pd
from pathlib import Path

base_path = Path(__file__).parent.parent / "data" / "processed"

regular_season = pd.read_csv(base_path / "regular_season_clean.csv")
team_season_stats = pd.read_csv(base_path / "team_season_stats.csv")

defensive_stats = (
    regular_season
    .groupby(["season", "team_id"])
    .agg(
        total_opponent_points=("opponent_points", "sum"),
        total_opponent_possessions=("opponent_possessions", "sum")
    )
    .reset_index()
)

defensive_stats["defensive_rating"] = (
    defensive_stats["total_opponent_points"]
    / defensive_stats["total_opponent_possessions"]
    * 100
)

team_season_stats = team_season_stats.merge(
    defensive_stats[["season", "team_id", "defensive_rating"]],
    on=["season", "team_id"],
    how="left"
)

team_season_stats.to_csv(
    base_path / "team_season_stats.csv",
    index=False
)

print("Updated dataset shape:", team_season_stats.shape)
print("\nDefensive Rating:")
print(team_season_stats[["season", "team_id", "defensive_rating"]].head(10))
print("\nMissing Defensive Rating:", team_season_stats["defensive_rating"].isna().sum()) 