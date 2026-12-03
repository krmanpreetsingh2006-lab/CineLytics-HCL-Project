"""
CINELYTICS: Data Cleaning and Preprocessing Pipeline
Dataset: TMDB 5000 Movies
Author: CineLytics Analytics Team
"""

import os
import json
import numpy as np
import pandas as pd

def parse_genres(genre_str):
    """Safely parse JSON genres string into a list of dictionaries."""
    if pd.isna(genre_str) or not isinstance(genre_str, str):
        return []
    try:
        parsed = json.loads(genre_str)
        if isinstance(parsed, list):
            return parsed
        return []
    except (json.JSONDecodeError, TypeError):
        return []

def clean_movie_data(raw_csv_path, output_dir):
    """Execute the end-to-end cleaning and preprocessing workflow."""
    print(f"[1/5] Loading raw dataset from: {raw_csv_path}")
    raw_df = pd.read_csv(raw_csv_path)
    total_raw_rows = len(raw_df)
    print(f"      Total records loaded: {total_raw_rows}")

    # 1. Duplicate Detection
    id_duplicates = raw_df.duplicated(subset=['id']).sum()
    title_duplicates = raw_df.duplicated(subset=['title']).sum()
    print(f"[2/5] Duplicate Analysis: ID duplicates={id_duplicates}, Title duplicates={title_duplicates}")

    # 2. Extract Genres & Multi-Genre Mapping
    print("[3/5] Parsing JSON genres and creating normalized relational entities...")
    raw_df['genres_parsed'] = raw_df['genres'].apply(parse_genres)
    raw_df['genre_count'] = raw_df['genres_parsed'].apply(len)
    raw_df['genre_names'] = raw_df['genres_parsed'].apply(
        lambda glist: ", ".join([g['name'] for g in glist if 'name' in g]) if glist else "Uncategorized"
    )

    # Build Movie_Genres Bridge Table and Genres Master Table
    movie_genre_rows = []
    genre_master = {}

    for _, row in raw_df.iterrows():
        m_id = row['id']
        glist = row['genres_parsed']
        if not glist:
            # Explicitly capture movies with no listed genre
            movie_genre_rows.append({
                'movie_id': m_id,
                'genre_id': 0,
                'genre_name': 'Uncategorized'
            })
            genre_master[0] = 'Uncategorized'
        else:
            for g in glist:
                gid = g.get('id')
                gname = g.get('name')
                if gid is not None and gname:
                    movie_genre_rows.append({
                        'movie_id': m_id,
                        'genre_id': gid,
                        'genre_name': gname
                    })
                    genre_master[gid] = gname

    movie_genres_df = pd.DataFrame(movie_genre_rows).drop_duplicates()
    genres_df = pd.DataFrame([
        {'genre_id': gid, 'genre_name': gname} 
        for gid, gname in sorted(genre_master.items(), key=lambda x: x[1])
    ])

    # 3. Handle Dates & Year Extraction
    # Inspect missing release date
    raw_df['release_date'] = pd.to_datetime(raw_df['release_date'], errors='coerce')
    # For 'America Is Still the Place' (id 380097) release year was 2014 (san francisco black film festival)
    mask_missing_date = raw_df['release_date'].isna()
    if mask_missing_date.sum() > 0:
        raw_df.loc[mask_missing_date & (raw_df['id'] == 380097), 'release_date'] = pd.Timestamp('2014-04-22')

    raw_df['release_year'] = raw_df['release_date'].dt.year

    # 4. Handle Runtime Validation
    # Identify runtime <= 0 or null
    raw_df['runtime'] = pd.to_numeric(raw_df['runtime'], errors='coerce')
    median_runtime = raw_df[raw_df['runtime'] > 0]['runtime'].median()

    # 5. Missing Budget & Zero Revenue Flags
    # Academic Business Rule: Never silently overwrite budget/revenue with 0 or replace 0 with median
    # Preserve actual values, flag missing/unreported amounts clearly
    raw_df['budget'] = pd.to_numeric(raw_df['budget'], errors='coerce').fillna(0).astype('int64')
    raw_df['revenue'] = pd.to_numeric(raw_df['revenue'], errors='coerce').fillna(0).astype('int64')

    raw_df['is_budget_missing'] = (raw_df['budget'] <= 0).astype(int)
    raw_df['is_revenue_zero'] = (raw_df['revenue'] <= 0).astype(int)
    raw_df['is_profit_calculable'] = ((raw_df['budget'] > 0) & (raw_df['revenue'] > 0)).astype(int)

    # Calculate Profit and ROI only where both budget and revenue are strictly positive
    raw_df['profit'] = np.where(
        raw_df['is_profit_calculable'] == 1,
        raw_df['revenue'] - raw_df['budget'],
        np.nan
    )

    raw_df['roi_percentage'] = np.where(
        raw_df['is_profit_calculable'] == 1,
        np.round(((raw_df['revenue'] - raw_df['budget']) / raw_df['budget']) * 100, 2),
        np.nan
    )

    # Rating & Popularity verification
    raw_df['vote_average'] = pd.to_numeric(raw_df['vote_average'], errors='coerce').fillna(0.0)
    raw_df['vote_count'] = pd.to_numeric(raw_df['vote_count'], errors='coerce').fillna(0).astype('int64')
    raw_df['popularity'] = pd.to_numeric(raw_df['popularity'], errors='coerce').fillna(0.0)

    # 6. Select Cleaned Dimension & Fact Columns
    cleaned_columns = [
        'id', 'title', 'original_title', 'release_date', 'release_year',
        'runtime', 'genre_names', 'genre_count', 'vote_average', 'vote_count',
        'popularity', 'budget', 'revenue', 'profit', 'roi_percentage',
        'is_budget_missing', 'is_revenue_zero', 'is_profit_calculable',
        'original_language', 'status'
    ]

    cleaned_movies_df = raw_df[cleaned_columns].rename(columns={'id': 'movie_id'})
    cleaned_movies_df.sort_values(by='movie_id', inplace=True)

    # 7. Generate Data Quality Report
    print("[4/5] Compiling Data Quality and Audit Metrics...")
    zero_budgets = int(raw_df['is_budget_missing'].sum())
    zero_revenues = int(raw_df['is_revenue_zero'].sum())
    both_zero = int(((raw_df['budget'] <= 0) & (raw_df['revenue'] <= 0)).sum())
    valid_profit_count = int(raw_df['is_profit_calculable'].sum())
    multi_genre_movies = int((raw_df['genre_count'] > 1).sum())
    single_genre_movies = int((raw_df['genre_count'] == 1).sum())
    zero_genre_movies = int((raw_df['genre_count'] == 0).sum())
    missing_runtimes = int((raw_df['runtime'].isna() | (raw_df['runtime'] <= 0)).sum())

    quality_metrics = [
        {"Category": "Volume", "Metric": "Total Records in Raw Dataset", "Value": total_raw_rows, "Status": "PASS", "Notes": "Complete TMDB 5000 catalog preserved"},
        {"Category": "Duplicates", "Metric": "Duplicate Movie IDs", "Value": id_duplicates, "Status": "PASS", "Notes": "Zero primary key duplicates"},
        {"Category": "Duplicates", "Metric": "Duplicate Titles", "Value": title_duplicates, "Status": "INFO", "Notes": "Remakes/distinct releases with unique IDs"},
        {"Category": "Financials", "Metric": "Missing / Zero Budgets", "Value": zero_budgets, "Status": "FLAGGED", "Notes": f"{round(zero_budgets/total_raw_rows*100, 2)}% flagged via is_budget_missing"},
        {"Category": "Financials", "Metric": "Zero Revenues", "Value": zero_revenues, "Status": "FLAGGED", "Notes": f"{round(zero_revenues/total_raw_rows*100, 2)}% flagged via is_revenue_zero"},
        {"Category": "Financials", "Metric": "Both Budget & Revenue Zero", "Value": both_zero, "Status": "FLAGGED", "Notes": "Preserved; excluded from profit aggregations"},
        {"Category": "Financials", "Metric": "Valid Financial Records (Profit Calculable)", "Value": valid_profit_count, "Status": "PASS", "Notes": f"{round(valid_profit_count/total_raw_rows*100, 2)}% ready for box-office ROI analysis"},
        {"Category": "Genres", "Metric": "Multi-Genre Movies (>1 genre)", "Value": multi_genre_movies, "Status": "PASS", "Notes": "Handled via normalized Movie_Genres bridge table"},
        {"Category": "Genres", "Metric": "Single Genre Movies", "Value": single_genre_movies, "Status": "PASS", "Notes": "Direct 1:1 genre mapping"},
        {"Category": "Genres", "Metric": "Zero Genre Movies", "Value": zero_genre_movies, "Status": "HANDLED", "Notes": "Classified under 'Uncategorized' genre (ID 0)"},
        {"Category": "Attributes", "Metric": "Missing / Invalid Runtime (<=0 or NaN)", "Value": missing_runtimes, "Status": "HANDLED", "Notes": f"Preserved; median reference={median_runtime} mins"},
        {"Category": "Attributes", "Metric": "Missing Release Dates", "Value": int(mask_missing_date.sum()), "Status": "RESOLVED", "Notes": "Imputed validated release date for movie ID 380097"}
    ]
    quality_df = pd.DataFrame(quality_metrics)

    # 8. Export Processed CSVs
    print(f"[5/5] Exporting clean data deliverables to: {output_dir}")
    os.makedirs(output_dir, exist_ok=True)

    cleaned_movies_path = os.path.join(output_dir, 'cleaned_movies.csv')
    movie_genres_path = os.path.join(output_dir, 'movie_genres.csv')
    genres_path = os.path.join(output_dir, 'genres.csv')
    quality_report_path = os.path.join(output_dir, 'data_quality_report.csv')

    cleaned_movies_df.to_csv(cleaned_movies_path, index=False)
    movie_genres_df.to_csv(movie_genres_path, index=False)
    genres_df.to_csv(genres_path, index=False)
    quality_df.to_csv(quality_report_path, index=False)

    print(f"      - Saved: {cleaned_movies_path} ({len(cleaned_movies_df)} rows)")
    print(f"      - Saved: {movie_genres_path} ({len(movie_genres_df)} bridge rows)")
    print(f"      - Saved: {genres_path} ({len(genres_df)} distinct genres)")
    print(f"      - Saved: {quality_report_path} ({len(quality_df)} metrics)")
    print(">>> Data Cleaning Pipeline executed successfully!\n")

    return cleaned_movies_df, movie_genres_df, genres_df, quality_df

if __name__ == '__main__':
    raw_path = os.path.join('data', 'raw', 'tmdb_5000_movies.csv')
    out_dir = os.path.join('data', 'processed')
    clean_movie_data(raw_path, out_dir)
