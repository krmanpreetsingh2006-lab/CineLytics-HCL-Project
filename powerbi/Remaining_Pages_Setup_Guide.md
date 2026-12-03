# CINELYTICS — Power BI Remaining Pages Construction Guide
**Target File:** `powerbi/Cinelytics.pbix`  
**Current State:** Page 1 (*Cinematic Overview*) is **ALREADY CREATED & PRESERVED**.  
**Task:** Add the 3 remaining dashboard pages to complete the 4-page academic submission:
- **Page 2: Genre Intelligence**
- **Page 3: Box Office & Profitability**
- **Page 4: Movie Explorer & Data Quality**

---

## Important Safety Note for Your PBIX
> [!IMPORTANT]
> **DO NOT modify, rename, or delete the existing "Cinematic Overview" page.**  
> Simply click the **"+" (New Page)** button at the bottom navigation bar of Power BI Desktop to create each of the 3 remaining pages.

---

## Global Page Settings (Apply to All 3 Pages)
- **Canvas Size:** `16:9` (1920 x 1080 px)  
  *Format Pane > Canvas settings > Type: 16:9*
- **Canvas Background:** Color: `#0D0F12` (Transparency: 0%)  
  *Format Pane > Canvas background > Color: #0D0F12, Transparency: 0%*
- **Visual Container Styling (Theme Default):**
  - Background: `#1A1D24` (0% transparency)
  - Visual Border: On, Color `#2E3440`, Rounded corners `8 px`
  - Shadow: On, Bottom-Right, Color `#000000`, Transparency `60%`, Blur `8 px`
  - Title: Font `Segoe UI Semibold`, Size `11 pt`, Color `#FFC857` (Gold)

---

## PAGE 2: GENRE INTELLIGENCE

### 1. Page Header (Text Box)
- **Position:** `X = 40, Y = 20, Width = 1840, Height = 60`
- **Text:** 
  - Line 1: `CINELYTICS | GENRE INTELLIGENCE & PERFORMANCE BENCHMARKING` (Font: Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Multi-Genre Attribution across 21 Distinct Genres. Genre totals are non-additive across genres.` (Font: Segoe UI, 10 pt, Color `#94A3B8`)

### 2. Top KPI Multi-Row Cards / Individual Cards (Y = 90, Height = 85)
Create 5 Cards side by side across the top:
1. **Total Genres:** Measure `[Total Genres]` (Display: `21 Classified`, Color `#FFFFFF`) — `X = 40, Width = 350`
2. **Top Revenue Genre:** Card with text `Adventure ($164.8B)` (Color `#38BDF8`) — `X = 410, Width = 350`
3. **Top Volume Genre:** Card with text `Drama (2,297 Titles)` (Color `#A855F7`) — `X = 780, Width = 350`
4. **Top Rated Major Genre:** Card with text `Drama (6.39 / 10)` (Color `#FFC857`) — `X = 1150, Width = 350`
5. **Top Commercial ROI:** Card with text `Animation (239.6%)` (Color `#10B981`) — `X = 1520, Width = 360`

### 3. Visual 1: Film Catalog Volume by Genre (Clustered Bar Chart)
- **Position:** `X = 40, Y = 190, Width = 890, Height = 410`
- **Title:** `Film Catalog Volume by Genre (Top 10)`
- **Y-Axis:** `Genres[genre_name]` (Top 10 filter by `[Genre Movie Count]`)
- **X-Axis:** `[Genre Movie Count]` (Measure)
- **Bar Color:** `#38BDF8` (Electric Blue)
- **Data Labels:** On, Position: Outside End, Color `#F8FAFC`

### 4. Visual 2: Worldwide Revenue vs. Budget Outlay by Genre (Clustered Bar Chart)
- **Position:** `X = 990, Y = 190, Width = 890, Height = 410`
- **Title:** `Worldwide Revenue vs. Budget Outlay (Top 10 Genres in $ Billions)`
- **Y-Axis:** `Genres[genre_name]` (Top 10 filter by `[Genre Total Revenue]`)
- **X-Axis:** 
  - Bar 1: `[Genre Total Revenue]` (Color `#E5A93C` - Gold)
  - Bar 2: `[Genre Total Budget]` (Color `#EF4444` - Crimson)
- **Data Labels:** On, Display units: Billions (`$0.0B`)

### 5. Visual 3: Average TMDB Rating by Genre (Clustered Bar Chart)
- **Position:** `X = 40, Y = 620, Width = 890, Height = 420`
- **Title:** `Average TMDB Rating by Genre (Min 20 Films, 0-10 Scale)`
- **Y-Axis:** `Genres[genre_name]` (Filter: `[Genre Movie Count] >= 20`)
- **X-Axis:** `[Genre Average Rating]` (X-Axis min: `5.0`, max: `7.2`)
- **Bar Color:** `#8B5CF6` (Royal Purple)
- **Data Labels:** On, Decimals: `2`, Color `#FFFFFF`

### 6. Visual 4: Strategic Genre Landscape (Scatter / Bubble Chart)
- **Position:** `X = 990, Y = 620, Width = 890, Height = 420`
- **Title:** `Strategic Genre Landscape: Capital Outlay vs. Box-Office Gross`
- **Values:** `Genres[genre_name]`
- **X-Axis:** `[Genre Total Budget]` (Billions USD)
- **Y-Axis:** `[Genre Total Revenue]` (Billions USD)
- **Size:** `[Genre Movie Count]`
- **Color Saturation / Legend:** `[Genre Average Rating]` (Gradient: Charcoal to Gold)

### 7. Drill-Through Configuration
- In the Format pane under **Page information** > **Page type**, select **Drill-through**.
- Drag `Genres[genre_name]` into the Drill-through fields well.
- This allows right-clicking any genre on this page and drilling into **Page 4 (Movie Explorer)** to inspect every movie belonging to that genre!

---

## PAGE 3: BOX OFFICE & PROFITABILITY

### 1. Page Header (Text Box)
- **Position:** `X = 40, Y = 20, Width = 1840, Height = 60`
- **Text:** 
  - Line 1: `CINELYTICS | BOX OFFICE & PROFITABILITY INTELLIGENCE` (Font: Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Capital Return Dynamics, Break-Even Boundaries, and Profit Champions (N=3,229 Commercial Releases)` (Font: Segoe UI, 10 pt, Color `#94A3B8`)

### 2. Top KPI Cards (Y = 90, Height = 85)
1. **Commercial Releases:** `[Valid Commercial Movies Count]` (Display: `3,229 Verified`, Color `#FFFFFF`) — `X = 40, Width = 350`
2. **Total Net Profit:** `[Total Profit]` (Display: `$260.22 Billion`, Color `#10B981`) — `X = 410, Width = 350`
3. **Average Profit / Film:** `[Average Profit]` (Display: `$80.59 Million`, Color `#FFC857`) — `X = 780, Width = 350`
4. **Top Movie Profit:** Text `Avatar ($2.55B)` (Color `#38BDF8`) — `X = 1150, Width = 350`
5. **Peak Blockbuster ROI:** Text `Minions (1,463%)` (Color `#F59E0B`) — `X = 1520, Width = 360`

### 3. Visual 1: Top 10 Profit Champions: Budget vs. Net Profit (Stacked Bar Chart)
- **Position:** `X = 40, Y = 190, Width = 890, Height = 410`
- **Title:** `Top 10 Profit Champions: Production Budget vs. Net Commercial Profit`
- **Y-Axis:** `Cleaned_Movies[title]` (Filtered by `[Top 10 Profit Rank] <= 10`)
- **X-Axis:**
  - `Cleaned_Movies[budget]` (Color `#EF4444` - Budget)
  - `Cleaned_Movies[profit]` (Color `#10B981` - Net Profit)
- **Legend:** Top Left, Color `#CBD5E1`
- **Data Labels:** On, Display units: Millions (`$0M`)

### 4. Visual 2: Return on Investment (ROI %) of Top 10 Profit Champions (Clustered Bar Chart)
- **Position:** `X = 990, Y = 190, Width = 890, Height = 410`
- **Title:** `Return on Investment (ROI %) of Top 10 Profit Champions`
- **Y-Axis:** `Cleaned_Movies[title]` (Filtered by `[Top 10 Profit Rank] <= 10`)
- **X-Axis:** `Cleaned_Movies[roi_percentage]`
- **Bar Color:** `#E5A93C` (Gold)
- **Data Labels:** On, Format: `#,0.0%`, Color `#FFFFFF`

### 5. Visual 3: Production Budget vs. Worldwide Revenue (Scatter Plot)
- **Position:** `X = 40, Y = 620, Width = 890, Height = 420`
- **Title:** `Production Budget vs. Worldwide Revenue (Break-Even Frontier)`
- **Values:** `Cleaned_Movies[title]`
- **X-Axis:** `Cleaned_Movies[budget]`
- **Y-Axis:** `Cleaned_Movies[revenue]`
- **Size:** `Cleaned_Movies[vote_count]`
- **Color:** `#8B5CF6` (Royal Purple, 40% transparency)
- **Analytics Pane:** Add **Reference Line** ($X = Y$, Break-even line, Color `#EF4444`, Dashed)

### 6. Visual 4: Cumulative Net Profit by Release Decade (Clustered Column Chart)
- **Position:** `X = 990, Y = 620, Width = 890, Height = 420`
- **Title:** `Cumulative Theatrical Net Profit by Release Decade ($ Billions)`
- **X-Axis:** Calculated column `Decade` (e.g. `1970s`, `1980s`, `1990s`, `2000s`, `2010s`)
- **Y-Axis:** `[Total Profit]`
- **Column Color:** `#38BDF8` (Electric Blue)
- **Data Labels:** On, Display units: Billions (`$0.0B`), Color `#FFFFFF`

---

## PAGE 4: MOVIE EXPLORER & DATA QUALITY

### 1. Page Header (Text Box)
- **Position:** `X = 40, Y = 20, Width = 1840, Height = 60`
- **Text:** 
  - Line 1: `CINELYTICS | MOVIE EXPLORER & DATA QUALITY GOVERNANCE` (Font: Segoe UI Bold, 16 pt, Color `#FFC857`)
  - Line 2: `Granular Title Search, Multi-Filter Slicing, and Catalog Audit Quarantine` (Font: Segoe UI, 10 pt, Color `#94A3B8`)

### 2. Top Governance KPI Cards (Y = 90, Height = 85)
1. **Total Catalog Records:** `[Total Movies]` (Display: `4,803 Records`, Subtitle: `Status: PASS`, Color `#38BDF8`) — `X = 40, Width = 350`
2. **Missing Budget Count:** `[Missing Budget Count]` (Display: `1,037 (21.6%)`, Subtitle: `Status: FLAGGED`, Color `#F59E0B`) — `X = 410, Width = 350`
3. **Zero Revenue Count:** `[Zero Revenue Count]` (Display: `1,427 (29.7%)`, Subtitle: `Status: FLAGGED`, Color `#EF4444`) — `X = 780, Width = 350`
4. **Multi-Genre Overlap:** `[Multi-Genre Movie Count]` (Display: `3,875 (80.7%)`, Subtitle: `Status: NORMALIZED`, Color `#8B5CF6`) — `X = 1150, Width = 350`
5. **Clean Commercial Sample:** `[Valid Commercial Movies Count]` (Display: `3,229 (67.2%)`, Subtitle: `Status: VERIFIED`, Color `#10B981`) — `X = 1520, Width = 360`

### 3. Left Interactive Slicers Panel (Container Box: X = 40, Y = 190, Width = 400, Height = 850)
Place 4 Slicers stacked vertically inside a charcoal panel:
1. **Release Year Slicer (Between Slider):**
   - Field: `Cleaned_Movies[release_year]` (Slider mode, Range: `1916` to `2017`)
2. **Genre Slicer (Dropdown / Hierarchy):**
   - Field: `Genres[genre_name]` (Dropdown with search enabled, Multi-select with Ctrl)
3. **TMDB Community Rating Slicer (Between Slider):**
   - Field: `Cleaned_Movies[vote_average]` (Slider mode, Range: `0.0` to `10.0`)
4. **Minimum Community Vote Count Slicer:**
   - Field: `Cleaned_Movies[vote_count]` (Greater than or equal slider)

### 4. Center-Top Visual: Catalog Financial Integrity Breakdown (Donut Chart)
- **Position:** `X = 460, Y = 190, Width = 660, Height = 410`
- **Title:** `Catalog Financial Data Quality Breakdown`
- **Legend:** Category (Clean Commercial, Missing Budget Only, Zero Revenue Only, Both Zero)
- **Values:** Count of Movies
- **Colors:** Clean Commercial `#10B981`, Missing Budget `#F59E0B`, Zero Revenue `#EF4444`, Both Zero `#475569`
- **Center Label:** Total `4,803`

### 5. Right-Top Visual: Unreported Records by Decade (Clustered Column Chart)
- **Position:** `X = 1140, Y = 190, Width = 740, Height = 410`
- **Title:** `Missing Budget & Zero Revenue Trends by Decade`
- **X-Axis:** `Cleaned_Movies[Decade]`
- **Y-Axis:**
  - Bar 1: `[Missing Budget Count]` (Color `#F59E0B`)
  - Bar 2: `[Zero Revenue Count]` (Color `#EF4444`)
- **Data Labels:** On, Color `#CBD5E1`

### 6. Bottom Master Movie Table (Table / Matrix Visual)
- **Position:** `X = 460, Y = 620, Width = 1420, Height = 420`
- **Title:** `Master Searchable Movie Table (Cross-Filtered by Slicers)`
- **Columns (In exact order):**
  1. `Cleaned_Movies[title]` (Title)
  2. `Cleaned_Movies[release_year]` (Year)
  3. `Cleaned_Movies[genre_names]` (Genres)
  4. `Cleaned_Movies[vote_average]` (TMDB Rating, 1 decimal place)
  5. `Cleaned_Movies[vote_count]` (Votes, formatted with thousands comma)
  6. `Cleaned_Movies[budget]` (Budget, Currency `$#,0`)
  7. `Cleaned_Movies[revenue]` (Revenue, Currency `$#,0`)
  8. `Cleaned_Movies[profit]` (Profit, Currency `$#,0`)
  9. `Cleaned_Movies[runtime]` (Runtime in mins)
- **Table Formatting:**
  - Style: None (Custom dark)
  - Grid: Horizontal gridlines `#2E3440`
  - Column Headers: Background `#14171F`, Text `#38BDF8`, Font Segoe UI Bold
  - Values: Text `#F8FAFC`, Alternate row background `#1E232E`
  - Search box: On (in visual header)

---

## Verification Checklist After Adding Remaining Pages

- [ ] Page 1 (*Cinematic Overview*) remains untouched and intact.
- [ ] Page 2 (*Genre Intelligence*) displays all 21 genres with Adventure at \$164.8B and Action at \$163.0B.
- [ ] Page 3 (*Box Office & Profitability*) ranks Avatar at #1 (\$2.55B profit) and Minions with 1,463.2% ROI.
- [ ] Page 4 (*Movie Explorer & Data Quality*) slicers filter the master table dynamically.
- [ ] Save the updated file as `powerbi/Cinelytics.pbix`.
