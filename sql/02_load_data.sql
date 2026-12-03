-- ============================================================================
-- CINELYTICS: ORACLE DATA INGESTION SPECIFICATION
-- Script 02: SQL*Loader Control Specifications & Oracle External Table Scripts
-- Domain: Sports and Entertainment (Movie Ratings & Box-Office Intelligence)
-- ============================================================================

/*
DATA INGESTION OPTIONS IN ORACLE:

METHOD A: Direct Oracle External Tables (Recommended for modern Oracle 19c/21c/23c)
METHOD B: Oracle SQL*Loader Utility (sqlldr)
METHOD C: PL/SQL Bulk Ingestion from APEX / SQL Developer Import Wizard

Below are the production scripts for Method A (External Tables) and Method B (SQL*Loader).
*/

-- ----------------------------------------------------------------------------
-- METHOD A: ORACLE EXTERNAL TABLE DEFINITIONS
-- Place processed CSVs into Oracle Directory Object: DATA_DIR (e.g., /opt/oracle/data)
-- ----------------------------------------------------------------------------

-- 1. Create Directory Object (Requires DBA / CREATE DIRECTORY privilege)
-- CREATE OR REPLACE DIRECTORY cinelytics_dir AS 'c:\Users\krman\OneDrive\Desktop\CineLytics\data\processed';

-- 2. External Table for Cleaned Movies
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE EXT_CLEANED_MOVIES';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

CREATE TABLE EXT_CLEANED_MOVIES (
    movie_id                NUMBER(10),
    title                   VARCHAR2(500),
    original_title          VARCHAR2(500),
    release_date            VARCHAR2(20),
    release_year            NUMBER(4),
    runtime                 NUMBER(6,2),
    genre_names             VARCHAR2(1000),
    genre_count             NUMBER(3),
    vote_average            NUMBER(4,2),
    vote_count              NUMBER(10),
    popularity              NUMBER(12,4),
    budget                  NUMBER(15),
    revenue                 NUMBER(15),
    profit                  NUMBER(15),
    roi_percentage          NUMBER(12,2),
    is_budget_missing       NUMBER(1),
    is_revenue_zero         NUMBER(1),
    is_profit_calculable    NUMBER(1),
    original_language       VARCHAR2(10),
    status                  VARCHAR2(50)
)
ORGANIZATION EXTERNAL (
    TYPE ORACLE_LOADER
    DEFAULT DIRECTORY cinelytics_dir
    ACCESS PARAMETERS (
        RECORDS DELIMITED BY NEWLINE
        SKIP 1
        FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
        MISSING FIELD VALUES ARE NULL
    )
    LOCATION ('cleaned_movies.csv')
)
REJECT LIMIT UNLIMITED;

-- 3. Populate Native Relational MOVIES Table from External Table
-- INSERT INTO MOVIES (
--     movie_id, title, original_title, release_date, release_year,
--     runtime, genre_names, genre_count, vote_average, vote_count,
--     popularity, budget, revenue, profit, roi_percentage,
--     is_budget_missing, is_revenue_zero, is_profit_calculable,
--     original_language, status
-- )
-- SELECT 
--     movie_id, title, original_title, 
--     TO_DATE(release_date, 'YYYY-MM-DD'),
--     release_year, runtime, genre_names, genre_count,
--     vote_average, vote_count, popularity, budget, revenue,
--     profit, roi_percentage, is_budget_missing, is_revenue_zero,
--     is_profit_calculable, original_language, status
-- FROM EXT_CLEANED_MOVIES;


-- ----------------------------------------------------------------------------
-- METHOD B: SQL*LOADER (sqlldr) CONTROL FILE SPECIFICATIONS
-- ----------------------------------------------------------------------------

/*
CONTROL FILE 1: load_movies.ctl
Command: sqlldr userid=cinelytics_user/password@ORCL control=load_movies.ctl log=load_movies.log

LOAD DATA
INFILE 'data/processed/cleaned_movies.csv'
BADFILE 'load_movies.bad'
DISCARDFILE 'load_movies.dsc'
APPEND INTO TABLE MOVIES
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    movie_id            INTEGER EXTERNAL,
    title               CHAR(500),
    original_title      CHAR(500),
    release_date        DATE "YYYY-MM-DD",
    release_year        INTEGER EXTERNAL,
    runtime             DECIMAL EXTERNAL,
    genre_names         CHAR(1000),
    genre_count         INTEGER EXTERNAL,
    vote_average        DECIMAL EXTERNAL,
    vote_count          INTEGER EXTERNAL,
    popularity          DECIMAL EXTERNAL,
    budget              INTEGER EXTERNAL,
    revenue             INTEGER EXTERNAL,
    profit              INTEGER EXTERNAL,
    roi_percentage      DECIMAL EXTERNAL,
    is_budget_missing   INTEGER EXTERNAL,
    is_revenue_zero     INTEGER EXTERNAL,
    is_profit_calculable INTEGER EXTERNAL,
    original_language   CHAR(10),
    status              CHAR(50)
)
*/

/*
CONTROL FILE 2: load_genres.ctl
Command: sqlldr userid=cinelytics_user/password@ORCL control=load_genres.ctl log=load_genres.log

LOAD DATA
INFILE 'data/processed/genres.csv'
APPEND INTO TABLE GENRES
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    genre_id            INTEGER EXTERNAL,
    genre_name          CHAR(100)
)
*/

/*
CONTROL FILE 3: load_movie_genres.ctl
Command: sqlldr userid=cinelytics_user/password@ORCL control=load_movie_genres.ctl log=load_movie_genres.log

LOAD DATA
INFILE 'data/processed/movie_genres.csv'
APPEND INTO TABLE MOVIE_GENRES
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    movie_id            INTEGER EXTERNAL,
    genre_id            INTEGER EXTERNAL,
    genre_name          CHAR(100)
)
*/

-- ----------------------------------------------------------------------------
-- VERIFICATION QUERIES AFTER INGESTION
-- ----------------------------------------------------------------------------
-- SELECT 'MOVIES' AS table_name, COUNT(*) AS record_count FROM MOVIES
-- UNION ALL
-- SELECT 'GENRES' AS table_name, COUNT(*) AS record_count FROM GENRES
-- UNION ALL
-- SELECT 'MOVIE_GENRES' AS table_name, COUNT(*) AS record_count FROM MOVIE_GENRES;
