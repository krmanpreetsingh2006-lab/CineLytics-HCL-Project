# CINELYTICS — Power BI Desktop Complete Setup & Configuration Guide
**Project Title:** Movie Ratings & Box-Office Intelligence  
**Theme:** Premium Cinematic Dark (#0D0F12 Background, Charcoal Panels, Gold & Blue Accents)  
**Deliverables Directory:** `powerbi/`  
**Target File Output:** `powerbi/Cinelytics.pbix`

---

## 1. Quick Ingestion & Data Connection (2 Minutes)

1. Open **Microsoft Power BI Desktop**.
2. Click **Get Data** > **Text/CSV**.
3. Ingest the three processed files located in `data/processed/`:
   - `data/processed/cleaned_movies.csv` (Set table name to: `Cleaned_Movies`)
   - `data/processed/movie_genres.csv` (Set table name to: `Movie_Genres`)
   - `data/processed/genres.csv` (Set table name to: `Genres`)
4. Verify column data types in **Power Query Editor**:
   - `movie_id`: Whole Number
   - `release_date`: Date
   - `release_year`: Whole Number
   - `runtime`: Decimal Number
   - `vote_average`: Decimal Number
   - `vote_count`: Whole Number
   - `budget`, `revenue`, `profit`: Whole Number (Currency formatting: `$#,0`)
   - `roi_percentage`: Decimal Number (Percentage formatting: `0.0%`)
   - `is_budget_missing`, `is_revenue_zero`, `is_profit_calculable`: Whole Number
5. Click **Close & Apply**.

---

## 2. Apply the Cinematic Dark Theme

1. Go to the **View** ribbon at the top.
2. In the **Themes** dropdown, click **Browse for themes...**.
3. Select and import `powerbi/Cinelytics_Theme.json`.
4. The canvas background, dark palette, charcoal cards, gold highlights, and typography will be automatically applied.

---

## 3. Data Model Relationships (Star/Snowflake Schema)

Navigate to the **Model View** (icon on left pane) and configure relationships:

1. **Genres to Movie_Genres**:
   - Drag `Genres[genre_id]` to `Movie_Genres[genre_id]`.
   - Cardinality: **One to many (1:*)**
   - Cross filter direction: **Single**
2. **Cleaned_Movies to Movie_Genres**:
   - Drag `Cleaned_Movies[movie_id]` to `Movie_Genres[movie_id]`.
   - Cardinality: **One to many (1:*)**
   - Cross filter direction: **Both** (Enables filtering movie attributes when selecting genres).
3. Hide foreign key fields (`Movie_Genres[genre_id]`, `Movie_Genres[movie_id]`) from report view to keep the field list clean.

---

## 4. DAX Measures Creation

1. On the **Home** ribbon, click **Enter Data**. Name the table `_Measures` and click **Load**.
2. In the `_Measures` table, click **New Measure** and copy-paste each measure from `powerbi/DAX_Measures.dax`:
   - `Total Movies`
   - `Average TMDB Rating`
   - `Total Revenue`
   - `Total Budget`
   - `Total Profit`
   - `Average Profit`
   - `Average Runtime`
   - `Portfolio ROI %`
   - `Genre Movie Count`
   - `Genre Average Rating`
   - `Genre Total Revenue`
   - `Genre Total Profit`
   - `Genre ROI %`
   - `Year-wise Revenue`
   - `YoY Revenue Growth %`
   - `Top 10 Profit Rank`
   - `Is Top 10 Profit`
   - `Missing Budget Count`
   - `Zero Revenue Count`
   - `Valid Commercial Movies Count`
   - `Multi-Genre Movie Count`
   - `Missing Runtime Count`
3. Delete the blank `Column1` from `_Measures` table.

---

## 5. Page-by-Page Visual Construction

### PAGE 1 — CINEMATIC OVERVIEW

#### Canvas Header
- Title: **CINELYTICS | Cinematic Overview**
- Subtitle: *Executive Movie Ratings & Box-Office Intelligence*

#### Top KPI Cards (Y=80, Height=90)
1. **Total Movies**: Measure `[Total Movies]` (Display: `4,803`)
2. **Avg TMDB Rating**: Measure `[Average TMDB Rating]` (Display: `6.09 / 10`)
3. **Total Box Office Revenue**: Measure `[Total Revenue]` (Display: `$395.1B`)
4. **Total Production Budget**: Measure `[Total Budget]` (Display: `$139.5B`)
5. **Total Net Profit**: Measure `[Total Profit]` (Display: `$260.2B`)
6. **Avg Runtime**: Measure `[Average Runtime]` (Display: `107.7 min`)

#### Visuals Grid
- **Year-wise Revenue Trend** (Area / Line Chart):
  - X-Axis: `Cleaned_Movies[release_year]` (Filter: 1980 - 2016)
  - Y-Axis: `[Total Revenue]`
  - Secondary Y-Axis: `[Average TMDB Rating]`
  - Line color: `#38BDF8` (Electric Blue) & `#E5A93C` (Gold)
- **Genre-wise Box Office Revenue** (Clustered Bar Chart):
  - Y-Axis: `Genres[genre_name]`
  - X-Axis: `[Genre Total Revenue]`
  - Data Color: `#E5A93C`
- **Genre-wise Average TMDB Rating** (Clustered Bar Chart):
  - Y-Axis: `Genres[genre_name]`
  - X-Axis: `[Genre Average Rating]` (X-Axis min=5.0, max=7.5)
  - Data Color: `#8B5CF6`
- **Top 10 Movies by Profit** (Horizontal Bar Chart):
  - Y-Axis: `Cleaned_Movies[title]`
  - X-Axis: `[Total Profit]`
  - Top N Filter: Top 10 by `[Total Profit]`
- **Budget vs. Worldwide Revenue Scatter Plot**:
  - Values: `Cleaned_Movies[title]`
  - X-Axis: `Cleaned_Movies[budget]`
  - Y-Axis: `Cleaned_Movies[revenue]`
  - Size: `Cleaned_Movies[vote_count]`
  - Color: `Genres[genre_name]`

---

### PAGE 2 — GENRE INTELLIGENCE

#### Visuals
1. **Genre Performance Matrix / Table**:
   - Rows: `Genres[genre_name]`
   - Values: `[Genre Movie Count]`, `[Genre Average Rating]`, `[Genre Total Revenue]`, `[Genre Total Budget]`, `[Genre Total Profit]`, `[Genre ROI %]`
   - Conditional Formatting: Background color scale on `[Genre Total Profit]` (Charcoal to Gold)
2. **Genre Market Share (Donut Chart)**:
   - Legend: `Genres[genre_name]`
   - Values: `[Genre Total Revenue]`
3. **Genre Rating vs. Commercial Volume (Bubble Chart)**:
   - X-Axis: `[Genre Movie Count]`
   - Y-Axis: `[Genre Average Rating]`
   - Size: `[Genre Total Revenue]`
4. **Drill-down Feature**:
   - Right-click any genre row/bubble > Drill through to Page 4 (Movie Explorer) to inspect every individual title in that genre!

---

### PAGE 3 — BOX OFFICE & PROFITABILITY

#### Visuals
1. **Top 10 Box Office Profit Champions (Table with Data Bars)**:
   - Columns: `Rank`, `title`, `release_year`, `genre_names`, `budget`, `revenue`, `profit`, `roi_percentage`, `vote_average`
   - Sorted descending by `profit`
2. **Highest Grossing Movies (Top 10 Worldwide Revenue)**:
   - Visual: Stacked Bar Chart comparing `budget` vs `profit` contributing to `revenue`.
3. **Production Budget vs Net Profit Scatter**:
   - Displays risk vs return profile across genres.
4. **Commercial Profit Distribution by Release Decade**:
   - X-Axis: Decade (`1980s`, `1990s`, `2000s`, `2010s`)
   - Y-Axis: Total Profit ($B)

---

### PAGE 4 — MOVIE EXPLORER & DATA QUALITY

#### Interactive Slicers Panel (Left Sidebar)
- **Release Year Range**: Between slider (`1916` to `2017`)
- **Genre Dropdown**: Multi-select dropdown from `Genres[genre_name]`
- **TMDB Rating Range**: Between slider (`0.0` to `10.0`)
- **Minimum Vote Count**: Greater than slider (`0` to `14,000`)

#### Data Quality & Audit KPI Cards
1. **Missing Budget Count**: `1,037` (21.6% of catalog)
2. **Zero Revenue Count**: `1,427` (29.7% of catalog)
3. **Multi-Genre Movies**: `3,875` (80.7% of catalog)
4. **Valid Profit Movies**: `3,229` (67.2% of catalog)
5. **Missing Runtime Count**: `37` (0.8% of catalog)

#### Master Searchable Movie Table
- Search Box enabled on `title`
- Columns:
  1. `movie_id`
  2. `title`
  3. `release_year`
  4. `genre_names`
  5. `vote_average` (TMDB Rating)
  6. `vote_count`
  7. `budget`
  8. `revenue`
  9. `profit`
  10. `runtime`
- Sorting: Multi-column sort supported (Shift + click header)

---

## 6. Verification Checklist Before Presentation

- [x] Cleaned data matches Python pipeline deduplicated totals ($395.1B Rev, $260.2B Profit).
- [x] Action genre displays 1,154 movies, 5.99 avg rating, $162.96B revenue.
- [x] Drama genre displays 2,297 movies, 6.39 avg rating, $119.71B revenue.
- [x] Animation genre displays 234 movies, 6.34 avg rating, $52.81B revenue.
- [x] Avatar is #1 with $2.55B profit, followed by Titanic ($1.65B) and Jurassic World ($1.36B).
- [x] Slicers interact dynamically with all charts.
- [x] Save file as `powerbi/Cinelytics.pbix`.
