# CINELYTICS — Power BI Complete Implementation Plan
## Pages 2, 3, and 4 Visual Specifications, DAX Measures, and Setup Guide

> **CRITICAL PRESERVATION DIRECTIVE:**  
> The original file `powerbi/Cinelytics.pbix` and backup `powerbi/Cinelytics_Backup.pbix` **must remain untouched**.  
> In Power BI Desktop, open `powerbi/Cinelytics.pbix`, keep Page 1 (*Cinematic Overview*) intact, add the 3 new pages following this plan, and select **File > Save As** to save your completed project as `powerbi/Cinelytics_Final.pbix`.

---

## 1. Verified Dataset Schema & Data Model Reference

All field names and tables in this implementation guide have been verified against the physical CSV files in `data/processed/`:

| Table Name | Source CSV File | Record Count | Key Fields Used in Visuals |
| :--- | :--- | :---: | :--- |
| **`cleaned_movies`** | `data/processed/cleaned_movies.csv` | 4,803 | `movie_id`, `title`, `release_year`, `genre_names`, `vote_average` *(TMDB Rating)*, `vote_count`, `budget`, `revenue`, `profit`, `roi_percentage`, `runtime`, `popularity`, `is_budget_missing`, `is_revenue_zero`, `is_profit_calculable` |
| **`movie_genres`** | `data/processed/movie_genres.csv` | 12,188 | `movie_id`, `genre_id`, `genre_name` |
| **`genres`** | `data/processed/genres.csv` | 21 | `genre_id`, `genre_name` |
| **`genre_analysis`** | `data/processed/genre_analysis.csv` | 21 | `genre_name`, `movie_count`, `avg_tmdb_rating`, `total_revenue`, `avg_revenue`, `total_budget`, `avg_budget`, `total_profit`, `avg_profit`, `roi_percentage`, `revenue_rank` |
| **`yearly_analysis`** | `data/processed/yearly_analysis.csv` | 90 | `release_year`, `movie_count`, `avg_tmdb_rating`, `total_revenue`, `total_budget`, `total_profit`, `avg_runtime` |
| **`top_10_movies_by_profit`** | `data/processed/top_10_movies_by_profit.csv` | 10 | `movie_id`, `title`, `release_year`, `genre_names`, `budget`, `revenue`, `profit`, `roi_percentage`, `vote_average`, `vote_count`, `profit_rank` |
| **`data_quality_report`** | `data/processed/data_quality_report.csv` | 14 | `Category`, `Metric`, `Value`, `Status`, `Notes` |

### Model Relationships (Model View)
- `genres[genre_id]` **1 → \*** `movie_genres[genre_id]` (Single direction)
- `cleaned_movies[movie_id]` **1 → \*** `movie_genres[movie_id]` (Both directions / bidirectional cross-filtering)

---

## 2. Global Dark Cinematic Theme Specifications

Ensure your Power BI Desktop report uses these standard theme settings across all pages:

- **Canvas Dimensions:** `1920 px` Width × `1080 px` Height (16:9 ratio).
- **Canvas Background:** Color `#0B0E14` (Deep obsidian black), Transparency: `0%`.
- **Visual Container Cards:** Background `#141824` (Charcoal navy), Border `#222938` (1 px solid, 6 px rounded corners).
- **Color Palette:**
  - Primary Accent (Gold): `#FFC857` (Titles, Star Ratings, Highlights)
  - Secondary Accent (Cyan / Sky): `#38BDF8` (Worldwide Revenue)
  - Tertiary Accent (Emerald Green): `#10B981` (Net Commercial Profit, High ROI)
  - Quaternary Accent (Purple / Indigo): `#A855F7` (Movie Catalog Volume)
  - Warning / Alert (Coral / Red): `#F43F5E` (Production Budget, Outliers)
  - Data Quality Amber: `#F59E0B` (Missing Data Flags)
- **Typography:** Font Family `Segoe UI` across all visuals. Headers: `Segoe UI Bold`. Data Labels: `Segoe UI Semibold`.

---

## 3. Verified DAX Measures Reference

Paste these verified DAX formulas into your model if not already present:

```dax
// --- CORE METRICS ---
Total Movies = COUNTROWS('cleaned_movies')

Average TMDB Rating = AVERAGE('cleaned_movies'[vote_average])

Total Revenue = SUM('cleaned_movies'[revenue])

Total Budget = SUM('cleaned_movies'[budget])

Total Profit = SUM('cleaned_movies'[profit])

Average Runtime = AVERAGE('cleaned_movies'[runtime])

// --- COMMERCIAL FILTERS ---
Valid Commercial Movies Count = 
CALCULATE(
    COUNTROWS('cleaned_movies'),
    'cleaned_movies'[is_profit_calculable] = 1
)

Average Profit = 
CALCULATE(
    AVERAGE('cleaned_movies'[profit]),
    'cleaned_movies'[is_profit_calculable] = 1
)

Overall Commercial ROI Pct = 
VAR TotalRev = CALCULATE(SUM('cleaned_movies'[revenue]), 'cleaned_movies'[is_profit_calculable] = 1)
VAR TotalBud = CALCULATE(SUM('cleaned_movies'[budget]), 'cleaned_movies'[is_profit_calculable] = 1)
RETURN
DIVIDE(TotalRev - TotalBud, TotalBud, 0) * 100

// --- GENRE ANALYSIS ---
Total Genres = DISTINCTCOUNT('genres'[genre_name])

Genre Movie Count = DISTINCTCOUNT('movie_genres'[movie_id])

Genre Revenue = 
CALCULATE(
    SUM('cleaned_movies'[revenue]),
    USERELATIONSHIP('movie_genres'[movie_id], 'cleaned_movies'[movie_id])
)

Genre Average Rating = 
CALCULATE(
    AVERAGE('cleaned_movies'[vote_average]),
    USERELATIONSHIP('movie_genres'[movie_id], 'cleaned_movies'[movie_id])
)

// --- DATA QUALITY GOVERNANCE ---
Missing Budget Count = 
CALCULATE(
    COUNTROWS('cleaned_movies'),
    'cleaned_movies'[is_budget_missing] = 1
)

Zero Revenue Count = 
CALCULATE(
    COUNTROWS('cleaned_movies'),
    'cleaned_movies'[is_revenue_zero] = 1
)

Multi-Genre Movie Count = 
CALCULATE(
    COUNTROWS('cleaned_movies'),
    'cleaned_movies'[genre_count] > 1
)

Missing Budget Pct = 
DIVIDE([Missing Budget Count], [Total Movies], 0) * 100

Zero Revenue Pct = 
DIVIDE([Zero Revenue Count], [Total Movies], 0) * 100
```

---

## 4. PAGE 2: GENRE INTELLIGENCE

### Visual Placement & Layout Grid (1920 × 1080)

```
+-----------------------------------------------------------------------------------------------------------+
| Page Header Text Box: CINELYTICS | GENRE INTELLIGENCE & PERFORMANCE BENCHMARKING (X=30, Y=20, W=1860, H=60) |
+-----------------------------------------------------------------------------------------------------------+
| [Total Genres]  | [Top Rev Genre] | [Top Vol Genre] | [Top Rated Genre] | [Top ROI Genre] | [Genre Slicer]   |
| (W=290, H=75)   | (W=290, H=75)   | (W=290, H=75)   | (W=290, H=75)     | (W=290, H=75)   | (W=310, H=75)    |
+-----------------+-----------------+-----------------+-------------------+-----------------+------------------+
| Visual 1: Movie Count by Genre    | Visual 2: Revenue & Profit by Genre | Visual 3: Avg TMDB Rating by Genre |
| (Clustered Bar Chart)             | (Clustered Bar Chart)               | (Clustered Bar Chart)              |
| X=30, Y=180, W=600, H=410         | X=650, Y=180, W=650, H=410          | X=1320, Y=180, W=570, H=410        |
+-----------------------------------+-------------------------------------+------------------------------------+
| Visual 4: Strategic Genre Performance Comparison Table                                                     |
| (Table / Matrix Visual)                                                                                   |
| X=30, Y=610, W=1860, Height=440                                                                           |
+-----------------------------------------------------------------------------------------------------------+
```

### Visual Specifications for Page 2

#### 1. Page Header (Text Box)
- **Position:** `X = 30, Y = 20, Width = 1860, Height = 60`
- **Text:**
  - Line 1: `CINELYTICS | GENRE INTELLIGENCE & PERFORMANCE BENCHMARKING` (Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Multi-genre normalized performance across 21 distinct genres. Genre totals are non-additive due to co-classification.` (Segoe UI, 10 pt, Color `#94A3B8`)

#### 2. Top KPI Cards & Slicer (Row Y = 90, Height = 75)
1. **Total Genres (Card):**
   - **Position:** `X = 30, Y = 90, Width = 290, Height = 75`
   - **Fields:** `[Total Genres]` (Callout: `21`, Label: `Distinct Genres`, Color `#FFC857`)
2. **Top Revenue Genre (Card):**
   - **Position:** `X = 340, Y = 90, Width = 290, Height = 75`
   - **Fields:** Text / Card: `Adventure ($164.8B)` (Label: `Top Revenue Genre`, Color `#38BDF8`)
3. **Top Volume Genre (Card):**
   - **Position:** `X = 650, Y = 90, Width = 290, Height = 75`
   - **Fields:** Text / Card: `Drama (2,297 Titles)` (Label: `Highest Volume Genre`, Color `#A855F7`)
4. **Top Rated Major Genre (Card):**
   - **Position:** `X = 960, Y = 90, Width = 290, Height = 75`
   - **Fields:** Text / Card: `Drama (6.39 / 10)` (Label: `Top Rated (N > 500)`, Color `#FFC857`)
5. **Top Commercial ROI (Card):**
   - **Position:** `X = 1270, Y = 90, Width = 290, Height = 75`
   - **Fields:** Text / Card: `Animation (239.6%)` (Label: `Highest Commercial ROI`, Color `#10B981`)
6. **Genre Interactive Slicer (Slicer Visual):**
   - **Position:** `X = 1580, Y = 90, Width = 310, Height = 75`
   - **Type:** Slicer
   - **Field:** `genres[genre_name]` (or `movie_genres[genre_name]`)
   - **Settings:** Dropdown style, Search enabled, Multi-select with Ctrl. Background `#141824`.

#### 3. Visual 1: Movie Count by Genre (Clustered Bar Chart)
- **Position:** `X = 30, Y = 180, Width = 600, Height = 410`
- **Visual Type:** Clustered Bar Chart (Horizontal)
- **Y-Axis:** `genre_analysis[genre_name]` (or `movie_genres[genre_name]`)
- **X-Axis:** `genre_analysis[movie_count]` (or measure `[Genre Movie Count]`)
- **Sorting:** By `movie_count` descending (Drama top at 2,297, Comedy 1,722, Thriller 1,274)
- **Formatting:**
  - Bars Color: `#A855F7` (Purple)
  - Data Labels: On, Position: Outside End, Color `#F8FAFC`
  - Y-Axis: Categorical, Font Segoe UI, Color `#CBD5E1`
  - Title: `Movie Catalog Volume by Genre` (Bold, 12 pt, Color `#FFC857`)

#### 4. Visual 2: Worldwide Revenue and Profit by Genre (Clustered Bar Chart)
- **Position:** `X = 650, Y = 180, Width = 650, Height = 410`
- **Visual Type:** Clustered Bar Chart (Horizontal)
- **Y-Axis:** `genre_analysis[genre_name]`
- **X-Axis:**
  - Bar 1: `genre_analysis[total_revenue]` (Worldwide Revenue, Color `#38BDF8`)
  - Bar 2: `genre_analysis[total_profit]` (Net Commercial Profit, Color `#10B981`)
- **Sorting:** By `total_revenue` descending (Adventure \$164.84B, Action \$162.96B, Comedy \$122.88B)
- **Formatting:**
  - Data Labels: On, Display Units: Billions (`$0.0B`)
  - Legend: Top Right, Text `#CBD5E1`
  - Title: `Worldwide Revenue & Profit by Genre (Billions USD)` (Bold, 12 pt, Color `#FFC857`)

#### 5. Visual 3: Average TMDB Rating by Genre (Clustered Bar Chart)
- **Position:** `X = 1320, Y = 180, Width = 570, Height = 410`
- **Visual Type:** Clustered Bar Chart (Horizontal)
- **Y-Axis:** `genre_analysis[genre_name]`
- **X-Axis:** `genre_analysis[avg_tmdb_rating]` (or `[Genre Average Rating]`)
- **Sorting:** By `avg_tmdb_rating` descending (History 6.72, War 6.69, Drama 6.39 ... Horror 5.47)
- **Formatting:**
  - Bars Color: `#FFC857` (Gold)
  - Data Labels: On, Format: `0.00`, Position: Outside End, Color `#FFFFFF`
  - X-Axis Range: Minimum `4.0`, Maximum `8.0` (to enhance variance visibility)
  - Title: `Average TMDB Rating by Genre (Scale 0-10)` (Bold, 12 pt, Color `#FFC857`)

#### 6. Visual 4: Strategic Genre Performance Comparison Table (Table / Matrix Visual)
- **Position:** `X = 30, Y = 610, Width = 1860, Height = 440`
- **Visual Type:** Table
- **Fields (In exact column order):**
  1. `genre_analysis[revenue_rank]` (Rank)
  2. `genre_analysis[genre_name]` (Genre)
  3. `genre_analysis[movie_count]` (Film Count, formatted `#,0`)
  4. `genre_analysis[avg_tmdb_rating]` (TMDB Rating, formatted `0.00`)
  5. `genre_analysis[total_revenue]` (Total Revenue, Currency `$#,0`, Auto Units: Billions)
  6. `genre_analysis[total_budget]` (Total Budget, Currency `$#,0`, Auto Units: Billions)
  7. `genre_analysis[total_profit]` (Net Profit, Currency `$#,0`, Auto Units: Billions)
  8. `genre_analysis[avg_profit]` (Avg Profit / Film, Currency `$#,0`, Auto Units: Millions)
  9. `genre_analysis[roi_percentage]` (Commercial ROI %, formatted `0.0%`)
- **Formatting:**
  - Style: None (Custom Dark)
  - Grid: Horizontal gridlines `#222938`
  - Column Headers: Background `#141824`, Text `#FFC857`, Font Segoe UI Bold 10 pt
  - Values: Text `#F8FAFC`, Alternate row background `#1A202C`
  - Conditional Formatting: Background color gradient on `roi_percentage` (Lowest: `#1E293B`, Highest: `#065F46`)
  - Title: `Comprehensive Genre Performance Benchmarking Matrix` (Bold, 12 pt, Color `#FFC857`)

---

## 5. PAGE 3: BOX OFFICE & PROFITABILITY

### Visual Placement & Layout Grid (1920 × 1080)

```
+-----------------------------------------------------------------------------------------------------------+
| Page Header Text Box: CINELYTICS | BOX OFFICE & PROFITABILITY INTELLIGENCE (X=30, Y=20, W=1860, H=60)     |
+-----------------------------------------------------------------------------------------------------------+
| [Commercial Releases] | [Total Revenue] | [Total Budget] | [Net Commercial Profit] | [Commercial ROI %]   |
| (W=350, H=75)         | (W=350, H=75)   | (W=350, H=75)  | (W=350, H=75)           | (W=380, H=75)        |
+-----------------------+-----------------+----------------+-------------------------+----------------------+
| Visual 1: Top 10 Movies by Profit                 | Visual 2: Profit & ROI Analysis                      |
| (Stacked Bar Chart: Budget vs Profit)             | (Line & Clustered Column Chart)                      |
| X=30, Y=180, W=910, H=410                         | X=960, Y=180, W=930, H=410                           |
+---------------------------------------------------+------------------------------------------------------+
| Visual 3: Budget vs. Revenue Scatter Plot         | Visual 4: Yearly Revenue & Profit Trends             |
| (Scatter Chart with Break-Even Reference Line)    | (Line & Clustered Column Chart)                      |
| X=30, Y=610, W=910, H=440                         | X=960, Y=610, W=930, H=440                           |
+-----------------------------------------------------------------------------------------------------------+
```

### Visual Specifications for Page 3

#### 1. Page Header (Text Box)
- **Position:** `X = 30, Y = 20, Width = 1860, Height = 60`
- **Text:**
  - Line 1: `CINELYTICS | BOX OFFICE & PROFITABILITY INTELLIGENCE` (Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Capital Return Dynamics, Break-Even Boundaries, and Profit Champions (N=3,229 Commercial Releases)` (Segoe UI, 10 pt, Color `#94A3B8`)

#### 2. Top Commercial KPI Cards (Row Y = 90, Height = 75)
1. **Commercial Releases (Card):**
   - `X = 30, Width = 350` -> `[Valid Commercial Movies Count]` (Display: `3,229 Verified`, Color `#F8FAFC`)
2. **Total Box Office Revenue (Card):**
   - `X = 400, Width = 350` -> `[Total Revenue]` (Display: `$395.10 Billion`, Color `#38BDF8`)
3. **Total Production Budget (Card):**
   - `X = 770, Width = 350` -> `[Total Budget]` (Display: `$139.50 Billion`, Color `#F43F5E`)
4. **Net Commercial Profit (Card):**
   - `X = 1140, Width = 350` -> `[Total Profit]` (Display: `$260.22 Billion`, Color `#10B981`)
5. **Commercial ROI & Top Champion (Card):**
   - `X = 1510, Width = 380` -> Text / Measure: `186.5% ROI (Avatar $2.55B)` (Color `#FFC857`)

#### 3. Visual 1: Top 10 Movies by Profit (Stacked Bar Chart)
- **Position:** `X = 30, Y = 180, Width = 910, Height = 410`
- **Visual Type:** Stacked Bar Chart (Horizontal)
- **Source:** `top_10_movies_by_profit` (or `cleaned_movies` filtered by `profit_rank <= 10`)
- **Y-Axis:** `title` (Sorted by `profit` descending)
- **X-Axis:**
  - `budget` (Production Budget, Color `#F43F5E` - Coral Red)
  - `profit` (Net Profit, Color `#10B981` - Emerald Green)
- **Data Labels:** On, Display units: Millions (`$0M`), Color `#FFFFFF`
- **Legend:** Top Left, Color `#CBD5E1`
- **Title:** `Top 10 Profit Champions: Production Budget vs. Net Commercial Profit` (Bold, 12 pt, Color `#FFC857`)

#### 4. Visual 2: Profit and ROI Analysis for Top Champions (Line & Clustered Column Chart)
- **Position:** `X = 960, Y = 180, Width = 930, Height = 410`
- **Visual Type:** Line and Clustered Column Chart
- **Source:** `top_10_movies_by_profit`
- **Shared X-Axis:** `title`
- **Column Values:** `profit` (Color `#10B981` - Emerald Green)
- **Line Values:** `roi_percentage` (Color `#FFC857` - Star Gold)
- **Secondary Y-Axis:** On (for ROI %, format `0%`, Range `0%` to `1,600%`)
- **Data Labels:** On for Line (`Minions 1,463.2%`, `Jurassic World 924.9%`)
- **Title:** `Net Commercial Profit ($) vs. Return on Investment (ROI %)` (Bold, 12 pt, Color `#FFC857`)

#### 5. Visual 3: Production Budget vs. Worldwide Revenue (Scatter Plot)
- **Position:** `X = 30, Y = 610, Width = 910, Height = 440`
- **Visual Type:** Scatter Chart
- **Source:** `cleaned_movies` (Filter: `is_profit_calculable = 1`)
- **Values (Details):** `cleaned_movies[title]`
- **X-Axis:** `cleaned_movies[budget]` (Production Budget USD)
- **Y-Axis:** `cleaned_movies[revenue]` (Worldwide Revenue USD)
- **Size:** `cleaned_movies[vote_count]` (Community Vote Density)
- **Color / Legend:** `cleaned_movies[is_profit_calculable]` or `cleaned_movies[original_language]`
- **Marker Formatting:** Color `#38BDF8`, 40% Transparency
- **Analytics Pane Feature:**
  - Add **Reference Line** (Ratio $X = Y$, Break-even line, Stroke: Dashed, Color `#F43F5E`, Label: `Break-Even Frontier (Rev = Budget)`)
- **Tooltips:** `title`, `release_year`, `genre_names`, `budget`, `revenue`, `profit`, `roi_percentage`
- **Title:** `Production Budget vs. Worldwide Revenue (Break-Even Frontier)` (Bold, 12 pt, Color `#FFC857`)

#### 6. Visual 4: Yearly Revenue and Profit Trends (Line & Clustered Column Chart)
- **Position:** `X = 960, Y = 610, Width = 930, Height = 440`
- **Visual Type:** Line and Clustered Column Chart
- **Source:** `yearly_analysis` (Filter: `release_year >= 1980`)
- **Shared X-Axis:** `yearly_analysis[release_year]` (Continuous or Categorical)
- **Column Values:**
  - `total_revenue` (Worldwide Revenue, Color `#38BDF8`)
  - `total_budget` (Production Budget, Color `#475569`)
- **Line Values:** `total_profit` (Net Profit, Color `#10B981`, Line Width: 3 pt)
- **Data Labels:** Off (to prevent clutter), Tooltip enabled
- **Title:** `Historical Box Office Revenue & Profit Trajectory (1980–2016)` (Bold, 12 pt, Color `#FFC857`)

---

## 6. PAGE 4: MOVIE EXPLORER & DATA QUALITY

### Visual Placement & Layout Grid (1920 × 1080)

```
+-----------------------------------------------------------------------------------------------------------+
| Page Header Text Box: CINELYTICS | MOVIE EXPLORER & DATA QUALITY AUDIT (X=30, Y=20, W=1860, H=60)        |
+-----------------------------------------------------------------------------------------------------------+
| [Total Catalog]       | [Missing Budget]    | [Zero Revenue]      | [Multi-Genre Overlap] | [Clean Sample] |
| (W=350, H=75)         | (W=350, H=75)       | (W=350, H=75)       | (W=350, H=75)         | (W=380, H=75)  |
+-----------------------+---------------------+---------------------+-----------------------+----------------+
| LEFT SLICERS PANEL    | Visual 2: Data Quality Analysis Breakdown | Visual 3: Data Quality Governance Summary|
| (W=320, H=870)        | (Donut Chart: Completeness Split)         | (Table Visual from Audit Report)       |
| - Year Slider         | X=370, Y=180, W=650, H=370                | X=1040, Y=180, W=850, H=370            |
| - Genre Dropdown      +-------------------------------------------+----------------------------------------+
| - TMDB Rating Slider  | Visual 4: Master Searchable Movie Explorer Table                                   |
| - Min Votes Slider    | (Table Visual with Visual Header Search Enabled)                                  |
| - Commercial Toggle   | X=370, Y=570, Width=1520, Height=480                                               |
+-----------------------+------------------------------------------------------------------------------------+
```

### Visual Specifications for Page 4

#### 1. Page Header (Text Box)
- **Position:** `X = 30, Y = 20, Width = 1860, Height = 60`
- **Text:**
  - Line 1: `CINELYTICS | MOVIE EXPLORER & DATA QUALITY GOVERNANCE` (Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Granular Title Search, Multi-Filter Slicing, and Catalog Audit Quarantine (4,803 Total Catalog Records)` (Segoe UI, 10 pt, Color `#94A3B8`)

#### 2. Top Governance KPI Cards (Row Y = 90, Height = 75)
1. **Total Catalog Records (Card):**
   - `X = 30, Width = 350` -> `[Total Movies]` (Display: `4,803 Records`, Label: `Status: 100% PRESERVED`, Color `#38BDF8`)
2. **Missing Budget Count (Card):**
   - `X = 400, Width = 350` -> `[Missing Budget Count]` (Display: `1,037 (21.6%)`, Label: `Budget = $0 FLAGGED`, Color `#F59E0B`)
3. **Zero Revenue Count (Card):**
   - `X = 770, Width = 350` -> `[Zero Revenue Count]` (Display: `1,427 (29.7%)`, Label: `Revenue = $0 FLAGGED`, Color `#F43F5E`)
4. **Multi-Genre Overlap (Card):**
   - `X = 1140, Width = 350` -> `[Multi-Genre Movie Count]` (Display: `3,875 (80.7%)`, Label: `Status: NORMALIZED`, Color `#A855F7`)
5. **Clean Commercial Sample (Card):**
   - `X = 1510, Width = 380` -> `[Valid Commercial Movies Count]` (Display: `3,229 (67.2%)`, Label: `Status: DUAL-VERIFIED`, Color `#10B981`)

#### 3. Left Interactive Slicers Panel (Container Box: X = 30, Y = 180, Width = 320, Height = 870)
Insert a Card/Rectangle container with background `#141824` and border `#222938`, then stack 5 slicers vertically:
1. **Release Year Slicer:**
   - Field: `cleaned_movies[release_year]` (Style: Between slider, Range: `1916` to `2017`, Color `#38BDF8`)
2. **Genre Slicer:**
   - Field: `genres[genre_name]` (Style: Dropdown, Search: On, Multi-select: On)
3. **TMDB Community Rating Slicer:**
   - Field: `cleaned_movies[vote_average]` (Style: Greater than or equal slider, Range: `0.0` to `10.0`, Color `#FFC857`)
4. **Minimum Community Votes Slicer:**
   - Field: `cleaned_movies[vote_count]` (Style: Greater than or equal slider, Range: `0` to `14,000`)
5. **Commercial Verification Toggle:**
   - Field: `cleaned_movies[is_profit_calculable]` (Style: Tile / List, Values: `1 (Commercial)`, `0 (Missing)`)

#### 4. Visual 2: Missing Budget & Revenue Analysis (Donut Chart)
- **Position:** `X = 370, Y = 180, Width = 650, Height = 370`
- **Visual Type:** Donut Chart
- **Source:** `cleaned_movies`
- **Legend:** Create calculated column `Data_Status` or use slices:
  - Clean Commercial (Budget > 0 & Revenue > 0): 3,229 titles (Color `#10B981`)
  - Missing Budget Only (Budget = 0 & Revenue > 0): 147 titles (Color `#F59E0B`)
  - Zero Revenue Only (Budget > 0 & Revenue = 0): 538 titles (Color `#F43F5E`)
  - Both Zero (Budget = 0 & Revenue = 0): 889 titles (Color `#475569`)
- **Values:** Count of `cleaned_movies[movie_id]`
- **Center Summary:** Total `4,803 Titles`
- **Title:** `Catalog Financial Data Completeness Breakdown` (Bold, 12 pt, Color `#FFC857`)

#### 5. Visual 3: Data Quality Governance Summary (Table Visual)
- **Position:** `X = 1040, Y = 180, Width = 850, Height = 370`
- **Visual Type:** Table
- **Source:** `data_quality_report`
- **Columns:**
  1. `Category` (Volume, Integrity, Outliers)
  2. `Metric` (Audit Rule Description)
  3. `Value` (Verified Count)
  4. `Status` (PASS / FLAGGED / NORMALIZED)
  5. `Notes` (Resolution Protocol)
- **Formatting:**
  - Style: None (Custom Dark)
  - Column Headers: Background `#141824`, Text `#FFC857`, Font Segoe UI Bold
  - Values: Text `#F8FAFC`, Alternate row background `#1A202C`
  - Conditional Formatting: Font / Background color on `Status` (`PASS` = `#10B981`, `FLAGGED` = `#F59E0B`, `NORMALIZED` = `#A855F7`)
  - Title: `Data Governance & Integrity Audit Findings` (Bold, 12 pt, Color `#FFC857`)

#### 6. Visual 4: Master Searchable Movie Explorer Table (Table Visual)
- **Position:** `X = 370, Y = 570, Width = 1520, Height = 480`
- **Visual Type:** Table
- **Source:** `cleaned_movies`
- **Columns (In exact display order):**
  1. `cleaned_movies[title]` (Movie Title)
  2. `cleaned_movies[release_year]` (Release Year)
  3. `cleaned_movies[genre_names]` (Genres)
  4. `cleaned_movies[vote_average]` (TMDB Rating, format `0.0`)
  5. `cleaned_movies[vote_count]` (Votes, format `#,0`)
  6. `cleaned_movies[budget]` (Budget, Currency `$#,0`)
  7. `cleaned_movies[revenue]` (Revenue, Currency `$#,0`)
  8. `cleaned_movies[profit]` (Profit, Currency `$#,0`)
  9. `cleaned_movies[roi_percentage]` (ROI %, format `0.0%`)
  10. `cleaned_movies[runtime]` (Runtime mins)
- **Visual Header Settings:**
  - **Search Icon:** On (allows instant search by film title e.g. "Avatar", "Inception", "The Dark Knight")
- **Formatting:**
  - Style: None (Custom Dark)
  - Grid: Horizontal gridlines `#222938`
  - Column Headers: Background `#141824`, Text `#38BDF8`, Font Segoe UI Bold
  - Values: Text `#F8FAFC`, Alternate row background `#1A202C`
  - Title: `Master Searchable Movie Explorer (Cross-Filtered by Slicers & Visuals)` (Bold, 12 pt, Color `#FFC857`)

---

## 7. Step-by-Step Implementation Workflow in Power BI Desktop

1. **Launch Power BI Desktop** and open your original file:
   `powerbi/Cinelytics.pbix`
2. **Confirm Page 1:** Verify that *Cinematic Overview* is present and unchanged.
3. **Add Page 2:** Click the **`+`** icon at the bottom of the window to create a new page tab. Rename it to `Genre Intelligence`. Apply page background `#0B0E14` (0% transparency). Build the visuals using Section 4 coordinates and field assignments.
4. **Add Page 3:** Click the **`+`** icon. Rename tab to `Box Office & Profitability`. Apply page background `#0B0E14`. Build visuals using Section 5 coordinates and field assignments.
5. **Add Page 4:** Click the **`+`** icon. Rename tab to `Movie Explorer & Data Quality`. Apply page background `#0B0E14`. Build visuals using Section 6 coordinates and field assignments.
6. **Save Completed Project:**
   - Click **File > Save As**.
   - Save the file as: `powerbi/Cinelytics_Final.pbix`.
   - Your original `powerbi/Cinelytics.pbix` remains completely safe, unaltered, and preserved.
