# CINELYTICS — Fast-Track Power BI Completion Guide (3–5 Minutes)
**Target File:** `powerbi/Cinelytics_Final.pbix` (or `powerbi/Cinelytics.pbix`)  
**Status of Page 1 (Cinematic Overview):** **ALREADY COMPLETE & PRESERVED.**  
**Goal:** Add the 3 remaining dashboard pages in under 5 minutes without touching Page 1.

---

## Pre-Check: Your Data Model & Measures Already Present
In your file, you already have:
- Tables: `cleaned_movies`, `genres`, and `movie_genres`
- Existing Measures: `Total Movies`, `Total Revenue`, `Total Profit`, `Average TMDB Rating`, `Genre Revenue`, `Genre Average Rating`

Below are the few additional quick measures needed, harmonized to your exact table names:

```dax
// In Table 'cleaned_movies', click "New Measure":

Genre Movie Count = 
DISTINCTCOUNT(cleaned_movies[movie_id])

Genre Total Budget = 
SUM(cleaned_movies[budget])

Genre Total Profit = 
CALCULATE(SUM(cleaned_movies[profit]), cleaned_movies[is_profit_calculable] = 1)

Genre ROI % = 
VAR Rev = [Genre Revenue]
VAR Bud = [Genre Total Budget]
RETURN IF(Bud > 0, DIVIDE(Rev - Bud, Bud) * 100, BLANK())

Valid Commercial Movies Count = 
CALCULATE(COUNTROWS(cleaned_movies), cleaned_movies[is_profit_calculable] = 1)

Average Profit = 
CALCULATE(AVERAGE(cleaned_movies[profit]), cleaned_movies[is_profit_calculable] = 1)

Missing Budget Count = 
CALCULATE(COUNTROWS(cleaned_movies), cleaned_movies[is_budget_missing] = 1)

Zero Revenue Count = 
CALCULATE(COUNTROWS(cleaned_movies), cleaned_movies[is_revenue_zero] = 1)

Multi-Genre Movie Count = 
CALCULATE(COUNTROWS(cleaned_movies), cleaned_movies[genre_count] > 1)
```

---

## Step 1: Add Page 2 — "Genre Intelligence" (90 Seconds)

1. At the bottom of Power BI Desktop, click the **`+`** button next to *Cinematic Overview*.
2. Right-click the new tab > **Rename** > `Genre Intelligence`.
3. In **Format Pane** > **Canvas background**:
   - Color: `#0D0F12` (or black), Transparency: `0%`
4. **Add 4 Quick Cards across the top:**
   - Card 1: Fields > `Genre Movie Count` (Title: Total Titles)
   - Card 2: Fields > `Genre Revenue` (Title: Total Revenue)
   - Card 3: Fields > `Genre Total Profit` (Title: Total Profit)
   - Card 4: Fields > `Genre Average Rating` (Title: Avg Rating)
5. **Add Visual 1: Film Volume by Genre (Clustered Bar Chart)**
   - Click **Clustered Bar Chart** icon.
   - **Y-Axis:** Drag `genres[genre_name]`
   - **X-Axis:** Drag `[Genre Movie Count]`
   - In Filters pane > `genre_name` > Filter type: **Top N** > Show top **10** by `[Genre Movie Count]` > Click **Apply filter**.
6. **Add Visual 2: Revenue vs. Budget by Genre (Clustered Bar Chart)**
   - Click **Clustered Bar Chart** icon.
   - **Y-Axis:** Drag `genres[genre_name]`
   - **X-Axis:** Drag `[Genre Revenue]` and `[Genre Total Budget]`
   - In Filters pane > Filter type: **Top N** > Show top **10** by `[Genre Revenue]` > Click **Apply filter**.
7. **Add Visual 3: Average TMDB Rating by Genre (Clustered Bar Chart)**
   - Click **Clustered Bar Chart** icon.
   - **Y-Axis:** Drag `genres[genre_name]`
   - **X-Axis:** Drag `[Genre Average Rating]`
   - In Format pane > X-Axis > Min: `5.0`, Max: `7.2`
8. **Add Visual 4: Strategic Landscape (Scatter Chart)**
   - Click **Scatter Chart** icon.
   - **Values:** `genres[genre_name]`
   - **X-Axis:** `[Genre Total Budget]`
   - **Y-Axis:** `[Genre Revenue]`
   - **Size:** `[Genre Movie Count]`

---

## Step 2: Add Page 3 — "Box Office & Profitability" (90 Seconds)

1. Click **`+`** at the bottom > Rename tab > `Box Office & Profitability`.
2. Format Pane > Canvas background > Color: `#0D0F12`, Transparency: `0%`.
3. **Add 3 Quick Cards across top:**
   - Card 1: `[Valid Commercial Movies Count]` (Title: Commercial Releases)
   - Card 2: `[Total Profit]` (Title: Total Commercial Profit)
   - Card 3: `[Average Profit]` (Title: Avg Profit / Film)
4. **Add Visual 1: Top 10 Profit Champions (Stacked Bar Chart)**
   - Click **Stacked Bar Chart** icon.
   - **Y-Axis:** Drag `cleaned_movies[title]`
   - **X-Axis:** Drag `cleaned_movies[budget]` and `cleaned_movies[profit]`
   - In Filters pane > `title` > Filter type: **Top N** > Show top **10** by `cleaned_movies[profit]` > Click **Apply filter**.
5. **Add Visual 2: ROI % of Top 10 Profit Champions (Clustered Bar Chart)**
   - Click **Clustered Bar Chart** icon.
   - **Y-Axis:** Drag `cleaned_movies[title]`
   - **X-Axis:** Drag `cleaned_movies[roi_percentage]`
   - Filters pane > `title` > Filter type: **Top N** > Show top **10** by `cleaned_movies[profit]` > Click **Apply filter**.
6. **Add Visual 3: Production Budget vs. Worldwide Revenue (Scatter Plot)**
   - Click **Scatter Chart** icon.
   - **Values:** `cleaned_movies[title]`
   - **X-Axis:** `cleaned_movies[budget]`
   - **Y-Axis:** `cleaned_movies[revenue]`
   - **Size:** `cleaned_movies[vote_count]`
   - In Analytics Pane (magnifying glass) > **Add Reference Line** > X=Y (Break-even line), Color `#EF4444`.
7. **Add Visual 4: Net Profit by Release Year (Line or Column Chart)**
   - Click **Clustered Column Chart** icon.
   - **X-Axis:** `cleaned_movies[release_year]` (Filter: 1980 to 2016)
   - **Y-Axis:** `[Total Profit]`

---

## Step 3: Add Page 4 — "Movie Explorer & Data Quality" (90 Seconds)

1. Click **`+`** at the bottom > Rename tab > `Movie Explorer & Data Quality`.
2. Format Pane > Canvas background > Color: `#0D0F12`, Transparency: `0%`.
3. **Add Top Governance Cards:**
   - Card 1: `[Total Movies]` (Title: Total Catalog)
   - Card 2: `[Missing Budget Count]` (Title: Missing Budget - FLAGGED)
   - Card 3: `[Zero Revenue Count]` (Title: Zero Revenue - FLAGGED)
   - Card 4: `[Multi-Genre Movie Count]` (Title: Multi-Genre Overlap)
4. **Add Slicers (Left Side):**
   - Slicer 1: Drag `cleaned_movies[release_year]` (Slider)
   - Slicer 2: Drag `genres[genre_name]` (Dropdown)
   - Slicer 3: Drag `cleaned_movies[vote_average]` (Slider)
5. **Add Master Searchable Movie Table:**
   - Click **Table** visual icon.
   - Drag into Columns:
     1. `cleaned_movies[title]`
     2. `cleaned_movies[release_year]`
     3. `cleaned_movies[genre_names]`
     4. `cleaned_movies[vote_average]`
     5. `cleaned_movies[vote_count]`
     6. `cleaned_movies[budget]`
     7. `cleaned_movies[revenue]`
     8. `cleaned_movies[profit]`
     9. `cleaned_movies[runtime]`
   - Stretch the table across the bottom half of the canvas.

---

## Step 4: Save & Submit!
- Press **`Ctrl + S`** to save your updated `powerbi/Cinelytics_Final.pbix`.
- You now have a complete, professional, 4-page dashboard ready for academic submission!
