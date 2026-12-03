-- ============================================================================
-- CINELYTICS: ORACLE ADVANCED ANALYTICAL QUERIES
-- Script 03: Executive Metrics, Genre Intelligence, Box Office & Quality Audits
-- Compatible with: Oracle SQL (19c / 21c / 23c)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 1: EXECUTIVE PORTFOLIO SUMMARY (DEDUPLICATED UNIQUE MOVIES)
-- Avoids multi-genre duplication by aggregating strictly on the MOVIES grain.
-- ----------------------------------------------------------------------------
SELECT 
    COUNT(m.movie_id)                                   AS total_unique_movies,
    ROUND(AVG(m.vote_average), 2)                       AS avg_tmdb_rating,
    SUM(m.revenue)                                      AS total_worldwide_revenue,
    SUM(m.budget)                                       AS total_production_budget,
    SUM(CASE WHEN m.is_profit_calculable = 1 
             THEN m.profit ELSE 0 END)                  AS total_calculable_profit,
    ROUND(AVG(CASE WHEN m.runtime > 0 
                   THEN m.runtime END), 1)              AS avg_runtime_minutes,
    COUNT(CASE WHEN m.is_budget_missing = 1 
               THEN 1 END)                              AS missing_budget_count,
    COUNT(CASE WHEN m.is_revenue_zero = 1 
               THEN 1 END)                              AS zero_revenue_count,
    COUNT(CASE WHEN m.genre_count > 1 
               THEN 1 END)                              AS multi_genre_movie_count
FROM MOVIES m;


-- ----------------------------------------------------------------------------
-- QUERY 2: GENRE INTELLIGENCE & PERFORMANCE RANKING
-- Joins MOVIES through MOVIE_GENRES bridge.
-- Attributes full movie performance to each constituent genre.
-- Explicit Note: Totals across genres are non-additive due to multi-genre tagging.
-- ----------------------------------------------------------------------------
SELECT 
    g.genre_name,
    COUNT(DISTINCT m.movie_id)                          AS movie_count,
    ROUND(AVG(m.vote_average), 2)                       AS avg_tmdb_rating,
    SUM(m.revenue)                                      AS total_genre_revenue,
    ROUND(AVG(CASE WHEN m.revenue > 0 
                   THEN m.revenue END), 2)              AS avg_revenue_per_movie,
    SUM(m.budget)                                       AS total_genre_budget,
    ROUND(AVG(CASE WHEN m.budget > 0 
                   THEN m.budget END), 2)               AS avg_budget_per_movie,
    SUM(CASE WHEN m.is_profit_calculable = 1 
             THEN m.profit ELSE 0 END)                  AS total_genre_profit,
    ROUND(AVG(CASE WHEN m.is_profit_calculable = 1 
                   THEN m.profit END), 2)               AS avg_profit_per_movie,
    ROUND(
        (SUM(m.revenue) - SUM(m.budget)) / 
        NULLIF(SUM(m.budget), 0) * 100, 2
    )                                                   AS genre_roi_percentage,
    DENSE_RANK() OVER (ORDER BY SUM(m.revenue) DESC)    AS revenue_rank,
    DENSE_RANK() OVER (ORDER BY AVG(m.vote_average) DESC) AS rating_rank
FROM GENRES g
JOIN MOVIE_GENRES mg ON g.genre_id = mg.genre_id
JOIN MOVIES m        ON mg.movie_id = m.movie_id
GROUP BY g.genre_name
ORDER BY total_genre_revenue DESC;


-- ----------------------------------------------------------------------------
-- QUERY 3: TOP 10 MOVIES BY NET COMMERCIAL PROFIT
-- Uses analytic DENSE_RANK() window function; filters valid commercial records.
-- ----------------------------------------------------------------------------
WITH RankedProfits AS (
    SELECT 
        m.movie_id,
        m.title,
        m.release_year,
        m.genre_names,
        m.budget,
        m.revenue,
        m.profit,
        m.roi_percentage,
        m.vote_average,
        m.vote_count,
        DENSE_RANK() OVER (ORDER BY m.profit DESC) AS profit_rank
    FROM MOVIES m
    WHERE m.is_profit_calculable = 1
)
SELECT 
    profit_rank,
    title,
    release_year,
    genre_names,
    TO_CHAR(budget, '$999,999,999,999')     AS production_budget,
    TO_CHAR(revenue, '$999,999,999,999')    AS worldwide_revenue,
    TO_CHAR(profit, '$999,999,999,999')     AS net_profit,
    roi_percentage                          AS roi_pct,
    vote_average                            AS tmdb_rating,
    vote_count
FROM RankedProfits
WHERE profit_rank <= 10
ORDER BY profit_rank ASC;


-- ----------------------------------------------------------------------------
-- QUERY 4: LONGITUDINAL YEAR-OVER-YEAR (YoY) BOX OFFICE TRENDS
-- Utilizes LAG() window function to calculate annual revenue growth trajectory.
-- ----------------------------------------------------------------------------
WITH YearlyAggregates AS (
    SELECT 
        m.release_year,
        COUNT(m.movie_id)                               AS release_count,
        ROUND(AVG(m.vote_average), 2)                   AS avg_rating,
        SUM(m.revenue)                                  AS annual_revenue,
        SUM(m.budget)                                   AS annual_budget,
        SUM(CASE WHEN m.is_profit_calculable = 1 
                 THEN m.profit ELSE 0 END)              AS annual_profit,
        ROUND(AVG(CASE WHEN m.runtime > 0 
                       THEN m.runtime END), 1)          AS avg_runtime
    FROM MOVIES m
    WHERE m.release_year IS NOT NULL
    GROUP BY m.release_year
)
SELECT 
    release_year,
    release_count,
    avg_rating,
    annual_revenue,
    annual_budget,
    annual_profit,
    avg_runtime,
    LAG(annual_revenue, 1) OVER (ORDER BY release_year) AS prev_year_revenue,
    ROUND(
        (annual_revenue - LAG(annual_revenue, 1) OVER (ORDER BY release_year)) /
        NULLIF(LAG(annual_revenue, 1) OVER (ORDER BY release_year), 0) * 100, 2
    ) AS yoy_revenue_growth_pct
FROM YearlyAggregates
ORDER BY release_year DESC;


-- ----------------------------------------------------------------------------
-- QUERY 5: MULTI-GENRE DISTRIBUTION & FREQUENCY ANALYSIS
-- Examines how many genres are associated per film and evaluates rating impact.
-- ----------------------------------------------------------------------------
SELECT 
    m.genre_count,
    COUNT(m.movie_id)                               AS movie_count,
    ROUND(COUNT(m.movie_id) * 100.0 / 
          (SELECT COUNT(*) FROM MOVIES), 2)         AS pct_of_portfolio,
    ROUND(AVG(m.vote_average), 2)                   AS avg_tmdb_rating,
    ROUND(AVG(CASE WHEN m.revenue > 0 
                   THEN m.revenue END), 2)          AS avg_revenue,
    ROUND(AVG(CASE WHEN m.is_profit_calculable = 1 
                   THEN m.profit END), 2)           AS avg_profit
FROM MOVIES m
GROUP BY m.genre_count
ORDER BY m.genre_count ASC;


-- ----------------------------------------------------------------------------
-- QUERY 6: BUDGET VS REVENUE QUADRANT SEGMENTATION
-- Classifies commercial titles into strategic box-office quadrants.
-- ----------------------------------------------------------------------------
WITH Medians AS (
    SELECT 
        MEDIAN(budget)  AS median_budget,
        MEDIAN(revenue) AS median_revenue
    FROM MOVIES
    WHERE is_profit_calculable = 1
)
SELECT 
    CASE 
        WHEN m.budget >= med.median_budget AND m.revenue >= med.median_revenue 
            THEN 'Blockbusters (High Budget, High Gross)'
        WHEN m.budget < med.median_budget AND m.revenue >= med.median_revenue 
            THEN 'Sleeper Hits (Low Budget, High Gross)'
        WHEN m.budget >= med.median_budget AND m.revenue < med.median_revenue 
            THEN 'Flops / Underperformers (High Budget, Low Gross)'
        ELSE 'Indie / Moderate Performers (Low Budget, Low Gross)'
    END AS quadrant_segment,
    COUNT(m.movie_id)                               AS movie_count,
    ROUND(AVG(m.vote_average), 2)                   AS avg_tmdb_rating,
    ROUND(AVG(m.roi_percentage), 2)                 AS avg_roi_percentage,
    SUM(m.profit)                                   AS total_segment_profit
FROM MOVIES m
CROSS JOIN Medians med
WHERE m.is_profit_calculable = 1
GROUP BY 
    CASE 
        WHEN m.budget >= med.median_budget AND m.revenue >= med.median_revenue 
            THEN 'Blockbusters (High Budget, High Gross)'
        WHEN m.budget < med.median_budget AND m.revenue >= med.median_revenue 
            THEN 'Sleeper Hits (Low Budget, High Gross)'
        WHEN m.budget >= med.median_budget AND m.revenue < med.median_revenue 
            THEN 'Flops / Underperformers (High Budget, Low Gross)'
        ELSE 'Indie / Moderate Performers (Low Budget, Low Gross)'
    END
ORDER BY total_segment_profit DESC;


-- ----------------------------------------------------------------------------
-- QUERY 7: DATA AUDIT — MISSING BUDGETS & ZERO REVENUES BY DECADE
-- Tracks data degradation across historical eras in the TMDB catalog.
-- ----------------------------------------------------------------------------
SELECT 
    FLOOR(m.release_year / 10) * 10                 AS decade,
    COUNT(m.movie_id)                               AS total_movies_in_decade,
    SUM(m.is_budget_missing)                        AS missing_budget_count,
    ROUND(SUM(m.is_budget_missing) * 100.0 / 
          COUNT(m.movie_id), 1)                     AS missing_budget_pct,
    SUM(m.is_revenue_zero)                          AS zero_revenue_count,
    ROUND(SUM(m.is_revenue_zero) * 100.0 / 
          COUNT(m.movie_id), 1)                     AS zero_revenue_pct,
    SUM(m.is_profit_calculable)                     AS valid_financial_count
FROM MOVIES m
WHERE m.release_year IS NOT NULL
GROUP BY FLOOR(m.release_year / 10) * 10
ORDER BY decade ASC;
