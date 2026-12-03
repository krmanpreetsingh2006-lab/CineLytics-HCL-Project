-- ============================================================================
-- CINELYTICS: ORACLE SQL DATABASE SCHEMA SPECIFICATION
-- Script 01: Table Creation, Constraints, and Analytical Indexes
-- Domain: Sports and Entertainment (Movie Ratings & Box-Office Intelligence)
-- Compatible with: Oracle Database 19c, 21c, 23c
-- ============================================================================

-- Drop existing tables if re-running (respecting FK dependency order)
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE MOVIE_GENRES CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE GENRES CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE MOVIES CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

-- ----------------------------------------------------------------------------
-- 1. MOVIES TABLE (Core Dimension & Fact Entity)
-- ----------------------------------------------------------------------------
CREATE TABLE MOVIES (
    movie_id                NUMBER(10)          NOT NULL,
    title                   VARCHAR2(500)       NOT NULL,
    original_title          VARCHAR2(500),
    release_date            DATE,
    release_year            NUMBER(4),
    runtime                 NUMBER(6,2),
    genre_names             VARCHAR2(1000),
    genre_count             NUMBER(3)           DEFAULT 0 NOT NULL,
    vote_average            NUMBER(4,2)         DEFAULT 0.00 NOT NULL,
    vote_count              NUMBER(10)          DEFAULT 0 NOT NULL,
    popularity              NUMBER(12,4)        DEFAULT 0.0000,
    budget                  NUMBER(15)          DEFAULT 0 NOT NULL,
    revenue                 NUMBER(15)          DEFAULT 0 NOT NULL,
    profit                  NUMBER(15),
    roi_percentage          NUMBER(12,2),
    is_budget_missing       NUMBER(1)           DEFAULT 0 NOT NULL,
    is_revenue_zero         NUMBER(1)           DEFAULT 0 NOT NULL,
    is_profit_calculable    NUMBER(1)           DEFAULT 0 NOT NULL,
    original_language       VARCHAR2(10),
    status                  VARCHAR2(50),
    created_at              TIMESTAMP           DEFAULT SYSTIMESTAMP NOT NULL,
    
    -- Constraints
    CONSTRAINT pk_movies PRIMARY KEY (movie_id),
    CONSTRAINT chk_movies_budget_missing CHECK (is_budget_missing IN (0, 1)),
    CONSTRAINT chk_movies_revenue_zero CHECK (is_revenue_zero IN (0, 1)),
    CONSTRAINT chk_movies_profit_calc CHECK (is_profit_calculable IN (0, 1)),
    CONSTRAINT chk_movies_vote_avg CHECK (vote_average BETWEEN 0.0 AND 10.0)
);

COMMENT ON TABLE MOVIES IS 'Core repository of TMDB movies, ratings, box-office financials, and audit flags.';
COMMENT ON COLUMN MOVIES.vote_average IS 'Community TMDB rating on a scale from 0.0 to 10.0 (Do NOT label as IMDb).';
COMMENT ON COLUMN MOVIES.is_budget_missing IS 'Flag: 1 if production budget was missing/unreported (0 in raw data), else 0.';
COMMENT ON COLUMN MOVIES.is_revenue_zero IS 'Flag: 1 if worldwide box-office revenue was zero/unreported, else 0.';
COMMENT ON COLUMN MOVIES.is_profit_calculable IS 'Flag: 1 if both budget > 0 AND revenue > 0, allowing meaningful profit computation.';

-- ----------------------------------------------------------------------------
-- 2. GENRES TABLE (Lookup Master Dimension)
-- ----------------------------------------------------------------------------
CREATE TABLE GENRES (
    genre_id                NUMBER(10)          NOT NULL,
    genre_name              VARCHAR2(100)       NOT NULL,
    
    -- Constraints
    CONSTRAINT pk_genres PRIMARY KEY (genre_id),
    CONSTRAINT uq_genre_name UNIQUE (genre_name)
);

COMMENT ON TABLE GENRES IS 'Master classification lookup for film genres (e.g., Action, Drama, Animation).';

-- ----------------------------------------------------------------------------
-- 3. MOVIE_GENRES TABLE (Normalized Bridge Entity for M:N Relationship)
-- ----------------------------------------------------------------------------
CREATE TABLE MOVIE_GENRES (
    movie_id                NUMBER(10)          NOT NULL,
    genre_id                NUMBER(10)          NOT NULL,
    genre_name              VARCHAR2(100)       NOT NULL,
    
    -- Constraints
    CONSTRAINT pk_movie_genres PRIMARY KEY (movie_id, genre_id),
    CONSTRAINT fk_mg_movies FOREIGN KEY (movie_id) 
        REFERENCES MOVIES (movie_id) ON DELETE CASCADE,
    CONSTRAINT fk_mg_genres FOREIGN KEY (genre_id) 
        REFERENCES GENRES (genre_id) ON DELETE CASCADE
);

COMMENT ON TABLE MOVIE_GENRES IS 'Associative bridge table mapping movies to one or more genres to prevent grain duplication.';

-- ----------------------------------------------------------------------------
-- 4. PERFORMANCE & ANALYTICAL INDEXES
-- ----------------------------------------------------------------------------
CREATE INDEX idx_movies_release_year ON MOVIES (release_year);
CREATE INDEX idx_movies_vote_average ON MOVIES (vote_average);
CREATE INDEX idx_movies_profit ON MOVIES (profit DESC);
CREATE INDEX idx_movies_revenue ON MOVIES (revenue DESC);
CREATE INDEX idx_movies_flags ON MOVIES (is_profit_calculable, is_budget_missing, is_revenue_zero);

CREATE INDEX idx_mg_genre_id ON MOVIE_GENRES (genre_id);
CREATE INDEX idx_mg_movie_id ON MOVIE_GENRES (movie_id);

COMMIT;
