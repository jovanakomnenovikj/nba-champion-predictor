import duckdb

con = duckdb.connect()

con.execute("""
    ATTACH 'https://basketball-data.billmill.org/nba/nba.duckdb' AS nba
""")

print("Connected to NBA database!")

con.sql("DESCRIBE nba.team_game_logs").show(max_rows=100)

con.sql("""
    SELECT *
    FROM nba.team_game_logs
    LIMIT 10
""").show(max_rows=10)


con.sql("""
    SELECT distinct season
    FROM nba.team_game_logs
    ORDER BY season DESC
""").show()

con.sql("""
   SELECT COUNT(*)
   FROM nba.team_game_logs
""").show()

con.sql("""
    SELECT season, 
        COUNT (*) AS total_rows
    FROM nba.team_game_logs
    GROUP BY season
    ORDER BY season DESC
""").show()


con.sql("""
    SELECT season,
    COUNT (*) AS total_rows
    FROM nba.team_game_logs
    GROUP BY season 
    ORDER BY total_rows ASC
    LIMIT 5
""").show()


con.sql("""
    SELECT season,
    COUNT (DISTINCT game_id) AS game_id
    FROM nba.team_game_logs
    GROUP BY season
""").show()

con.sql("""
    SELECT game_id,
       COUNT (*) game_id
    FROM nba.team_game_logs
    GROUP BY game_id
    HAVING COUNT(*) <> 2

""").show()



con.sql("""
   SELECT game_id, team_id,
       COUNT (*) AS total_rows
   FROM nba.team_game_logs
   GROUP BY game_id, team_id
   HAVING COUNT(*)>1
""").show()

con.sql("""
   SELECT season, game_id, team_id, game_date, pts, win
    FROM nba.team_game_logs
   WHERE win is NULL
""").show()

con.sql("""
   SELECT game_id, team_id, pts, win
   FROM nba.team_game_logs
   WHERE game_id like '001%' AND win is NULL
""").show()

con.sql("""
   SELECT game_id, team_id, pts
   FROM nba.team_game_logs
   WHERE pts is NULL
""").show()


con.sql("""
   SELECT game_date, game_id, team_id
   FROM nba.team_game_logs
   WHERE game_date IS NULL
""").show()


con.sql("""
    SELECT game_date, game_id, team_id
    FROM nba.team_game_logs
    WHERE team_id IS NULL
""").show()


con.sql("""
   SELECT game_date, game_id, team_id, opp_team_id
   FROM nba.team_game_logs
   WHERE opp_team_id IS NULL
""").show()


con.sql("""
   SELECT 
    COUNT (DISTINCT game_id) AS n_games,
    COUNT (DISTINCT team_id) AS n_teams
    FROM nba.team_game_logs
""").show()


con.sql("""
   SELECT season, 
      COUNT (DISTINCT team_id) as n_teams
    FROM nba.team_game_logs
    GROUP BY season
""").show()


con.sql("""
   SELECT DISTINCT team_id, season
   FROM nba.team_game_logs
   WHERE season = 2019
   ORDER BY team_id
""").show()


con.sql("""
SELECT team_id, game_id, season, game_date
FROM nba.team_game_logs
WHERE team_id = '104'
ORDER BY season
""").show()

con.sql("""
    SELECT
        A.game_id,
        A.team_id,
        A.opp_team_id,
        B.team_id,
        B.opp_team_id
    FROM nba.team_game_logs AS A
    JOIN nba.team_game_logs AS B
        ON A.game_id = B.game_id
        AND A.team_id <> B.team_id
    WHERE A.opp_team_id <> B.team_id
       OR B.opp_team_id <> A.team_id
""").show()


con.sql("""
SELECT *
FROM nba.team_game_logs
WHERE pts < 0
""").show()

con.sql("""
SELECT *
FROM nba.team_game_logs
WHERE pts = 0
""").show()

con.sql("""
    SELECT
        game_id,
        team_id,
        opp_team_id,
        home
    FROM nba.team_game_logs
    WHERE game_id IN (
        SELECT game_id
        FROM nba.team_game_logs
        WHERE game_id LIKE '002%'
        GROUP BY game_id
        HAVING COUNT(CASE WHEN home = true THEN 1 END) = 0
    )
    ORDER BY game_id
""").show()

con.sql("""
    SELECT COUNT(*) AS missing_home
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
      AND home IS NULL
""").show()

con.sql("""
    SELECT
        win,
        COUNT(*) AS total
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY win
""").show()


con.sql("""
    SELECT
        home,
        COUNT(*) AS total
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY home
""").show()

con.sql("""
SELECT home, count(*) AS total
FROM nba.team_game_logs
WHERE game_id LIKE '002%'
GROUP BY home
""").show()

con.sql("""
    SELECT
        season,
        MIN(game_date) AS first_game,
        MAX(game_date) AS last_game,
        COUNT(DISTINCT game_date) AS total_days
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY season
    ORDER BY season
""").show()

con.sql("""
    SELECT *
    FROM nba.team_game_logs
    WHERE game_date > CURRENT_DATE
    ORDER BY game_date
""").show()

con.sql("""
    SELECT
        season,
        MIN(game_date) AS first_game,
        MAX(game_date) AS last_game
    FROM nba.team_game_logs
    GROUP BY season
    HAVING MIN(game_date) < MAKE_DATE(season - 1, 7, 1)
        OR MAX(game_date) > MAKE_DATE(season, 7, 31)
    ORDER BY season
""").show()


con.sql("""
    SELECT
        A.game_id,
        A.team_id,
        A.pts,
        A.opp_team_id,
        A.win,
        B.team_id AS opponent_team,
        B.pts AS opponent_pts,
        B.win AS opponent_win
    FROM nba.team_game_logs AS A
    JOIN nba.team_game_logs AS B
        ON A.game_id = B.game_id
        AND A.team_id <> B.team_id
    WHERE A.game_id LIKE '002%'
    AND (
    (A.pts > B.pts AND A.win = false)
    OR
    (A.pts < B.pts AND A.win = true)
    )
    LIMIT 10
""").show()


con.sql("""
    SELECT
        A.game_id,
        A.team_id,
        A.pts,
        A.opp_team_id,
        A.win,
        B.team_id AS opponent_team,
        B.pts AS opponent_pts,
        B.win AS opponent_win
    FROM nba.team_game_logs AS A
    JOIN nba.team_game_logs AS B
        ON A.game_id = B.game_id
        AND A.team_id <> B.team_id
    WHERE A.game_id LIKE '002%'
    AND (A.pts = B.pts)
    LIMIT 10
""").show()

con.sql("""
    SELECT game_id,
    COUNT(*) AS total_rows,
    COUNT(CASE WHEN home = true THEN 1 END) AS home_teams
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY game_id
""").show()

con.sql("""
    SELECT
        game_id,
        COUNT(*) AS total_rows,
        COUNT(CASE WHEN home = true THEN 1 END) AS home_teams
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY game_id
    HAVING COUNT(CASE WHEN home = true THEN 1 END) <> 1
""").show()

con.sql("""
    SELECT
        SUBSTRING(game_id, 1, 3) AS game_type,
        COUNT(DISTINCT game_id) AS total_games
    FROM nba.team_game_logs
    GROUP BY game_type
    ORDER BY game_type
""").show()

con.sql("""
    SELECT
        season,
        COUNT(DISTINCT game_id) AS total_games      
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY season
    ORDER BY season
    """).show()

con.sql("""
    SELECT
        season,
        COUNT(DISTINCT team_id) AS total_teams    
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
    GROUP BY season
    ORDER BY season
""").show()

con.sql("""
    SELECT       
     team_id,
     COUNT(DISTINCT game_id) AS total_games   
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%' AND season = 2026
    GROUP BY team_id
    ORDER BY total_games
""").show()

con.sql("""
    SELECT
        team_id,
        COUNT(*) AS total_games,
        COUNT(CASE WHEN win = true THEN 1 END) AS wins,
        COUNT(CASE WHEN win = false THEN 1 END) AS losses
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
      AND season = 2026
    GROUP BY team_id
    ORDER BY team_id
""").show()




con.sql("""
    SELECT
        team_id,
        AVG(pts) AS avg_points
    FROM nba.team_game_logs
    WHERE game_id LIKE '002%'
      AND season = 2026
    GROUP BY team_id
    ORDER BY avg_points DESC
""").show()

con.sql("""
SELECT
    A.team_id,
    AVG(A.pts) AS avg_points_scored,
    AVG(B.pts) AS avg_points_allowed,
    AVG(A.pts) - AVG(B.pts) AS point_differential
FROM nba.team_game_logs A
JOIN nba.team_game_logs B
    ON A.game_id = B.game_id
    AND A.team_id <> B.team_id
WHERE A.game_id LIKE '002%'
  AND A.season = 2026
GROUP BY A.team_id
ORDER BY point_differential DESC
""").show()

con.sql("""
SHOW TABLES FROM nba
""").show()

con.sql("""
DESCRIBE nba.team_seasons
""").show()

con.sql("""
SELECT *
FROM nba.team_seasons
WHERE season = 2026
AND is_nba=true
LIMIT 10
""").show()


con.sql("""
SELECT
    T.full_name,
    T.nba_abbrev,
    AVG(A.pts) AS avg_points_scored,
    AVG(B.pts) AS avg_points_allowed,
    AVG(A.pts) - AVG(B.pts) AS point_differential
FROM nba.team_game_logs A

JOIN nba.team_game_logs B
    ON A.game_id = B.game_id
    AND A.team_id <> B.team_id

JOIN nba.team_seasons T
    ON A.team_id = T.team_id
    AND A.season = T.season

WHERE A.game_id LIKE '002%'
  AND A.season = 2026
  AND T.is_nba = true

GROUP BY T.full_name, T.nba_abbrev

ORDER BY point_differential DESC
""").show()


con.sql("""
SELECT
    T.full_name,
    T.nba_abbrev,
    COUNT(CASE WHEN A.win = true THEN 1 END) AS wins,
    COUNT(CASE WHEN A.win = false THEN 1 END) AS losses,
    COUNT(*) AS total_games,
    ROUND(
        COUNT(CASE WHEN A.win = true THEN 1 END) * 100.0
        / COUNT(*), 2
    ) AS win_percentage
FROM nba.team_game_logs A

JOIN nba.team_seasons T
    ON A.team_id = T.team_id
    AND A.season = T.season

WHERE A.game_id LIKE '002%'
  AND A.season = 2026
  AND T.is_nba = true

GROUP BY T.full_name, T.nba_abbrev

ORDER BY win_percentage DESC
""").show()


con.sql("SHOW TABLES FROM nba").show()

con.sql("""
SELECT *
FROM information_schema.schemata
""").show()

con.sql("""
SELECT
    table_catalog,
    table_schema,
    table_name
FROM information_schema.tables
WHERE table_catalog = 'nba'
ORDER BY table_name
""").show()


con.sql("""
SELECT *
FROM nba.schedule
LIMIT 10
""").show()

con.sql("""
SELECT DISTINCT game_type
FROM nba.schedule
ORDER BY game_type
""").show()


con.sql("""
SELECT game_type,
COUNT(*) AS total_games
FROM nba.schedule
GROUP BY game_type
ORDER BY game_type
""").show() 

con.sql("""
SELECT game_type, season,
COUNT(*) AS total_games
FROM nba.schedule
GROUP BY season, game_type
ORDER BY game_type
""").show() 



con.sql("""
SELECT game_type, season,
COUNT(*) AS total_games
FROM nba.schedule
WHERE game_type IN ('regular_season', 'preseason', 'playoffs')
GROUP BY season, game_type
ORDER BY game_type
""").show() 
 
con.sql("""
SELECT 
MIN(season) AS first_season,
MAX(season) AS last_season
FROM nba.schedule
""").show()

con.sql("""
SELECT season, game_type,
COUNT(*) AS total_games
FROM nba.schedule
GROUP BY season, game_type
ORDER BY season DESC, game_type
""").show()

con.sql("""
SELECT DISTINCT status, season, game_type,
COUNT(DISTINCT game_id) AS total_games
FROM nba.schedule
GROUP BY status, season, game_type
ORDER BY season DESC, game_type
""").show()

con.sql("""
SELECT DISTINCT status, season, game_type,
COUNT(DISTINCT game_id) AS total_games
FROM nba.schedule
WHERE season = 2026
  AND game_type = 'regular_season'
  AND status = 'final'
GROUP BY status, season, game_type
ORDER BY season DESC, game_type
""").show()

con.sql("""
SELECT DISTINCT status, season, game_type,
COUNT(DISTINCT game_id) AS total_games
FROM nba.schedule
WHERE season = 2026
  AND game_type = 'playoffs'
  AND status = 'final'
GROUP BY status, season, game_type
ORDER BY season DESC, game_type
""").show()


con.sql("""
SELECT
COUNT(DISTINCT team_id) AS total_teams
FROM nba.team_game_logs
WHERE season = 2026
  AND game_id LIKE '002%'
""").show()


con.sql("""
SELECT season,
COUNT(DISTINCT team_id) AS total_teams
FROM nba.team_game_logs
  WHERE game_id LIKE '002%'
  GROUP BY season
ORDER BY season DESC
""").show()


con.sql("""
SHOW TABLES FROM nba
""").show() 

con.sql("""
SELECT *
FROM nba.bbref_team_stats
WHERE season = 2026
LIMIT 5
""").show()

con.sql("""
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) FILTER (WHERE fg_pct IS NULL) AS missing_fg_pct,
    COUNT(*) FILTER (WHERE fg3_pct IS NULL) AS missing_fg3_pct,
    COUNT(*) FILTER (WHERE ft_pct IS NULL) AS missing_ft_pct,
    COUNT(*) FILTER (WHERE pts IS NULL) AS missing_pts,
    COUNT(*) FILTER (WHERE made_playoffs IS NULL) AS missing_playoff_status
FROM nba.bbref_team_stats
WHERE season = 2026
""").show()

con.sql("""
SELECT
    season,
    team_id,
    COUNT(*) AS occurrences
FROM nba.bbref_team_stats
GROUP BY season, team_id
HAVING COUNT(*) > 1
ORDER BY season DESC
""").show()

con.sql("""
SELECT
    season,
    COUNT(DISTINCT team_id) AS total_teams
FROM nba.bbref_team_stats
GROUP BY season
ORDER BY season DESC
""").show()

con.sql("""
SELECT
    team_id,
    g,
    pts,
    fg_pct,
    fg3_pct,
    ft_pct,
    made_playoffs
FROM nba.bbref_team_stats
WHERE season = 2026
ORDER BY pts DESC
""").show()


con.sql("""
SELECT
    table_name,
    column_name
FROM information_schema.columns
WHERE table_catalog = 'nba'
  AND (
      column_name ILIKE '%champion%'
      OR column_name ILIKE '%winner%'
      OR column_name ILIKE '%title%'
  )
ORDER BY table_name, column_name
""").show()

con.sql("""
SELECT
    season,
    COUNT(*) AS total_rows,
    COUNT(DISTINCT team_id) AS total_teams,
    COUNT(*) FILTER (WHERE made_playoffs = true) AS playoff_teams,
    COUNT(*) FILTER (WHERE made_playoffs = false) AS non_playoff_teams
FROM nba.bbref_team_stats
GROUP BY season
ORDER BY season DESC
""").show()

con.sql("""
SELECT
    game_type,
    status,
    COUNT(*) AS total_games
FROM nba.schedule
GROUP BY game_type, status
ORDER BY game_type, status
""").show()

con.sql("""
SELECT
    season,
    playoff_round,
    COUNT(*) AS total_games
FROM nba.schedule
WHERE game_type = 'playoffs'
  AND status = 'final'
GROUP BY season, playoff_round
ORDER BY season DESC, playoff_round
""").show()

con.sql("""
SELECT
    season,
    home_team_id,
    away_team_id,
    COUNT(*) AS finals_games
FROM nba.schedule
WHERE game_type = 'playoffs'
  AND status = 'final'
  AND playoff_round = 4
GROUP BY season, home_team_id, away_team_id
ORDER BY season DESC
""").show()

con.sql("""
SELECT
    S.season,
    T.full_name,
    COUNT(*) AS finals_wins
FROM nba.schedule S
JOIN nba.team_game_logs G
    ON S.game_id = G.game_id
    AND S.season = G.season
JOIN nba.team_seasons T
    ON G.team_id = T.team_id
    AND G.season = T.season
WHERE S.game_type = 'playoffs'
  AND S.status = 'final'
  AND S.playoff_round = 4
  AND G.win = true
  AND T.is_nba = true
GROUP BY S.season, T.full_name
ORDER BY S.season DESC, finals_wins DESC
""").show()

con.sql("""
WITH finals_wins AS (
    SELECT
        S.season,
        G.team_id,
        COUNT(*) AS wins
    FROM nba.schedule S
    JOIN nba.team_game_logs G
        ON S.game_id = G.game_id
        AND S.season = G.season
    WHERE S.game_type = 'playoffs'
      AND S.status = 'final'
      AND S.playoff_round = 4
      AND G.win = true
    GROUP BY S.season, G.team_id
)
SELECT
    season,
    COUNT(*) AS teams_in_finals,
    MAX(wins) AS highest_wins
FROM finals_wins
GROUP BY season
ORDER BY season DESC
""").show()

con.sql("""
WITH finals_wins AS (
    SELECT
        S.season,
        G.team_id,
        COUNT(*) AS wins
    FROM nba.schedule S
    JOIN nba.team_game_logs G
        ON S.game_id = G.game_id
        AND S.season = G.season
    WHERE S.game_type = 'playoffs'
      AND S.status = 'final'
      AND S.playoff_round = 4
      AND G.win = true
    GROUP BY S.season, G.team_id
),
ranked_teams AS (
    SELECT
        season,
        team_id,
        wins,
        ROW_NUMBER() OVER (
            PARTITION BY season
            ORDER BY wins DESC
        ) AS ranking
    FROM finals_wins
)
SELECT
    season,
    team_id AS champion_team_id,
    wins
FROM ranked_teams
WHERE ranking = 1
ORDER BY season DESC
""").show()

con.sql("""
WITH champions AS (
    SELECT
        season,
        team_id AS champion_team_id
    FROM (
        SELECT
            S.season,
            G.team_id,
            COUNT(*) AS wins,
            ROW_NUMBER() OVER (
                PARTITION BY S.season
                ORDER BY COUNT(*) DESC
            ) AS ranking
        FROM nba.schedule S
        JOIN nba.team_game_logs G
            ON S.game_id = G.game_id
            AND S.season = G.season
        WHERE S.game_type = 'playoffs'
          AND S.status = 'final'
          AND S.playoff_round = 4
          AND G.win = true
        GROUP BY S.season, G.team_id
    )
    WHERE ranking = 1
)
SELECT
    B.season,
    T.full_name,
    B.made_playoffs,
    B.pts,
    B.fg_pct,
    B.fg3_pct,
    B.ft_pct,
    CASE
        WHEN B.team_id = C.champion_team_id THEN 1
        ELSE 0
    END AS champion
FROM nba.bbref_team_stats B
JOIN nba.team_seasons T
    ON B.team_id = T.team_id
    AND B.season = T.season
JOIN champions C
    ON B.season = C.season
WHERE T.is_nba = true
ORDER BY B.season DESC, champion DESC
""").show()

con.sql("""
SELECT
    season,
    COUNT(*) AS total_teams,
    SUM(champion) AS champions
FROM (
    SELECT
        B.season,
        B.team_id,
        CASE
            WHEN B.team_id = C.champion_team_id THEN 1
            ELSE 0
        END AS champion
    FROM nba.bbref_team_stats B
    JOIN (
        SELECT
            season,
            team_id AS champion_team_id
        FROM (
            SELECT
                S.season,
                G.team_id,
                COUNT(*) AS wins,
                ROW_NUMBER() OVER (
                    PARTITION BY S.season
                    ORDER BY COUNT(*) DESC
                ) AS ranking
            FROM nba.schedule S
            JOIN nba.team_game_logs G
                ON S.game_id = G.game_id
                AND S.season = G.season
            WHERE S.game_type = 'playoffs'
              AND S.status = 'final'
              AND S.playoff_round = 4
              AND G.win = true
            GROUP BY S.season, G.team_id
        )
        WHERE ranking = 1
    ) C ON B.season = C.season
    WHERE B.season BETWEEN 2002 AND 2026
)
GROUP BY season
ORDER BY season DESC
""").show()

con.sql("""
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) FILTER (WHERE pts IS NULL) AS missing_pts,
    COUNT(*) FILTER (WHERE fg_pct IS NULL) AS missing_fg_pct,
    COUNT(*) FILTER (WHERE fg3_pct IS NULL) AS missing_fg3_pct,
    COUNT(*) FILTER (WHERE ft_pct IS NULL) AS missing_ft_pct
FROM nba.bbref_team_stats
WHERE season BETWEEN 2002 AND 2026
""").show()

con.sql("""
WITH champions AS (
    SELECT
        season,
        team_id AS champion_team_id
    FROM (
        SELECT
            S.season,
            G.team_id,
            COUNT(*) AS wins,
            ROW_NUMBER() OVER (
                PARTITION BY S.season
                ORDER BY COUNT(*) DESC
            ) AS ranking
        FROM nba.schedule S
        JOIN nba.team_game_logs G
            ON S.game_id = G.game_id
            AND S.season = G.season
        WHERE S.game_type = 'playoffs'
          AND S.status = 'final'
          AND S.playoff_round = 4
          AND G.win = true
        GROUP BY S.season, G.team_id
    )
    WHERE ranking = 1
),
training_data AS (
    SELECT
        B.season,
        B.team_id,
        B.pts,
        B.fg_pct,
        B.fg3_pct,
        B.ft_pct,
        CASE
            WHEN B.team_id = C.champion_team_id THEN 1
            ELSE 0
        END AS champion
    FROM nba.bbref_team_stats B
    JOIN champions C
        ON B.season = C.season
    WHERE B.season BETWEEN 2002 AND 2026
)
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT season) AS total_seasons,
    COUNT(DISTINCT team_id) AS distinct_teams,
    SUM(champion) AS total_champions,
    AVG(champion) AS champion_ratio
FROM training_data
""").show()




con.sql("""
SELECT
    B.team_id,
    B.pts AS bbref_points,
    SUM(G.pts) AS game_log_points
FROM nba.bbref_team_stats B
JOIN nba.team_game_logs G
    ON B.team_id = G.team_id
    AND B.season = G.season
WHERE B.season = 2026
  AND G.game_id LIKE '002%'
GROUP BY B.team_id, B.pts
ORDER BY B.team_id
""").show()

con.sql("""
SELECT
    season,
    COUNT(DISTINCT game_id) AS total_games,
    COUNT(DISTINCT team_id) AS total_teams
FROM nba.team_game_logs
WHERE season BETWEEN 1997 AND 2009
  AND game_id LIKE '002%'
GROUP BY season
ORDER BY season
""").show()

con.sql("""
SELECT
    season,
    COUNT(*) AS total_rows,
    COUNT(DISTINCT game_id) AS total_games,
    COUNT(DISTINCT team_id) AS total_teams,
    COUNT(*) FILTER (WHERE pts IS NULL) AS missing_points
FROM nba.team_game_logs
WHERE season BETWEEN 1997 AND 2009
  AND game_id LIKE '002%'
GROUP BY season
ORDER BY season
""").show()

con.sql("""
SELECT
    season,
    COUNT(*) AS total_rows,
    COUNT(*) FILTER (WHERE win IS NULL) AS missing_wins,
    COUNT(*) FILTER (WHERE win = true) AS wins,
    COUNT(*) FILTER (WHERE win = false) AS losses
FROM nba.team_game_logs
WHERE season BETWEEN 1997 AND 2009
  AND game_id LIKE '002%'
GROUP BY season
ORDER BY season
""").show()

con.sql("""
WITH team_games AS (
    SELECT
        season,
        team_id,
        COUNT(*) AS games_played
    FROM nba.team_game_logs
    WHERE season BETWEEN 1997 AND 2009
      AND game_id LIKE '002%'
    GROUP BY season, team_id
)
SELECT
    season,
    COUNT(*) AS teams,
    MIN(games_played) AS min_games,
    MAX(games_played) AS max_games,
    AVG(games_played) AS avg_games
FROM team_games
GROUP BY season
ORDER BY season
""").show()

con.sql("""
SELECT
    season,
    playoff_round,
    COUNT(DISTINCT game_id) AS games
FROM nba.schedule
WHERE season BETWEEN 1997 AND 2009
  AND game_type = 'playoffs'
GROUP BY season, playoff_round
ORDER BY season, playoff_round
""").show()

con.sql("""
SELECT
    season,
    team_id,
    COUNT(*) AS finals_games,
    SUM(CASE WHEN win = true THEN 1 ELSE 0 END) AS finals_wins
FROM nba.team_game_logs
WHERE season BETWEEN 2002 AND 2009
  AND game_id IN (
      SELECT game_id
      FROM nba.schedule
      WHERE season BETWEEN 2002 AND 2009
        AND playoff_round = 4
  )
GROUP BY season, team_id
ORDER BY season, finals_wins DESC
""").show()
con.sql("""
SELECT
    A.season,
    A.team_id,
    COUNT(*) AS games_played,
    SUM(CASE WHEN A.win = true THEN 1 ELSE 0 END) AS wins,
    SUM(CASE WHEN A.win = false THEN 1 ELSE 0 END) AS losses,
    ROUND(AVG(A.pts), 2) AS avg_points,
    ROUND(AVG(B.pts), 2) AS avg_points_allowed,
    ROUND(AVG(A.pts - B.pts), 2) AS point_differential
FROM nba.team_game_logs A
JOIN nba.team_game_logs B
    ON A.game_id = B.game_id
    AND A.opp_team_id = B.team_id
WHERE A.season BETWEEN 2002 AND 2009
  AND A.game_id LIKE '002%'
GROUP BY A.season, A.team_id
ORDER BY A.season, A.team_id
""").show()

print("Finished!") 