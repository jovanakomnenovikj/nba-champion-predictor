import pandas as pd
import matplotlib.pyplot as plt

from scipy.stats import mannwhitneyu
from sklearn.ensemble import GradientBoostingClassifier


df = pd.read_csv(
    "ml-service/data/processed/team_season_stats.csv"
)

df = df[df["season"] <= 2026].copy()


print("Shape:", df.shape)
print(df.isnull().sum())
print(df["champion"].value_counts())


df["champion"].value_counts().sort_index().plot(kind="bar")
plt.title("Champions vs Non-Champions")
plt.xlabel("Champion")
plt.ylabel("Number of Teams")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


for feature in ["win_percentage", "points_differential"]:

    df.boxplot(column=feature, by="champion")
    plt.title(f"{feature}: Champions vs Non-Champions")
    plt.suptitle("")
    plt.tight_layout()
    plt.show()


print("\n========== STATISTICAL TESTS ==========")

for feature in ["win_percentage", "points_differential"]:

    champions = df.loc[df["champion"] == 1, feature]
    non_champions = df.loc[df["champion"] == 0, feature]

    statistic, p_value = mannwhitneyu(
        champions,
        non_champions,
        alternative="two-sided"
    )

    print(f"{feature}: p-value = {p_value:.6f}")


print(
    "\nCorrelation:",
    df["win_percentage"].corr(df["points_differential"])
)


train = df[df["season"] <= 2016].copy()

validation = df[
    (df["season"] >= 2017) &
    (df["season"] <= 2021)
].copy()

test = df[df["season"] >= 2022].copy()

print("\nTrain:", train.shape)
print("Validation:", validation.shape)
print("Test:", test.shape)


walk_forward_data = df[df["season"] <= 2021].copy()

feature_combinations = {
    "Win Percentage + Points Differential": [
        "win_percentage",
        "points_differential"
    ],
    "Win Percentage + Rebounds": [
        "win_percentage",
        "avg_rebounds"
    ],
    "All Three Features": [
        "win_percentage",
        "avg_rebounds",
        "points_differential"
    ]
}

detailed_results = []
feature_importances = []

for model_name, selected_features in feature_combinations.items():

    for season in range(2007, 2022):

        historical = walk_forward_data[
            walk_forward_data["season"] < season
        ]

        current = walk_forward_data[
            walk_forward_data["season"] == season
        ].copy()

        model = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.03,
            max_depth=1,
            subsample=0.8,
            random_state=42
        )

        model.fit(
            historical[selected_features],
            historical["champion"].astype(int)
        )

        current["probability"] = model.predict_proba(
            current[selected_features]
        )[:, 1]

        ranked = current.sort_values(
            "probability",
            ascending=False
        ).reset_index(drop=True)

        champion_positions = ranked.index[
            ranked["champion"].astype(int) == 1
        ]

        if len(champion_positions) != 1:
            raise ValueError(f"Expected one champion in {season}")

        champion_rank = champion_positions[0] + 1

        detailed_results.append({
            "season": season,
            "model": model_name,
            "champion_rank": champion_rank,
            "top_1": int(champion_rank <= 1),
            "top_3": int(champion_rank <= 3),
            "top_5": int(champion_rank <= 5)
        })

        if model_name == "All Three Features":
            feature_importances.append(model.feature_importances_)


results_df = pd.DataFrame(detailed_results)

rank_table = results_df.pivot(
    index="season",
    columns="model",
    values="champion_rank"
)

print("\n========== CHAMPION RANKS ==========")
print(rank_table.to_string())


summary = results_df.groupby("model")[
    ["top_1", "top_3", "top_5"]
].mean()

print("\n========== MODEL PERFORMANCE ==========")
print(summary.round(3).to_string())


average_importance = pd.DataFrame(
    feature_importances,
    columns=feature_combinations["All Three Features"]
).mean().sort_values(ascending=False)

print("\n========== FEATURE IMPORTANCE ==========")
print(average_importance)


average_importance.plot(kind="barh")
plt.title("Gradient Boosting Feature Importance")
plt.xlabel("Average Importance")
plt.tight_layout()
plt.show()


print("\n========== FINAL VALIDATION SUMMARY ==========")

for model_name, row in summary.iterrows():

    print(f"\n{model_name}")
    print(f"Top-1: {row['top_1']:.2%}")
    print(f"Top-3: {row['top_3']:.2%}")
    print(f"Top-5: {row['top_5']:.2%}")


print("\nTest data has NOT been used.")