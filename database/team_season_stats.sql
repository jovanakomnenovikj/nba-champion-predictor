WITH champions AS (
    SELECT *
    FROM (VALUES
        (1997, 1610612741),
        (1998, 1610612741),
        (1999, 1610612759),
        (2000, 1610612747),
        (2001, 1610612747),
        (2002, 1610612747),
        (2003, 1610612759),
        (2004, 1610612765),
        (2005, 1610612759),
        (2006, 1610612748),
        (2007, 1610612759),
        (2008, 1610612738),
        (2009, 1610612747),
        (2010, 1610612747),
        (2011, 1610612742),
        (2012, 1610612748),
        (2013, 1610612748),
        (2014, 1610612759),
        (2015, 1610612744),
        (2016, 1610612739),
        (2017, 1610612744),
        (2018, 1610612744),
        (2019, 1610612761),
        (2020, 1610612747),
        (2021, 1610612749),
        (2022, 1610612744),
        (2023, 1610612743),
        (2024, 1610612738),
        (2025, 1610612760),
        (2026, 1610612752)
    ) AS t(season, team_id)
),


team_stats AS (
    SELECT
        season,
        team_id,
        COUNT(*) AS games,
        SUM(CAST(win AS INTEGER)) AS wins,
        ROUND(
            SUM(CAST(win AS INTEGER)) * 100.0 / COUNT(*), 2
        ) AS win_percentage,
        ROUND(AVG(pts), 2) AS avg_points,
        ROUND(AVG(reb), 2) AS avg_rebounds,
        ROUND(AVG(ast), 2) AS avg_assists,
        ROUND(AVG(tov), 2) AS avg_turnovers,
        ROUND(AVG(pts - plus_minus), 2) AS avg_points_allowed,
        ROUND(AVG(plus_minus), 2) AS points_differential,
        SUM(CASE WHEN home = TRUE AND win = TRUE THEN 1 ELSE 0 END) AS home_wins,
        SUM(CASE WHEN home = FALSE AND win = TRUE THEN 1 ELSE 0 END) AS away_wins,

        ROUND(
            SUM(opponent_points) * 100.0
            / SUM(opponent_possessions),
            2
        ) AS defensive_rating

    FROM read_csv_auto('ml-service/data/processed/regular_season_clean.csv')
    GROUP BY season, team_id
)

