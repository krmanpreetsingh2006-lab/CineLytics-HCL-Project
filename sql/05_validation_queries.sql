-- ============================================================================
-- CINELYTICS: ORACLE SQL VALIDATION & VERIFICATION QUERIES
-- Script 05: Independent Verification of Genre Ratings, Revenue & Top 10
-- Domain: Sports and Entertainment (Movie Ratings & Box-Office Intelligence)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- VERIFICATION TEST 1: MANUAL GENRE-LEVEL VERIFICATION FOR 3 SELECTED GENRES
-- Target Genres: Action, Drama, Animation
-- Validates: Movie Count, Sum of Ratings, Mean Rating, Sum of Revenue, Sum of Profit
-- ----------------------------------------------------------------------------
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

/*
EXPECTED VERIFICATION BENCHMARKS (FROM PYTHON PIPELINE):
- Action:
    * Movie Count: 1,154
    * Sum of Ratings: 6,911.90
    * Avg Rating: 5.9895 (Display: 5.99)
    * Total Revenue: $162,959,914,515.00
    * Total Profit: $105,041,561,757.00
- Drama:
    * Movie Count: 2,297
    * Sum of Ratings: 14,674.60
    * Avg Rating: 6.3886 (Display: 6.39)
    * Total Revenue: $119,710,983,984.00
    * Total Profit: $74,850,273,481.00
- Animation:
    * Movie Count: 234
    * Sum of Ratings: 1,483.90
    * Avg Rating: 6.3415 (Display: 6.34)
    * Total Revenue: $52,812,167,865.00
    * Total Profit: $37,241,042,418.00
*/


-- ----------------------------------------------------------------------------
-- VERIFICATION TEST 2: KEY TEST CASE 1 — MISSING BUDGETS & ZERO REVENUE
-- ----------------------------------------------------------------------------
SELECT 
    COUNT(CASE WHEN budget <= 0 THEN 1 END)              AS zero_budget_count,
    COUNT(CASE WHEN revenue <= 0 THEN 1 END)             AS zero_revenue_count,
    COUNT(CASE WHEN budget <= 0 AND revenue <= 0 THEN 1 END) AS both_zero_count,
    COUNT(CASE WHEN is_profit_calculable = 1 THEN 1 END) AS calculable_profit_count
FROM MOVIES;

/*
EXPECTED BENCHMARKS:
- Zero Budgets: 1,037
- Zero Revenues: 1,427
- Both Zero: 890
- Calculable Profits: 3,229
*/


-- ----------------------------------------------------------------------------
-- VERIFICATION TEST 3: KEY TEST CASE 2 — MULTI-GENRE BRIDGE COVERAGE
-- ----------------------------------------------------------------------------
SELECT 
    (SELECT COUNT(DISTINCT movie_id) FROM MOVIE_GENRES) AS bridge_movie_count,
    (SELECT COUNT(*) FROM MOVIES)                       AS master_movie_count,
    (SELECT COUNT(*) FROM MOVIE_GENRES)                 AS total_bridge_rows,
    (SELECT COUNT(*) FROM MOVIES WHERE genre_count > 1) AS multi_genre_movies
FROM DUAL;

/*
EXPECTED BENCHMARKS:
- Bridge Distinct Movies: 4,803 (100% coverage)
- Master Movies: 4,803
- Total Bridge Rows: 12,188
- Multi-Genre Movies: 3,875 (80.7%)
*/


-- ----------------------------------------------------------------------------
-- VERIFICATION TEST 4: KEY TEST CASE 3 — TOP 10 MOVIES BY PROFIT
-- ----------------------------------------------------------------------------
SELECT 
    ROW_NUMBER() OVER (ORDER BY profit DESC)            AS rank,
    title,
    release_year,
    budget,
    revenue,
    profit,
    ROUND((revenue - budget) / budget * 100, 1)          AS expected_roi_pct,
    roi_percentage                                      AS stored_roi_pct,
    CASE WHEN profit = (revenue - budget) 
         THEN 'PASS' ELSE 'FAIL' END                    AS math_check
FROM MOVIES
WHERE is_profit_calculable = 1
ORDER BY profit DESC
FETCH FIRST 10 ROWS ONLY;

/*
EXPECTED TOP 10 RANKING:
1. Avatar ($2.55B profit)
2. Titanic ($1.65B profit)
3. Jurassic World ($1.36B profit)
4. Furious 7 ($1.32B profit)
5. The Avengers ($1.30B profit)
6. Avengers: Age of Ultron ($1.13B profit)
7. Frozen ($1.12B profit)
8. Minions ($1.08B profit)
9. The Lord of the Rings: The Return of the King ($1.02B profit)
10. Iron Man 3 ($1.02B profit)
*/
