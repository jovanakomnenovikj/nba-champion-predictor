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

print("Finished!")