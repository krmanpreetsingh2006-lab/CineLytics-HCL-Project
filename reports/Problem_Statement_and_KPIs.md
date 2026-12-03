# CINELYTICS: Problem Statement & Key Performance Indicators (KPIs)
**Project Title:** Movie Ratings & Box-Office Intelligence  
**Academic Topic:** Topic No. 22 (Movie Ratings and Box-Office Analysis)  
**Curriculum Domain:** Sports & Entertainment Analytics  
**Primary Deliverable Platform:** Power BI Desktop, Python (Pandas/NumPy), Oracle SQL  

---

## 1. Executive Problem Statement

In the modern global entertainment industry, theatrical film production represents high-stakes capital allocation. Production budgets routinely exceed \$200 million per tentpole picture, yet commercial theatrical outcomes are characterized by extreme skewness, high financial volatility, and asymmetric payoff structures. 

Studio executives, content acquisition teams, and film slate financiers face critical business challenges:
1. **Uncertain Capital Efficiency:** How does capital investment (production budget) translate into worldwide theatrical box-office revenue and net profitability? Where is the point of diminishing marginal returns?
2. **Audience Sentiment vs. Commercial Success:** To what degree do audience sentiment metrics (specifically TMDB community ratings on a 0.0–10.0 scale) correlate with box-office gross? Can critical acclaim cushion financial risk?
3. **Genre Dynamics & Capital Allocation:** Which cinematic genres yield the highest capital returns on investment (ROI %), and which exhibit defensive stability? How should slate portfolios balance high-budget Action/Adventure tentpoles against high-margin Horror and Animation?
4. **Data Fragmentation & Multi-Genre Contamination:** Real-world film metadata frequently assigns multiple genres to a single film (e.g., *Avatar* is Action, Adventure, Fantasy, and Sci-Fi). Naïve aggregations double- or triple-count revenues and budgets, leading to heavily distorted portfolio KPIs.
5. **Data Degradation in Legacy Records:** Archival databases contain unrecorded budgets and revenues stored as zero. A robust analytics engine must never silently overwrite missing data with zero or substitute arbitrary mean values, but rather quarantine and isolate clean analytical populations.

**CINELYTICS** resolves these challenges by implementing a multi-tiered data pipeline that ingests, cleanses, normalizes, and models TMDB catalog data, presenting an executive dashboard designed for theatrical studio decision-makers.

---

## 2. Key Performance Indicators (KPIs) & Mathematical Definitions

The analytics architecture enforces a strict distinction between **Portfolio-Level Deduplicated KPIs** (evaluated at the unique film grain) and **Genre-Level Non-Additive Metrics** (evaluated across the relational bridge entity).

### 2.1 Executive Portfolio KPIs

| KPI Name | DAX / SQL Formula | Business Rationale & Filter Scope | Target Scale / Unit |
| :--- | :--- | :--- | :--- |
| **Total Catalog Movies** | $\text{DistinctCount}(\text{movie\_id})$ | Measures the total breadth of the analyzed theatrical catalog. Evaluated across all 4,803 titles. | Whole Number |
| **Average TMDB Rating** | $\frac{1}{N} \sum_{i=1}^{N} \text{vote\_average}_i$ | Community reception score (0.0 to 10.0 scale). Note: TMDB community voting, **never** IMDb. | 0.00 – 10.00 |
| **Total Box Office Revenue** | $\sum \text{revenue}_i$ | Global gross theatrical box-office earnings across all catalog films. | Billions USD (\$B) |
| **Total Production Budget** | $\sum \text{budget}_i$ | Direct capital invested in production, talent, physical staging, and CGI assets. | Billions USD (\$B) |
| **Total Commercial Profit** | $\sum_{i \in \text{Valid}} (\text{revenue}_i - \text{budget}_i)$ | Net commercial surplus. **Strictly filtered** where $\text{budget} > 0$ AND $\text{revenue} > 0$. | Billions USD (\$B) |
| **Portfolio ROI %** | $\frac{\text{Total Revenue} - \text{Total Budget}}{\text{Total Budget}} \times 100$ | Aggregate capital multiplier. Measures theatrical return per dollar of production outlay. | Percentage (%) |
| **Average Movie Runtime** | $\frac{1}{K} \sum_{k \in \text{Valid}} \text{runtime}_k$ | Median and mean duration of theatrical cuts. Excludes missing/zero runtimes ($N=37$). | Minutes |

---

### 2.2 Genre Intelligence Metrics (Non-Additive Grain)

Because 80.7% of catalog films belong to two or more genres, genre metrics attribute the full movie box-office gross and budget to each associated genre. **Genre totals must never be summed to form an overall portfolio total.**

| Metric Name | Calculation Method | Analytical Purpose |
| :--- | :--- | :--- |
| **Genre Movie Count** | $\text{DistinctCount}(\text{movie\_id})$ filtered by genre link | Measures genre market saturation and slate volume. |
| **Genre Total Revenue** | $\sum \text{revenue}$ for films mapped to genre | Ranks theatrical gross revenue generation by genre. |
| **Genre Total Profit** | $\sum (\text{revenue} - \text{budget})$ where calculable | Identifies true commercial profitability across genres. |
| **Genre ROI %** | $\frac{\text{Genre Revenue} - \text{Genre Budget}}{\text{Genre Budget}} \times 100$ | Ranks capital efficiency (e.g., Animation vs. Action). |
| **Genre TMDB Rating** | $\text{Mean}(\text{vote\_average})$ for genre films | Benchmarks audience satisfaction and quality consistency. |

---

### 2.3 Data Quality & Governance Indicators

| Audit Indicator | Calculation Rule | Flagging & Governance Behavior |
| :--- | :--- | :--- |
| **Missing Budget Count** | $\text{Count}(\text{budget} \le 0)$ | Preserved with flag `is_budget_missing = 1`. Excluded from profit calculations. |
| **Zero Revenue Count** | $\text{Count}(\text{revenue} \le 0)$ | Preserved with flag `is_revenue_zero = 1`. Excluded from profit calculations. |
| **Calculable Profit Cohort** | $\text{Count}(\text{budget} > 0 \land \text{revenue} > 0)$ | Flagged `is_profit_calculable = 1`. Verified commercial sample ($N=3,229$). |
| **Multi-Genre Overlap** | $\text{Count}(\text{genre\_count} > 1)$ | Normalized into 12,188 bridge records; eliminates duplicate grain. |

---

## 3. Key Stakeholder Personas & Use Cases

1. **Chief Content Officer (CCO):** Uses **Page 1 (Cinematic Overview)** to monitor portfolio revenue trajectories, aggregate box office performance, and historical release momentum.
2. **Head of Theatrical Distribution:** Uses **Page 2 (Genre Intelligence)** to determine genre slate allocation, identifying high-grossing genres (Action, Adventure) versus high-ROI genres (Animation, Family).
3. **Greenlight / Finance Committee:** Uses **Page 3 (Box Office & Profitability)** to benchmark proposed production budgets against historical revenue return curves and avoid the "Flop Quadrant".
4. **Data Governance & Catalog Analyst:** Uses **Page 4 (Movie Explorer & Data Quality)** to audit metadata anomalies, track missing financial records, and query specific movie records with full multi-slicer filtering.
