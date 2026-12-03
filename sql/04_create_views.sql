-- ============================================================================
-- CINELYTICS: ORACLE ANALYTICAL VIEWS
-- Script 04: Production Analytical Views for BI & Reporting Layers
-- Compatible with: Oracle Database (19c / 21c / 23c)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- VIEW 1: VW_PORTFOLIO_SUMMARY
-- Real-time deduplicated executive summary metrics.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW VW_PORTFOLIO_SUMMARY AS
SELECT 
    COUNT(movie_id)                                     AS total_movies,
    ROUND(AVG(vote_average), 2)                         AS avg_tmdb_rating,
    SUM(revenue)                                        AS total_revenue,
    SUM(budget)                                         AS total_budget,
    SUM(CASE WHEN is_profit_calculable = 1 
             THEN profit ELSE 0 END)                    AS total_profit,
    ROUND(AVG(CASE WHEN runtime > 0 
                   THEN runtime END), 1)                AS avg_runtime,
    SUM(is_budget_missing)                              AS missing_budget_count,
    SUM(is_revenue_zero)                                AS zero_revenue_count,
    SUM(CASE WHEN genre_count > 1 
             THEN 1 ELSE 0 END)                         AS multi_genre_count
FROM MOVIES;


-- ----------------------------------------------------------------------------
-- VIEW 2: VW_GENRE_INTELLIGENCE
-- Normalized genre-level reporting layer joining MOVIES and MOVIE_GENRES.
-- Note: Totals across genres are non-additive.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW VW_GENRE_INTELLIGENCE AS
SELECT 
    g.genre_id,
    g.genre_name,
    COUNT(DISTINCT m.movie_id)                          AS movie_count,
    ROUND(AVG(m.vote_average), 2)                       AS avg_tmdb_rating,
    SUM(m.revenue)                                      AS total_revenue,
    ROUND(AVG(CASE WHEN m.revenue > 0 
                   THEN m.revenue END), 2)              AS avg_revenue,
    SUM(m.budget)                                       AS total_budget,
    ROUND(AVG(CASE WHEN m.budget > 0 
                   THEN m.budget END), 2)               AS avg_budget,
    SUM(CASE WHEN m.is_profit_calculable = 1 
             THEN m.profit ELSE 0 END)                  AS total_profit,
    ROUND(AVG(CASE WHEN m.is_profit_calculable = 1 
                   THEN m.profit END), 2)               AS avg_profit,
    ROUND(
        (SUM(m.revenue) - SUM(m.budget)) / 
        NULLIF(SUM(m.budget), 0) * 100, 2
    )                                                   AS roi_percentage
FROM GENRES g
JOIN MOVIE_GENRES mg ON g.genre_id = mg.genre_id
JOIN MOVIES m        ON mg.movie_id = m.movie_id
GROUP BY g.genre_id, g.genre_name;


-- ----------------------------------------------------------------------------
-- VIEW 3: VW_TOP_10_PROFITABLE_MOVIES
-- Filtered view of the top 10 commercial profit champions.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW VW_TOP_10_PROFITABLE_MOVIES AS
WITH Ranked AS (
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
SELECT * FROM Ranked WHERE profit_rank <= 10;


-- ----------------------------------------------------------------------------
-- VIEW 4: VW_YEARLY_PERFORMANCE
-- Annual aggregated trends for box office volume, gross, and runtime.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW VW_YEARLY_PERFORMANCE AS
SELECT 
    release_year,
    COUNT(movie_id)                                     AS movie_count,
    ROUND(AVG(vote_average), 2)                         AS avg_tmdb_rating,
    SUM(revenue)                                        AS total_revenue,
    SUM(budget)                                         AS total_budget,
    SUM(CASE WHEN is_profit_calculable = 1 
             THEN profit ELSE 0 END)                    AS total_profit,
    ROUND(AVG(CASE WHEN runtime > 0 
                   THEN runtime END), 1)                AS avg_runtime
FROM MOVIES
WHERE release_year IS NOT NULL
GROUP BY release_year;


-- ----------------------------------------------------------------------------
-- VIEW 5: VW_DATA_QUALITY_AUDIT
-- Real-time audit metrics for data integrity monitoring.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW VW_DATA_QUALITY_AUDIT AS
SELECT 'Total Catalog Records' AS audit_metric, COUNT(*) AS metric_value FROM MOVIES
UNION ALL
SELECT 'Missing / Zero Budgets', SUM(is_budget_missing) FROM MOVIES
UNION ALL
SELECT 'Zero Revenues', SUM(is_revenue_zero) FROM MOVIES
UNION ALL
SELECT 'Valid Financial Records (Calculable Profit)', SUM(is_profit_calculable) FROM MOVIES
UNION ALL
SELECT 'Multi-Genre Movies (>1 Genre)', COUNT(CASE WHEN genre_count > 1 THEN 1 END) FROM MOVIES
UNION ALL
SELECT 'Missing / Invalid Runtime (<=0 or NULL)', COUNT(CASE WHEN runtime IS NULL OR runtime <= 0 THEN 1 END) FROM MOVIES;
