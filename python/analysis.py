"""
CINELYTICS: Exploratory Data Analysis & Analytical Metrics Aggregation
Dataset: TMDB 5000 Movies
Author: CineLytics Analytics Team
"""

import os
import pandas as pd
import numpy as np

def run_analytical_aggregations(processed_dir):
    """Compute genre intelligence, yearly trends, and top 10 box-office champions."""
    print("[1/4] Loading cleaned dataset and genre bridge table...")
    movies_path = os.path.join(processed_dir, 'cleaned_movies.csv')
    bridge_path = os.path.join(processed_dir, 'movie_genres.csv')

    movies_df = pd.read_csv(movies_path)
    bridge_df = pd.read_csv(bridge_path)

    # 1. Overall Portfolio KPIs (Unique Movie Level - Non-Duplicated)
    total_movies = len(movies_df)
    overall_avg_rating = movies_df['vote_average'].mean()
    total_portfolio_rev = movies_df['revenue'].sum()
    total_portfolio_budget = movies_df['budget'].sum()
    total_portfolio_profit = movies_df[movies_df['is_profit_calculable'] == 1]['profit'].sum()
    valid_runtime_df = movies_df[movies_df['runtime'] > 0]
    avg_portfolio_runtime = valid_runtime_df['runtime'].mean()

    print("\n--- OVERALL PORTFOLIO KPIs (DEDUPLICATED) ---")
    print(f"Total Movies: {total_movies:,}")
    print(f"Average TMDB Rating: {overall_avg_rating:.2f} / 10")
    print(f"Total Box Office Revenue: ${total_portfolio_rev:,.2f}")
    print(f"Total Production Budget: ${total_portfolio_budget:,.2f}")
    print(f"Total Calculable Profit: ${total_portfolio_profit:,.2f}")
    print(f"Average Movie Runtime: {avg_portfolio_runtime:.1f} minutes\n")

    # 2. Genre-Level Intelligence (Bridge Table Join)
    # Note: Genre metrics attribute full movie financial amounts to each associated genre.
    # Genre totals are NON-ADDITIVE across genres because multi-genre movies appear in multiple genres.
    print("[2/4] Aggregating Genre-Level Intelligence metrics...")
    mg_merged = pd.merge(bridge_df, movies_df, on='movie_id')

    genre_metrics = []
    for gname, group in mg_merged.groupby('genre_name'):
        movie_cnt = group['movie_id'].nunique()
        avg_rating = group['vote_average'].mean()
        
        # Financial aggregations
        rev_movies = group[group['revenue'] > 0]
        tot_rev = rev_movies['revenue'].sum()
        avg_rev = rev_movies['revenue'].mean() if len(rev_movies) > 0 else 0.0

        budget_movies = group[group['budget'] > 0]
        tot_budget = budget_movies['budget'].sum()
        avg_budget = budget_movies['budget'].mean() if len(budget_movies) > 0 else 0.0

        profit_movies = group[group['is_profit_calculable'] == 1]
        tot_profit = profit_movies['profit'].sum()
        avg_profit = profit_movies['profit'].mean() if len(profit_movies) > 0 else 0.0

        roi_pct = ((tot_rev - tot_budget) / tot_budget * 100) if tot_budget > 0 else 0.0

        genre_metrics.append({
            'genre_name': gname,
            'movie_count': movie_cnt,
            'avg_tmdb_rating': round(avg_rating, 2),
            'total_revenue': tot_rev,
            'avg_revenue': round(avg_rev, 2),
            'total_budget': tot_budget,
            'avg_budget': round(avg_budget, 2),
            'total_profit': tot_profit,
            'avg_profit': round(avg_profit, 2),
            'roi_percentage': round(roi_pct, 2)
        })

    genre_analysis_df = pd.DataFrame(genre_metrics)
    genre_analysis_df.sort_values(by='total_revenue', ascending=False, inplace=True)
    genre_analysis_df['revenue_rank'] = range(1, len(genre_analysis_df) + 1)

    # 3. Yearly Trends Analysis
    print("[3/4] Aggregating Longitudinal / Yearly Box Office Performance...")
    yearly_df = movies_df[movies_df['release_year'].notna()].copy()
    yearly_df['release_year'] = yearly_df['release_year'].astype(int)

    yearly_metrics = []
    for yr, group in yearly_df.groupby('release_year'):
        movie_cnt = len(group)
        avg_rating = group['vote_average'].mean()
        tot_rev = group['revenue'].sum()
        tot_budget = group['budget'].sum()
        profit_sub = group[group['is_profit_calculable'] == 1]
        tot_profit = profit_sub['profit'].sum()
        runtimes = group[group['runtime'] > 0]
        avg_rt = runtimes['runtime'].mean() if len(runtimes) > 0 else 0.0

        yearly_metrics.append({
            'release_year': yr,
            'movie_count': movie_cnt,
            'avg_tmdb_rating': round(avg_rating, 2),
            'total_revenue': tot_rev,
            'total_budget': tot_budget,
            'total_profit': tot_profit,
            'avg_runtime': round(avg_rt, 1)
        })

    yearly_analysis_df = pd.DataFrame(yearly_metrics).sort_values(by='release_year')

    # 4. Top 10 Movies by Profit
    print("[4/4] Extracting Top 10 Box Office Profit Champions...")
    valid_profit_df = movies_df[movies_df['is_profit_calculable'] == 1].copy()
    top_10_profit_df = valid_profit_df.sort_values(by='profit', ascending=False).head(10)[
        ['movie_id', 'title', 'release_year', 'genre_names', 'budget', 'revenue', 'profit', 'roi_percentage', 'vote_average', 'vote_count']
    ]
    top_10_profit_df['profit_rank'] = range(1, 11)

    # 5. Export Analytical Files
    genre_out = os.path.join(processed_dir, 'genre_analysis.csv')
    yearly_out = os.path.join(processed_dir, 'yearly_analysis.csv')
    top10_out = os.path.join(processed_dir, 'top_10_movies_by_profit.csv')

    genre_analysis_df.to_csv(genre_out, index=False)
    yearly_analysis_df.to_csv(yearly_out, index=False)
    top_10_profit_df.to_csv(top10_out, index=False)

    print(f"      - Saved: {genre_out}")
    print(f"      - Saved: {yearly_out}")
    print(f"      - Saved: {top10_out}")
    print(">>> Analytical Pipeline executed successfully!\n")

    return genre_analysis_df, yearly_analysis_df, top_10_profit_df

if __name__ == '__main__':
    proc_dir = os.path.join('data', 'processed')
    run_analytical_aggregations(proc_dir)
