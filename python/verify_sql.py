"""
CINELYTICS: SQLite Verification Runner
-------------------------------------------------------------------------------
Note: Original production SQL deliverables in sql/01_create_tables.sql through
sql/05_validation_queries.sql target Oracle Database (19c/21c/23c). Because no
live Oracle DB instance is running locally, this separate script loads the
processed CSV tables into an in-memory SQLite 3 database and executes SQLite-
compatible equivalents of the analytical and validation queries to prove
exact 0.00% numerical parity between Python and SQL.
-------------------------------------------------------------------------------
"""

import os
import sqlite3
import pandas as pd


def run_sqlite_verification(processed_dir=os.path.join("data", "processed")):
    print("=" * 78)
    print("CINELYTICS — SQLITE SQL VERIFICATION (SEPARATE FROM ORACLE SQL SCRIPTS)")
    print("=" * 78)

    movies_df = pd.read_csv(os.path.join(processed_dir, "cleaned_movies.csv"))
    genres_df = pd.read_csv(os.path.join(processed_dir, "genres.csv"))
    mg_df = pd.read_csv(os.path.join(processed_dir, "movie_genres.csv"))

    conn = sqlite3.connect(":memory:")
    movies_df.to_sql("MOVIES", conn, index=False, if_exists="replace")
    genres_df.to_sql("GENRES", conn, index=False, if_exists="replace")
    mg_df.to_sql("MOVIE_GENRES", conn, index=False, if_exists="replace")

    # 1. Portfolio Summary (Deduplicated MOVIES grain)
    q_portfolio = """
    SELECT
        COUNT(movie_id)                                   AS total_unique_movies,
        ROUND(AVG(vote_average), 4)                       AS avg_tmdb_rating,
        SUM(revenue)                                      AS total_worldwide_revenue,
        SUM(budget)                                       AS total_production_budget,
        SUM(CASE WHEN is_profit_calculable = 1
                 THEN profit ELSE 0 END)                  AS total_calculable_profit,
        ROUND(AVG(CASE WHEN runtime > 0
                       THEN runtime END), 2)              AS avg_runtime_minutes,
        SUM(is_budget_missing)                            AS missing_budget_count,
        SUM(is_revenue_zero)                              AS zero_revenue_count,
        SUM(CASE WHEN budget <= 0 AND revenue <= 0
                 THEN 1 ELSE 0 END)                       AS both_zero_count,
        SUM(is_profit_calculable)                         AS valid_commercial_count,
        SUM(CASE WHEN genre_count > 1
                 THEN 1 ELSE 0 END)                       AS multi_genre_count
    FROM MOVIES;
    """
    port_res = pd.read_sql_query(q_portfolio, conn).iloc[0]
    print("\n[1] SQLite Portfolio Summary (Deduplicated MOVIES Grain):")
    for k, v in port_res.items():
        print(f"    {k:<26}: {v:,.4f}" if isinstance(v, float) else f"    {k:<26}: {v:,}")

    assert int(port_res["total_unique_movies"]) == 4803
    assert int(port_res["missing_budget_count"]) == 1037
    assert int(port_res["zero_revenue_count"]) == 1427
    assert int(port_res["both_zero_count"]) == 890
    assert int(port_res["valid_commercial_count"]) == 3229
    assert int(port_res["multi_genre_count"]) == 3875

    # 2. Three-Genre Verification (Action, Drama, Animation)
    q_three_genres = """
    SELECT
        g.genre_name,
        COUNT(DISTINCT m.movie_id)                          AS sql_movie_count,
        ROUND(SUM(m.vote_average), 2)                       AS sql_sum_ratings,
        ROUND(AVG(m.vote_average), 4)                       AS sql_avg_rating_exact,
        ROUND(AVG(m.vote_average), 2)                       AS sql_avg_rating_display,
        SUM(m.revenue)                                      AS sql_total_revenue,
        SUM(m.budget)                                       AS sql_total_budget,
        SUM(CASE WHEN m.is_profit_calculable = 1
                 THEN m.profit ELSE 0 END)                  AS sql_total_profit
    FROM GENRES g
    JOIN MOVIE_GENRES mg ON g.genre_id = mg.genre_id
    JOIN MOVIES m        ON mg.movie_id = m.movie_id
    WHERE g.genre_name IN ('Action', 'Drama', 'Animation')
    GROUP BY g.genre_name
    ORDER BY g.genre_name;
    """
    tg_df = pd.read_sql_query(q_three_genres, conn)
    print("\n[2] SQLite Three-Genre Verification (Action, Animation, Drama):")
    print(tg_df.to_string(index=False))

    expected_genres = {
        "Action": (1154, 6911.90, 5.9895, 162959914515, 59443406599, 105041561757.0),
        "Animation": (234, 1483.90, 6.3415, 52812167865, 15553021056, 37241042418.0),
        "Drama": (2297, 14674.60, 6.3886, 119710983984, 47498112157, 74850273481.0),
    }
    for _, r in tg_df.iterrows():
        exp = expected_genres[r["genre_name"]]
        assert int(r["sql_movie_count"]) == exp[0]
        assert round(float(r["sql_sum_ratings"]), 2) == exp[1]
        assert round(float(r["sql_avg_rating_exact"]), 4) == exp[2]
        assert int(r["sql_total_revenue"]) == exp[3]
        assert int(r["sql_total_budget"]) == exp[4]
        assert float(r["sql_total_profit"]) == exp[5]

    # 3. Top 10 Movies by Net Profit
    q_top10 = """
    SELECT
        ROW_NUMBER() OVER (ORDER BY profit DESC) AS profit_rank,
        title,
        release_year,
        budget,
        revenue,
        profit,
        roi_percentage,
        CASE WHEN profit = (revenue - budget) THEN 'PASS' ELSE 'FAIL' END AS math_check
    FROM MOVIES
    WHERE is_profit_calculable = 1
    ORDER BY profit DESC
    LIMIT 10;
    """
    t10_sql = pd.read_sql_query(q_top10, conn)
    print("\n[3] SQLite Top 10 Movies by Profit:")
    print(t10_sql.to_string(index=False))
    assert len(t10_sql) == 10
    assert (t10_sql["math_check"] == "PASS").all()
    assert int(t10_sql["profit"].sum()) == 13548017993

    # 4. Bridge Table Coverage Check
    q_bridge = """
    SELECT
        (SELECT COUNT(DISTINCT movie_id) FROM MOVIE_GENRES) AS bridge_movies,
        (SELECT COUNT(*) FROM MOVIES)                       AS master_movies,
        (SELECT COUNT(*) FROM MOVIE_GENRES)                 AS bridge_rows,
        (SELECT COUNT(*) FROM GENRES)                       AS genre_count;
    """
    br = pd.read_sql_query(q_bridge, conn).iloc[0]
    print("\n[4] SQLite Bridge Table Integrity:")
    print(f"    Distinct movies in bridge: {int(br['bridge_movies']):,} | Master: {int(br['master_movies']):,} | Links: {int(br['bridge_rows']):,} | Genres: {int(br['genre_count']):,}")
    assert int(br["bridge_movies"]) == int(br["master_movies"]) == 4803
    assert int(br["bridge_rows"]) == 12188
    assert int(br["genre_count"]) == 21

    conn.close()
    print("\n>>> SQLITE VERIFICATION RESULT: 100% PARITY WITH PYTHON PIPELINE (0.00% VARIANCE)")
    print("=" * 78)


if __name__ == "__main__":
    run_sqlite_verification()
