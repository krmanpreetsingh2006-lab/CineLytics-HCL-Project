# CINELYTICS: Data Quality & Catalog Audit Report
**Dataset:** TMDB 5000 Movies (`data/raw/tmdb_5000_movies.csv`)  
**Processing Engine:** Python 3 (Pandas/NumPy Pipeline)  
**Output Files:** `data/processed/cleaned_movies.csv`, `data/processed/movie_genres.csv`, `data/processed/data_quality_report.csv`  

---

## 1. Catalog Quality Summary & Audit Metrics

The initial ingestion of `data/raw/tmdb_5000_movies.csv` yielded 4,803 rows and 20 columns. An exhaustive audit protocol was executed to test for primary key integrity, missing values, string anomalies, financial zeros, and multi-genre cardinality.

| Audit Dimension | Metric Description | Value | Population Pct | Audit Status | Resolution & Handling Protocol |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Catalog Volume** | Total Records Ingested | 4,803 | 100.0% | **PASS** | Complete catalog preserved; zero record loss. |
| **Primary Keys** | Duplicate Movie IDs | 0 | 0.0% | **PASS** | `id` is 100% unique across all rows. |
| **Entity Names** | Duplicate Movie Titles | 3 | 0.06% | **PASS** | Identified remakes (*The Host*, *Out of the Blue*, *Batman*); unique IDs preserved. |
| **Production Budgets** | Missing / Zero Budgets | 1,037 | 21.6% | **FLAGGED** | Preserved; flagged with `is_budget_missing = 1`. Never replaced with zero or mean. |
| **Box Office Revenue** | Zero / Unreported Revenue | 1,427 | 29.7% | **FLAGGED** | Preserved; flagged with `is_revenue_zero = 1`. Never replaced with zero or mean. |
| **Financial Overlap** | Both Budget & Revenue Zero | 890 | 18.5% | **FLAGGED** | Preserved; excluded from ROI/profit analysis cohorts. |
| **Commercial Sample** | Valid Budget & Revenue (> 0) | 3,229 | 67.2% | **VERIFIED** | Formed the clean population for profit and ROI calculations. |
| **Multi-Genre Tags** | Films with > 1 Genre | 3,875 | 80.7% | **NORMALIZED** | Extracted into 12,188 rows in relational bridge `movie_genres.csv`. |
| **Single-Genre Tags** | Films with exactly 1 Genre | 900 | 18.7% | **VERIFIED** | Direct 1:1 genre link. |
| **Uncategorized** | Films with 0 Genres | 28 | 0.6% | **HANDLED** | Mapped to `Uncategorized` (Genre ID 0) to maintain referential integrity. |
| **Film Duration** | Missing / Invalid Runtime ($\le 0$) | 37 | 0.8% | **HANDLED** | Flagged; excluded from runtime average calculations (Reference median: 103 min). |
| **Release Dates** | Missing Release Date | 1 | 0.02% | **RESOLVED** | Identified ID 380097 (*America Is Still the Place*); verified release date imputed (2014-04-22). |

---

## 2. Deep-Dive on Critical Acceptance Test Cases

### 2.1 Test Case 1: Missing Budget & Zero Revenue Handling
A recurring failure in academic analytics projects is the silent conversion of missing budgets into `0` or arbitrary imputations. In theatrical film finance:
- An unreported budget does **not** mean a film cost zero dollars to make.
- Zero reported theatrical revenue does **not** mean a film was viewed by nobody (it often indicates direct-to-video, festival screening, or territorial rights sales).
- **Rule Enforced:**
  $$\text{Profit} = \begin{cases} \text{Revenue} - \text{Budget} & \text{if } \text{Budget} > 0 \land \text{Revenue} > 0 \\ \text{NULL} & \text{otherwise} \end{cases}$$
  This strictly prevents negative profit distortions (e.g., a movie with $\$0$ budget and $\$100\text{M}$ revenue reporting an artificial $\$100\text{M}$ pure profit, or $\$50\text{M}$ budget and $\$0$ revenue reporting an artificial $\$50\text{M}$ loss when revenue was merely unrecorded).

### 2.2 Test Case 2: Multi-Genre Normalization
In the raw TMDB file, `genres` is stored as an escaped JSON array string (e.g., `[{"id": 18, "name": "Drama"}, {"id": 10749, "name": "Romance"}]`).
- 80.7% of all titles belong to more than one genre.
- Naïve grouping directly on comma-separated strings produces hundreds of fragmented combinations (e.g., "Action|Drama" vs "Drama|Action").
- Flattening by simply unnesting in a single flat table inflates the catalog row count from 4,803 to 12,188, which falsely triples total portfolio box-office revenue to over \$1.1 Trillion!
- **Architecture Solution:** We implemented a normalized relational model with a bridge table (`movie_genres.csv`). In Power BI, overall KPIs evaluate at the `Cleaned_Movies` table grain, guaranteeing that total revenue is exactly **\$395,097,847,444.00**, while genre-level visuals correctly aggregate associated films without double-counting the portfolio total.

### 2.3 Test Case 3: TMDB Community Ratings Governance
- Community ratings are extracted from `vote_average` on a scale from 0.0 to 10.0.
- Mean rating across the entire catalog is **6.09**.
- Minimum vote counts were validated: movies with very few votes (e.g., 1–5 votes) can display misleading 10.0 or 0.0 ratings. The interactive slicer provides a `Minimum Vote Count` filter to allow analysts to isolate robust ratings ($>50$ or $>100$ votes).
- **Naming Rule:** All dashboard titles and documentation strictly label ratings as **TMDB Ratings**, adhering to academic integrity requirements prohibiting the mislabeling of TMDB data as IMDb data.
