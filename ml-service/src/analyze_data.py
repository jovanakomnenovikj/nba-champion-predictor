import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

df = pd.read_csv("ml-service/data/processed/team_season_stats.csv")

print(df.head())
print(df.shape)
print(df.info())
print(df["champion"].value_counts())

champion_counts = df["champion"].value_counts().sort_index()

champion_counts.plot(kind="bar")

plt.title("Champions vs Non-Champions")
plt.xlabel("Champion (0=No, 1=Yes)")
plt.ylabel("Number of teams")
plt.xticks(rotation=0)


print(df.groupby("champion")["win_percentage"].mean())


df.boxplot(column="win_percentage", by="champion")

plt.title("Win Percentage: Champions vs Non-Champions")
plt.suptitle("")
plt.xlabel("Champion (0=No, 1=Yes)")
plt.ylabel("Win Percentage")
plt.show()

print(df.groupby("champion")[[
    "avg_points",
    "avg_rebounds",
    "avg_assists",
    "avg_turnovers",
    "points_differential"
]].mean().round(2))

print(df.corr(numeric_only=True)["champion"].sort_values(ascending=False))


features = [
    "win_percentage",
    "points_differential",
    "avg_points",
    "avg_rebounds",
    "avg_assists",
    "avg_turnovers",
    "avg_points_allowed",
    "home_wins",
    "away_wins"
]

X = df[features]
Y = df["champion"]

print(X.head())
print(Y.head())

print("Seasons:", sorted(df["season"].unique()))

train = df[df["season"] <= 2021]
test = df[df["season"] >= 2022]

X_train = train[features]
Y_train = train["champion"]

X_test = test[features]
Y_test = test["champion"]

print("Training: ", X_train.shape)
print("Testing: ", X_test.shape)