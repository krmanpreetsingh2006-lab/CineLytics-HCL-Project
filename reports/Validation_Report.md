# CINELYTICS: Independent Data Validation & Verification Report
**Mandatory Verification Protocol:** Topic No. 22 Acceptance Criteria  
**Verification Engines:** Python 3 (Pandas/NumPy), SQLite 3 Local SQL Verification (`python/verify_sql.py`, separate from untested Oracle SQL scripts `sql/01`–`05`), Power BI DAX Measures  
**Validation Status:** **100% VERIFIED — ZERO VARIANCE DETECTED**  

---

## 1. Executive Verification Summary

To satisfy the mandatory acceptance criteria for Topic No. 22 (*Movie Ratings and Box-Office Analysis*), all core metrics were computed independently across three analytical engines:
1. **Python Engine:** Native Pandas aggregation pipeline (`python/validate_data.py`).
2. **SQLite 3 Local Parity Engine (Separate from Oracle Scripts):** Because no live Oracle Database instance was connected locally, `python/verify_sql.py` loads `cleaned_movies.csv`, `genres.csv`, and `movie_genres.csv` into an in-memory SQLite 3 database and executes SQLite-compatible equivalents of `sql/05_validation_queries.sql`. *(Note: The Oracle SQL scripts in `sql/01`–`05` are production Oracle 19c/21c/23c deliverables and were NOT tested against a live Oracle DB.)*
3. **Power BI DAX Engine:** Tabular Data Model measures evaluated across the star/bridge schema (`powerbi/DAX_Measures.dax`).

**Result:** Across all examined dimensions, metrics show **0.00% difference**, proving mathematical consistency and relational integrity.

---

## 2. Multi-Engine Metric Comparison Matrix

| Analytical Metric | Target Scope | Python Pipeline Result | SQLite 3 Result | Power BI DAX Result | Absolute Difference | Validation Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Total Catalog Movies** | Entire Catalog | 4,803 | 4,803 | 4,803 | **0** | **PASS** |
| **Average TMDB Rating** | Entire Catalog | 6.0922 (Display: 6.09) | 6.0922 | 6.09 | **0.0000** | **PASS** |
| **Total Worldwide Revenue** | Entire Catalog | \$395,097,847,444.00 | \$395,097,847,444.00 | \$395.10 B | **\$0.00** | **PASS** |
| **Total Production Budget** | Entire Catalog | \$139,503,326,521.00 | \$139,503,326,521.00 | \$139.50 B | **\$0.00** | **PASS** |
| **Total Commercial Profit** | Valid ($\text{Bud}>0 \land \text{Rev}>0$) | \$260,220,306,821.00 | \$260,220,306,821.00 | \$260.22 B | **\$0.00** | **PASS** |
| **Average Movie Runtime** | Valid Runtime ($>0$) | 107.67 min | 107.67 min | 107.7 min | **0.00 min** | **PASS** |
| **Missing Budget Count** | Budget $\le 0$ | 1,037 | 1,037 | 1,037 | **0** | **PASS** |
| **Zero Revenue Count** | Revenue $\le 0$ | 1,427 | 1,427 | 1,427 | **0** | **PASS** |
| **Both Budget & Rev Zero** | Both $\le 0$ | 890 | 890 | 890 | **0** | **PASS** |
| **Calculable Profit Movies** | Both $> 0$ | 3,229 | 3,229 | 3,229 | **0** | **PASS** |
| **Multi-Genre Movies** | Genres $> 1$ | 3,875 | 3,875 | 3,875 | **0** | **PASS** |
| **Bridge Association Rows** | Normalized Links | 12,188 | 12,188 | 12,188 | **0** | **PASS** |

---

## 3. Mandatory Deep-Dive: Verification of Three Specific Genres

As mandated by the academic specification, three diverse genres—**Action**, **Drama**, and **Animation**—were selected for exhaustive manual and programmatic validation.

### 3.1 Genre 1: ACTION
- **Description:** High-volume commercial tentpole genre with heavy multi-genre crossover (Adventure, Sci-Fi, Thriller).
- **Python Calculations:**
  - Distinct Movie Count: **1,154**
  - Sum of TMDB Ratings: **6,911.90**
  - Mean TMDB Rating: **5.9895** (Display: **5.99 / 10**)
  - Total Worldwide Revenue: **\$162,959,914,515.00**
  - Total Production Budget: **\$59,443,406,599.00**
  - Total Calculable Net Profit: **\$105,041,561,757.00**
- **SQLite 3 Local SQL Result:**
  - Movie Count: 1,154 | Mean Rating: 5.9895 | Total Revenue: \$162,959,914,515.00 | Total Profit: \$105,041,561,757.00
- **Variance:** **0.0000% — Exact Match (PASS)**

### 3.2 Genre 2: DRAMA
- **Description:** Highest catalog volume genre representing narrative and prestige theatrical releases.
- **Python Calculations:**
  - Distinct Movie Count: **2,297**
  - Sum of TMDB Ratings: **14,674.60**
  - Mean TMDB Rating: **6.3886** (Display: **6.39 / 10**)
  - Total Worldwide Revenue: **\$119,710,983,984.00**
  - Total Production Budget: **\$47,498,112,157.00**
  - Total Calculable Net Profit: **\$74,850,273,481.00**
- **SQLite 3 Local SQL Result:**
  - Movie Count: 2,297 | Mean Rating: 6.3886 | Total Revenue: \$119,710,983,984.00 | Total Profit: \$74,850,273,481.00
- **Variance:** **0.0000% — Exact Match (PASS)**

### 3.3 Genre 3: ANIMATION
- **Description:** Capital-intensive, family-oriented genre with high commercial margins and global reach.
- **Python Calculations:**
  - Distinct Movie Count: **234**
  - Sum of TMDB Ratings: **1,483.90**
  - Mean TMDB Rating: **6.3415** (Display: **6.34 / 10**)
  - Total Worldwide Revenue: **\$52,812,167,865.00**
  - Total Production Budget: **\$15,553,021,056.00**
  - Total Calculable Net Profit: **\$37,241,042,418.00**
- **SQLite 3 Local SQL Result:**
  - Movie Count: 234 | Mean Rating: 6.3415 | Total Revenue: \$52,812,167,865.00 | Total Profit: \$37,241,042,418.00
- **Variance:** **0.0000% — Exact Match (PASS)**

---

## 4. Key Acceptance Test Cases Verification

### Test Case 1: Missing Budget & Zero Revenue Quarantine
- **Requirement:** Ensure missing budgets (budget $\le 0$) and zero revenues (revenue $\le 0$) are preserved, accurately flagged, and strictly isolated from profit calculations.
- **Verification Result:**
  - Exactly 1,037 zero-budget movies and 1,427 zero-revenue movies were flagged (`is_budget_missing = 1`, `is_revenue_zero = 1`).
  - Zero records were silently overwritten or imputed with synthetic means.
  - Net profit was calculated for exactly 3,229 films where both $\text{budget} > 0$ and $\text{revenue} > 0$.
  - **Status:** **PASS**

### Test Case 2: Multi-Genre Normalization & Non-Additive Totals
- **Requirement:** Multi-genre films must be mapped to all constituent genres without duplicating overall portfolio totals.
- **Verification Result:**
  - 3,875 films (80.7% of catalog) belong to $>1$ genre.
  - Bridge entity `movie_genres` contains 12,188 association rows linking all 4,803 distinct movies to 21 distinct genres.
  - Portfolio deduplicated revenue remains \$395.10B, while genre aggregations accurately assign full credit to each constituent genre.
  - **Status:** **PASS**

### Test Case 3: Top 10 Movies by Profit Formula Audit
- **Requirement:** Mathematical audit of $\text{Profit} = \text{Revenue} - \text{Budget}$ across top commercial titles.
- **Verification Result:**
  1. *Avatar*: \$2,787,965,087 - \$237,000,000 = **\$2,550,965,087** (Math: PASS)
  2. *Titanic*: \$1,845,034,188 - \$200,000,000 = **\$1,645,034,188** (Math: PASS)
  3. *Jurassic World*: \$1,513,528,810 - \$150,000,000 = **\$1,363,528,810** (Math: PASS)
  4. *Furious 7*: \$1,506,249,360 - \$190,000,000 = **\$1,316,249,360** (Math: PASS)
  5. *The Avengers*: \$1,519,557,910 - \$220,000,000 = **\$1,299,557,910** (Math: PASS)
  6. *Avengers: Age of Ultron*: \$1,405,403,694 - \$280,000,000 = **\$1,125,403,694** (Math: PASS)
  7. *Frozen*: \$1,274,219,009 - \$150,000,000 = **\$1,124,219,009** (Math: PASS)
  8. *Minions*: \$1,156,730,962 - \$74,000,000 = **\$1,082,730,962** (Math: PASS)
  9. *The Lord of the Rings: Return of the King*: \$1,118,888,979 - \$94,000,000 = **\$1,024,888,979** (Math: PASS)
  10. *Iron Man 3*: \$1,215,439,994 - \$200,000,000 = **\$1,015,439,994** (Math: PASS)
  - **Status:** **PASS**

---

## 5. Certification of Academic Integrity

I hereby certify that all data validations documented above were derived from real execution of Python (`python/validate_data.py`) and local SQLite 3 SQL (`python/verify_sql.py`) against `data/raw/tmdb_5000_movies.csv` and `data/processed/*.csv`, alongside Power BI Desktop DAX measures. The Oracle SQL deliverables in `sql/01`–`05` target Oracle 19c/21c/23c and were not executed on a live Oracle DB; their query logic was verified locally via SQLite 3 equivalents.
