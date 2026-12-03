# CINELYTICS — Movie Ratings & Box-Office Analysis

![Cinelytics Banner](Cinelytics_AI_Working/Dashboard_Screenshots/01_Cinematic_Overview.png.png)

> **HCL Tech Project Submission:** Project No. 22 — *Movie Ratings & Box-Office Analysis*  
> **Domain:** Sports & Entertainment Analytics  
> **Dataset:** TMDB 5,000 Movies Catalog (`data/raw/tmdb_5000_movies.csv`)  
> **GitHub Repository:** [https://github.com/krmanpreetsingh2006-lab/CineLytics-HCL-Project.git](https://github.com/krmanpreetsingh2006-lab/CineLytics-HCL-Project.git)

---

## 1. Project Overview & Objectives

**CINELYTICS** is an end-to-end business intelligence and exploratory data analytics solution evaluating film profitability, return on investment (ROI), genre dynamics, and audience reception across **4,803 theatrical releases** (1916–2017).

### Core Objectives
1. **Data Hygiene & Commercial Eligibility:** Preserve all 4,803 records while transparently flagging **1,037 missing/zero budgets** (`21.59%`) and **1,427 zero-revenue entries** (`29.71%`), isolating **3,229 profit-calculable commercial films** (`67.23%`) without synthetic overwriting.
2. **Multi-Genre Relational Normalization:** Parse serialized JSON genre arrays for **3,875 multi-genre films** (`80.7%`) into a normalized bridge table (`12,188` links across `21` genre categories) so portfolio totals stay deduplicated at **\$395.10B** (`$395,097,847,444.00`).
3. **Cross-Engine Parity (Python, SQL, Power BI):** Enforce exact `0.00%` numerical consistency across Python Pandas pipelines, SQL queries, and Power BI DAX measures, manually verified across three genres (**Action**, **Drama**, **Animation**).
4. **Executive BI Visualization:** Pair the user-created **Page 1 (`Cinematic Overview`)** in `powerbi/Cinelytics.pbix` with a four-page native PBIP/PBIR dashboard suite in `Cinelytics_AI_Working/`.

---

## 2. Repository Structure

```text
CineLytics/
├── data/
│   ├── raw/
│   │   └── tmdb_5000_movies.csv                  # Original TMDB catalog (4,803 rows x 20 cols)
│   └── processed/
│       ├── cleaned_movies.csv                    # Cleaned movie fact table with audit flags (4,803 rows)
│       ├── genres.csv                            # Genre lookup dimension (21 rows: 20 TMDB + Uncategorized)
│       ├── movie_genres.csv                      # Normalized bridge table (12,188 links)
│       ├── genre_analysis.csv                    # Aggregated genre performance & ROI metrics
│       ├── yearly_analysis.csv                   # Longitudinal trends (90 distinct release years)
│       ├── top_10_movies_by_profit.csv           # Top 10 net profit champions
│       └── data_quality_report.csv               # Formal 12-metric catalog audit summary
├── notebooks/
│   └── Cinelytics_Analysis.ipynb                 # Executed Python EDA & validation notebook
├── sql/
│   ├── 01_create_tables.sql                      # Oracle 19c/21c/23c DDL (MOVIES, GENRES, MOVIE_GENRES)
│   ├── 02_load_data.sql                          # Oracle External Tables & SQL*Loader specs
│   ├── 03_analysis_queries.sql                   # Oracle analytical queries (CTEs, DENSE_RANK, LAG, MEDIAN)
│   ├── 04_create_views.sql                       # 5 Oracle reporting views for BI layer
│   └── 05_validation_queries.sql                 # Oracle 3-genre & test-case validation SQL
├── python/
│   ├── clean_data.py                             # Automated cleaning & JSON normalization pipeline
│   ├── analysis.py                               # Portfolio, genre, yearly & Top 10 aggregations
│   ├── validate_data.py                          # Python validation & acceptance test suite
│   ├── verify_sql.py                             # Local SQLite 3 verification runner (separate from Oracle SQL)
│   ├── generate_notebook.py                      # Programmatic notebook builder & nbclient runner
│   ├── build_srs_pdf.py                          # SRS PDF generator
│   └── build_presentation.py                     # HCL Tech PowerPoint generator
├── powerbi/
│   ├── Cinelytics.pbix                           # Original preserved Power BI Desktop binary (Page 1)
│   ├── Cinelytics_Theme.json                     # Custom cinematic dark theme JSON
│   ├── DAX_Measures.dax                          # Reference DAX measures collection
│   ├── model_schema.json                         # Semantic schema specification
│   └── ...                                       # Power BI setup guides & specifications
├── Cinelytics_AI_Working/
│   ├── Cinelytics_AI_Working.pbip                # 4-page Power BI PBIP project descriptor
│   ├── Cinelytics_AI_Working.Report/             # PBIR v1.1.0 report pages (4 pages, 47 visuals)
│   ├── Cinelytics_AI_Working.SemanticModel/      # TMDL semantic model (6 tables, 23 DAX measures)
│   ├── Dashboard_Screenshots/                    # Actual Power BI Desktop captures (Pages 1–4)
│   └── CINELYTICS_Project_Report.pdf             # Academic project summary PDF
├── documentation/
│   └── CineLytics_SRS.pdf                        # Formal Software Requirements Specification (SRS)
├── presentation/
│   └── CineLytics_Presentation.pptx              # 17-slide HCL Tech evaluation presentation
├── reports/
│   ├── ER_Diagram.png                            # Star/Bridge relational schema diagram
│   ├── Problem_Statement_and_KPIs.md             # Problem statement & KPI definitions
│   ├── Data_Quality_Report.md                    # Data quality audit & challenge solutions
│   ├── Insights_Summary.md                       # Reconciled theatrical insights summary
│   └── Validation_Report.md                      # Python / SQL / DAX verification report
├── screenshots/                                  # Supplemental matplotlib dark-theme mockups
├── requirements.txt                              # Python dependencies
├── .gitignore                                    # Git exclusion rules
└── README.md                                     # Project documentation
```

---

## 3. Verified Results & Multi-Engine Parity

| Metric / Verification Benchmark | Python Result | SQLite SQL Result | Power BI Semantic Model |
| :--- | :---: | :---: | :---: |
| **Total Catalog Movies** | `4,803` | `4,803` | `4,803` |
| **Average TMDB Rating** (`vote_average`) | `6.0922` (`6.09`) | `6.0922` (`6.09`) | `6.09` |
| **Total Worldwide Revenue** | `$395,097,847,444` | `$395,097,847,444` | `$395.10B` |
| **Total Production Budget** | `$139,503,326,521` | `$139,503,326,521` | `$139.50B` |
| **Commercial Net Profit** ($N=3,229$) | `$260,220,306,821` | `$260,220,306,821` | `$260.22B` |
| **Commercial Portfolio ROI** | `198.23%` | `198.23%` | `198.2%` |
| **Action Genre** ($N=1,154$) | `5.9895` (`5.99`) \| `$162.96B` | `5.9895` \| `$162,959,914,515` | `5.99` \| `$162.96B` |
| **Drama Genre** ($N=2,297$) | `6.3886` (`6.39`) \| `$119.71B` | `6.3886` \| `$119,710,983,984` | `6.39` \| `$119.71B` |
| **Animation Genre** ($N=234$) | `6.3415` (`6.34`) \| `$52.81B` | `6.3415` \| `$52,812,167,865` | `6.34` \| `$52.81B` |
| **Top 10 Profit Sum** (*Avatar* #1: `$2.55B`) | `$13,548,017,993` (`$13.55B`) | `$13,548,017,993` (`$13.55B`) | Top 10 Ranked |

> **SQL Execution Distinction:** Scripts in `sql/01`–`05` are production **Oracle Database (19c/21c/23c)** DDL/SQL scripts. Local executable SQL verification is performed separately against an in-memory **SQLite 3** database via `python/verify_sql.py` using the cleaned CSV exports.
> **Ratings Nomenclature:** All ratings represent **TMDB Community Ratings** (`vote_average` on a `0.0–10.0` scale) and are never labeled as IMDb scores.

---

## 4. Power BI Dashboard Showcase

1. **Page 1 — Cinematic Overview** *(Preserved Original User Dashboard — 12 Visuals)*  
   ![Page 1](Cinelytics_AI_Working/Dashboard_Screenshots/01_Cinematic_Overview.png.png)
2. **Page 2 — Genre Intelligence** *(10 Visuals across 21 Genre Categories)*  
   ![Page 2](Cinelytics_AI_Working/Dashboard_Screenshots/02_Genre_Intelligence.png.png)
3. **Page 3 — Box Office & Profitability** *(11 Visuals covering Top 10 Profit, ROI & Yearly Trends)*  
   ![Page 3](Cinelytics_AI_Working/Dashboard_Screenshots/03_Box_Office_Profitability.png.png)
4. **Page 4 — Movie Explorer & Data Quality** *(14 Visuals with 5 Slicers, Quality Donut & Audit Table)*  
   ![Page 4](Cinelytics_AI_Working/Dashboard_Screenshots/04_Movie_Explorer_Data_Quality.png.png)

---

## 5. Execution Instructions

### 1. Environment Setup
```bash
pip install -r requirements.txt
```

### 2. Run Data Cleaning, Aggregations & Validation Suites
```bash
# Clean raw TMDB CSV and export normalized tables
python python/clean_data.py

# Generate genre, yearly, and Top 10 analytical summaries
python python/analysis.py

# Run Python validation assertions (3 genres, financial flags, Top 10 math)
python python/validate_data.py

# Run local SQLite SQL parity verification against cleaned CSVs
python python/verify_sql.py
```

### 3. Open Executed Jupyter Notebook
```bash
jupyter notebook notebooks/Cinelytics_Analysis.ipynb
```

### 4. Open Power BI Dashboards
- **Original Page 1 Binary:** Open `powerbi/Cinelytics.pbix` in Microsoft Power BI Desktop.
- **Complete 4-Page Project:** Open `Cinelytics_AI_Working/Cinelytics_AI_Working.pbip` in Microsoft Power BI Desktop *(note: `Genre ROI` and `Commercial ROI` TMDL measures were corrected to decimal ratios for `0.0%` formatting; reopen/refresh in Desktop to view updated `214.6%` / `198.2%` percentages)*.
