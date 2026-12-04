"""
CINELYTICS: HCL Tech Project Presentation Builder
Project No. 22 — Movie Ratings & Box-Office Analysis
Output: presentation/CineLytics_Presentation.pptx
Theme: Cinematic Dark Navy (#0B0E14 / #141824) with Gold (#F5C518) & Cyan (#38BDF8) Accents
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

WORKSPACE = r"C:\Users\krman\OneDrive\Desktop\CineLytics"
PRES_DIR = os.path.join(WORKSPACE, "presentation")
OUTPUT_PPTX = os.path.join(PRES_DIR, "CineLytics_Presentation.pptx")
SS_DIR = os.path.join(WORKSPACE, "Cinelytics_AI_Working", "Dashboard_Screenshots")
ER_PATH = os.path.join(WORKSPACE, "reports", "ER_Diagram.png")

BG_DARK = RGBColor(0x0B, 0x0E, 0x14)
CARD_BG = RGBColor(0x14, 0x18, 0x24)
NAVY_ACCENT = RGBColor(0x1C, 0x25, 0x41)
GOLD = RGBColor(0xF5, 0xC5, 0x18)
CYAN = RGBColor(0x38, 0xBD, 0xF8)
GREEN = RGBColor(0x10, 0xB9, 0x81)
WHITE = RGBColor(0xF8, 0xFA, 0xFC)
MUTED = RGBColor(0x94, 0xA3, 0xB8)
BORDER = RGBColor(0x2D, 0x37, 0x48)


def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, section_num, title, subtitle=""):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = GOLD
    bar.line.fill.background()

    # Title box
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(11.8), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = f"{section_num}  |  " if section_num else ""
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(22)
    r1.font.bold = True
    r1.font.color.rgb = GOLD

    r2 = p.add_run()
    r2.text = title
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(24)
    r2.font.bold = True
    r2.font.color.rgb = WHITE

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(12.5)
        p2.font.color.rgb = MUTED

    # Divider
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.22), Inches(12.13), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    line.line.fill.background()


def add_footer(slide, slide_num, total_slides):
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.1), Inches(12.13), Inches(0.3))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = f"CINELYTICS  |  HCL Tech Project No. 22: Movie Ratings & Box-Office Analysis"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = MUTED

    tb_r = slide.shapes.add_textbox(Inches(11.2), Inches(7.1), Inches(1.5), Inches(0.3))
    tf_r = tb_r.text_frame
    pr = tf_r.paragraphs[0]
    pr.alignment = PP_ALIGN.RIGHT
    pr.text = f"{slide_num} / {total_slides}"
    pr.font.name = "Segoe UI"
    pr.font.size = Pt(9.5)
    pr.font.bold = True
    pr.font.color.rgb = GOLD


def add_card(slide, left, top, width, height, title, bullets, accent=GOLD):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = BORDER
    card.line.width = Pt(1)

    # Top accent strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left + 0.12), Inches(top + 0.12), Inches(0.55), Inches(0.05))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.24), Inches(width - 0.36), Inches(height - 0.36))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = "Segoe UI"
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = accent
    p0.space_after = Pt(8)

    for b_lead, b_body in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(6)
        if b_lead:
            r1 = p.add_run()
            r1.text = f"▪ {b_lead}: "
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(12.5)
            r1.font.bold = True
            r1.font.color.rgb = WHITE
        r2 = p.add_run()
        r2.text = b_body if b_lead else f"▪ {b_body}"
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(12.5)
        r2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)


def add_kpi_tile(slide, left, top, width, height, label, value, sub, val_color=GOLD):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.08
    box.fill.solid()
    box.fill.fore_color.rgb = CARD_BG
    box.line.color.rgb = BORDER
    box.line.width = Pt(1)

    tb = slide.shapes.add_textbox(Inches(left + 0.14), Inches(top + 0.12), Inches(width - 0.28), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = label.upper()
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(10)
    p1.font.bold = True
    p1.font.color.rgb = MUTED

    p2 = tf.add_paragraph()
    p2.text = value
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(22)
    p2.font.bold = True
    p2.font.color.rgb = val_color
    p2.space_before = Pt(3)
    p2.space_after = Pt(2)

    p3 = tf.add_paragraph()
    p3.text = sub
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)


def build_presentation():
    os.makedirs(PRES_DIR, exist_ok=True)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    total_slides = 17  # 14 required sections; Section 10 expands cleanly across 4 actual Power BI dashboard slides

    # ==========================================================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================================================
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1)
    top_band = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    top_band.fill.solid()
    top_band.fill.fore_color.rgb = GOLD
    top_band.line.fill.background()

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.85), Inches(1.1), Inches(4.5), Inches(0.42))
    badge.adjustments[0] = 0.2
    badge.fill.solid()
    badge.fill.fore_color.rgb = NAVY_ACCENT
    badge.line.color.rgb = GOLD
    btf = badge.text_frame
    bp = btf.paragraphs[0]
    bp.alignment = PP_ALIGN.CENTER
    bp.text = "HCL TECH PROJECT NO. 22  |  SPORTS & ENTERTAINMENT"
    bp.font.name = "Segoe UI"
    bp.font.size = Pt(10.5)
    bp.font.bold = True
    bp.font.color.rgb = GOLD

    tb = s1.shapes.add_textbox(Inches(0.85), Inches(1.75), Inches(11.6), Inches(2.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CINELYTICS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = GOLD

    p2 = tf.add_paragraph()
    p2.text = "Movie Ratings & Box-Office Analysis"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(30)
    p2.font.bold = True
    p2.font.color.rgb = WHITE
    p2.space_after = Pt(12)

    p3 = tf.add_paragraph()
    p3.text = "End-to-End Analytics Pipeline Using Python, Oracle/SQLite SQL & Microsoft Power BI Desktop"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(16)
    p3.font.color.rgb = MUTED

    # Bottom summary strip
    add_kpi_tile(s1, 0.85, 4.95, 2.75, 1.35, "Catalog Scope", "4,803", "TMDB Movies (1916–2017)", WHITE)
    add_kpi_tile(s1, 3.80, 4.95, 2.75, 1.35, "Gross Box Office", "$395.10B", "Deduplicated Movie Grain", CYAN)
    add_kpi_tile(s1, 6.75, 4.95, 2.75, 1.35, "Commercial Profit", "$260.22B", "3,229 Validated Releases", GREEN)
    add_kpi_tile(s1, 9.70, 4.95, 2.75, 1.35, "Mean TMDB Rating", "6.09 / 10", "198.2% Commercial ROI", GOLD)

    tb_repo = s1.shapes.add_textbox(Inches(0.85), Inches(6.6), Inches(11.6), Inches(0.45))
    tf_r = tb_repo.text_frame
    pr = tf_r.paragraphs[0]
    pr.text = "GitHub: https://github.com/krmanpreetsingh2006-lab/CineLytics-HCL-Project.git   |   Dataset: TMDB 5,000 Movies"
    pr.font.name = "Segoe UI"
    pr.font.size = Pt(11)
    pr.font.color.rgb = MUTED

    # ==========================================================================
    # SLIDE 2: INTRODUCTION
    # ==========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2)
    add_header(s2, "01", "Project Introduction", "Decoding Commercial Returns & Audience Reception in Global Cinema")
    add_card(s2, 0.6, 1.5, 5.9, 5.2, "Industry Context", [
        ("Capital Intensity", "Theatrical films routinely require $50M–$250M+ in upfront production outlay under volatile demand."),
        ("Decision Friction", "Audience/critical ratings frequently diverge from box-office gross and capital ROI."),
        ("Platform Purpose", "CINELYTICS delivers an empirical, multi-engine intelligence pipeline supporting greenlight, genre allocation, and audit decisions.")
    ], GOLD)
    add_card(s2, 6.8, 1.5, 5.9, 5.2, "End-to-End Pipeline Scope", [
        ("Data Engineering", "Python preprocessing cleans 4,803 records, extracts JSON genres, and computes commercial eligibility flags."),
        ("Relational SQL", "Oracle SQL schema + local SQLite parity suite verify non-additive genre metrics & Top 10 rankings."),
        ("Executive BI", "Four-page interactive Power BI suite (47 visuals, 23 DAX measures) built over a normalized star/bridge model.")
    ], CYAN)
    add_footer(s2, 2, total_slides)

    # ==========================================================================
    # SLIDE 3: PROBLEM STATEMENT
    # ==========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3)
    add_header(s3, "02", "Problem Statement", "Three Core Analytical Hazards in Entertainment Metadata")
    add_card(s3, 0.6, 1.5, 3.85, 5.2, "1. Financial Zero Distortion", [
        ("Issue", "1,037 movies report $0 budget and 1,427 report $0 revenue."),
        ("Risk", "Naïve averaging treats missing budgets as $0 cost (infinite ROI) and unreported revenues as 100% losses."),
        ("Fix", "Explicit audit flags quarantine 1,574 incomplete films.")
    ], GOLD)
    add_card(s3, 4.72, 1.5, 3.85, 5.2, "2. Multi-Genre Inflation", [
        ("Issue", "3,875 films (80.7%) belong to multiple genres in JSON arrays."),
        ("Risk", "Naïve flattening swells rows from 4,803 to 12,188, tripling portfolio revenue from $395.1B to >$1.1T."),
        ("Fix", "Normalized bridge table MOVIE_GENRES + DAX TREATAS.")
    ], CYAN)
    add_card(s3, 8.85, 1.5, 3.88, 5.2, "3. Rating vs. Profit Gap", [
        ("Issue", "High TMDB ratings do not guarantee box-office surplus."),
        ("Risk", "Producers lack visibility into budget thresholds and genre ROI efficiency."),
        ("Fix", "Quadrant & ROI benchmarking across 3,229 valid commercial titles.")
    ], GREEN)
    add_footer(s3, 3, total_slides)

    # ==========================================================================
    # SLIDE 4: PROJECT OBJECTIVES
    # ==========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4)
    add_header(s4, "03", "Project Objectives", "Delivering Reproducible, Multi-Engine Analytical Parity")
    add_card(s4, 0.6, 1.5, 12.13, 5.2, "Five Mandatory Engineering & Analytical Milestones", [
        ("1. Data Cleansing & Flagging", "Audit all 4,803 TMDB records; flag missing budgets (1,037) and zero revenues (1,427) without synthetic overwriting."),
        ("2. Multi-Genre Normalization", "Parse JSON genre arrays into 21 genre dimensions and 12,188 normalized bridge links (including 28 Uncategorized titles)."),
        ("3. Relational SQL & Views", "Author Oracle SQL DDL, CTE/window queries (DENSE_RANK, LAG, MEDIAN), BI views, and run live SQLite verification."),
        ("4. Four-Page Power BI Dashboard", "Preserve user's Page 1 (Cinematic Overview) and deliver Pages 2–4 with accurate ROI formatting & slicers."),
        ("5. Cross-Engine Validation", "Manually verify 3 target genres (Action, Drama, Animation) and prove 0.00% variance across Python, SQL, and DAX.")
    ], GOLD)
    add_footer(s4, 4, total_slides)

    # ==========================================================================
    # SLIDE 5: DATASET OVERVIEW
    # ==========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5)
    add_header(s5, "04", "Dataset Overview", "TMDB 5,000 Movies Catalog (data/raw/tmdb_5000_movies.csv)")
    add_kpi_tile(s5, 0.6, 1.45, 2.85, 1.25, "Total Records", "4,803", "0 Duplicate Movie IDs", WHITE)
    add_kpi_tile(s5, 3.69, 1.45, 2.85, 1.25, "Time Horizon", "1916 – 2017", "90 Distinct Release Years", CYAN)
    add_kpi_tile(s5, 6.78, 1.45, 2.85, 1.25, "Genre Links", "12,188", "Across 21 Genre Categories", GOLD)
    add_kpi_tile(s5, 9.88, 1.45, 2.85, 1.25, "Valid Commercial", "3,229", "67.23% Profit-Calculable", GREEN)

    add_card(s5, 0.6, 2.95, 12.13, 3.85, "Core Raw & Engineered Attributes", [
        ("Identifiers & Temporal", "movie_id (PK), title, original_title, release_date (ID 380097 imputed 2014-04-22), release_year, runtime (mean 107.7 min)."),
        ("Ratings & Popularity", "vote_average (TMDB Community Rating 0.0–10.0, mean 6.09; never labeled IMDb), vote_count, popularity."),
        ("Financials & Derived KPIs", "budget ($139.50B total), revenue ($395.10B total), profit ($260.22B net on 3,229 valid), roi_percentage (198.23% commercial ROI)."),
        ("Governance & Genres", "genre_names, genre_count, is_budget_missing, is_revenue_zero, is_profit_calculable, Commercial Status.")
    ], CYAN)
    add_footer(s5, 5, total_slides)

    # ==========================================================================
    # SLIDE 6: TECHNOLOGIES USED
    # ==========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6)
    add_header(s6, "05", "Technologies Used", "Modern Analytics Stack Across Engineering, Storage & BI")
    add_card(s6, 0.6, 1.5, 3.85, 5.2, "Python & Jupyter", [
        ("Pandas & NumPy", "Automated ingestion, JSON parsing, vectorized profit/ROI calculations."),
        ("Matplotlib & Seaborn", "Dark-mode EDA charts inside Cinelytics_Analysis.ipynb."),
        ("Verification", "nbclient execution + validate_data.py assertion suite.")
    ], GOLD)
    add_card(s6, 4.72, 1.5, 3.85, 5.2, "SQL & Modeling", [
        ("Oracle SQL (19c/21c/23c)", "Normalized DDL, Foreign Keys, External Tables, CTEs, DENSE_RANK, LAG."),
        ("SQLite 3 Parity Engine", "Local in-memory SQL execution proving 0.00% discrepancy vs. Python."),
        ("Relational Model", "Star/Bridge schema separating grain.")
    ], CYAN)
    add_card(s6, 8.85, 1.5, 3.88, 5.2, "Power BI & Tooling", [
        ("Power BI Desktop", "Original Cinelytics.pbix + 4-page PBIP/PBIR v1.1.0 project."),
        ("TMDL & DAX", "23 measures, TREATAS multi-genre filter propagation, DATATABLE audit."),
        ("Git & Reporting", "GitHub VCS, ReportLab SRS PDF, python-pptx deck.")
    ], GREEN)
    add_footer(s6, 6, total_slides)

    # ==========================================================================
    # SLIDE 7: SYSTEM ARCHITECTURE
    # ==========================================================================
    s7 = prs.slides.add_slide(blank)
    set_slide_bg(s7)
    add_header(s7, "06", "System Architecture", "Normalized Star / Bridge Data Model Eliminating Multi-Genre Duplication")
    if os.path.exists(ER_PATH):
        s7.shapes.add_picture(ER_PATH, Inches(0.6), Inches(1.42), width=Inches(8.3))
    add_card(s7, 9.1, 1.42, 3.63, 5.35, "Architecture Highlights", [
        ("1. MOVIES (4,803)", "Unique film grain. Portfolio KPIs evaluate strictly here ($395.10B)."),
        ("2. GENRES (21)", "Lookup dimension covering 20 TMDB genres + Uncategorized."),
        ("3. MOVIE_GENRES (12,188)", "Bridge entity resolving M:N genre tags via FK constraints."),
        ("4. BI Layer (6 Tables)", "Includes data_quality_report & date hierarchies.")
    ], GOLD)
    add_footer(s7, 7, total_slides)

    # ==========================================================================
    # SLIDE 8: PYTHON IMPLEMENTATION
    # ==========================================================================
    s8 = prs.slides.add_slide(blank)
    set_slide_bg(s8)
    add_header(s8, "07", "Python Implementation", "Modular ETL Pipeline, Exploratory Notebook & Automated Audits")
    add_card(s8, 0.6, 1.5, 5.9, 5.2, "Production Python Modules (python/)", [
        ("clean_data.py", "Loads raw CSV, unnesting JSON genres into normalized tables and generating 12 data quality metrics."),
        ("analysis.py", "Computes deduplicated portfolio KPIs, genre intelligence, yearly trends (1916–2017), and Top 10 profit films."),
        ("validate_data.py", "Runs automated assertions across Action, Drama, Animation, zero-handling, and Top 10 math."),
        ("verify_sql.py", "Executes local SQLite SQL verification queries against processed CSVs.")
    ], GOLD)
    add_card(s8, 6.8, 1.5, 5.9, 5.2, "Jupyter Notebook (Cinelytics_Analysis.ipynb)", [
        ("Executed End-to-End", "All cells executed cleanly with saved tabular outputs and dark-mode visualizations."),
        ("Visualizations Built", "Top 10 Profit bar chart, Genre Revenue vs. Rating dual-axis plot, Budget vs. Revenue scatter, Rating histogram, Yearly Trends."),
        ("Reproducibility", "Reads directly from data/raw/tmdb_5000_movies.csv with zero hardcoded outputs.")
    ], CYAN)
    add_footer(s8, 8, total_slides)

    # ==========================================================================
    # SLIDE 9: SQL ANALYSIS
    # ==========================================================================
    s9 = prs.slides.add_slide(blank)
    set_slide_bg(s9)
    add_header(s9, "08", "SQL Analysis & Verification", "Oracle 19c/21c/23c Production Scripts & Local SQLite Parity Verification")
    add_card(s9, 0.6, 1.5, 5.9, 5.2, "Oracle SQL Deliverable Suite (sql/01–05)", [
        ("01_create_tables.sql", "DDL for MOVIES, GENRES, MOVIE_GENRES with PK/FK, CHECK constraints, and 7 indexes."),
        ("02_load_data.sql", "External Table & SQL*Loader (.ctl) ingestion specifications."),
        ("03_analysis_queries.sql", "7 queries using CTEs, DENSE_RANK(), LAG() YoY growth, MEDIAN() quadrants, and decade audits."),
        ("04_create_views.sql", "5 BI reporting views (VW_PORTFOLIO_SUMMARY, VW_GENRE_INTELLIGENCE, etc.)."),
        ("05_validation_queries.sql", "Benchmark SQL queries targeting Action, Drama, Animation & Top 10.")
    ], CYAN)
    add_card(s9, 6.8, 1.5, 5.9, 5.2, "Local SQLite Verification (Distinguished from Oracle)", [
        ("Execution Scope", "Oracle scripts require a live Oracle DB; SQLite 3 (python/verify_sql.py) validates equivalent SQL against live CSVs."),
        ("Verified Counts", "MOVIES = 4,803 | GENRES = 21 | MOVIE_GENRES = 12,188 | Valid Commercial = 3,229."),
        ("Verified Financials", "Revenue = $395,097,847,444 | Budget = $139,503,326,521 | Profit = $260,220,306,821."),
        ("Top 10 Sum Verified", "Exact SQL sum = $13,548,017,993 ($13.55B) with 10/10 math_check PASS.")
    ], GREEN)
    add_footer(s9, 9, total_slides)

    # ==========================================================================
    # SLIDES 10–13: POWER BI DASHBOARD SCREENSHOTS (4 ACTUAL PAGES)
    # ==========================================================================
    dash_pages = [
        (
            "09A",
            "Power BI Dashboard — Page 1: Cinematic Overview",
            "Preserved Original User Page (12 Visuals): Portfolio KPIs, Genre Revenue/Rating, Top 10 Profit & Movie Explorer",
            "01_Cinematic_Overview.png.png",
            "Total Movies: 4,803 (5K)  |  Avg TMDB Rating: 6.09  |  Total Revenue: $395.10B  |  Total Profit: $260.22B"
        ),
        (
            "09B",
            "Power BI Dashboard — Page 2: Genre Intelligence",
            "Normalized Multi-Genre Benchmarking (10 Visuals): Volume, Revenue vs. Profit, TMDB Rating & Benchmarking Matrix",
            "02_Genre_Intelligence.png.png",
            "21 Genres  |  Top Revenue: Adventure ($164.84B, 214.6% ROI)  |  Top Volume: Drama (2,297)  |  Top Major Rating: Drama (6.39)  |  Top ROI: Animation (239.6%)"
        ),
        (
            "09C",
            "Power BI Dashboard — Page 3: Box Office & Profitability",
            "Commercial Viability & Capital Efficiency (11 Visuals): Top 10 Profit, Profit & ROI Combo, Budget vs. Revenue & Yearly Trends",
            "03_Box_Office_Profitability.png.png",
            "3,229 Commercial Movies  |  $139.50B Total Budget  |  $260.22B Profit  |  198.2% Commercial ROI  |  Avatar #1 ($2.55B)"
        ),
        (
            "09D",
            "Power BI Dashboard — Page 4: Movie Explorer & Data Quality",
            "Data Governance & Deep-Dive Explorer (14 Visuals): 5 Slicers, Quality Donut, 12-Rule Audit Table & Full Catalog Grid",
            "04_Movie_Explorer_Data_Quality.png.png",
            "Clean Commercial: 3,229 (67.2%)  |  Both Invalid: 890 (18.5%)  |  Zero Rev Only: 537 (11.2%)  |  Missing Budget Only: 147 (3.1%)"
        ),
    ]

    for idx, (sec, title, sub, fname, caption) in enumerate(dash_pages, start=10):
        sp = prs.slides.add_slide(blank)
        set_slide_bg(sp)
        add_header(sp, sec, title, sub)
        img_p = os.path.join(SS_DIR, fname)
        if os.path.exists(img_p):
            # 16:9 ratio image fit cleanly without cropping
            sp.shapes.add_picture(img_p, Inches(1.2), Inches(1.36), width=Inches(9.6))
        cap_box = sp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(6.68), Inches(12.13), Inches(0.36))
        cap_box.adjustments[0] = 0.2
        cap_box.fill.solid()
        cap_box.fill.fore_color.rgb = CARD_BG
        cap_box.line.color.rgb = GOLD
        ctf = cap_box.text_frame
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cp.text = caption
        cp.font.name = "Segoe UI"
        cp.font.size = Pt(11)
        cp.font.bold = True
        cp.font.color.rgb = WHITE
        add_footer(sp, idx, total_slides)

    # ==========================================================================
    # SLIDE 14: KEY INSIGHTS AND FINDINGS
    # ==========================================================================
    s14 = prs.slides.add_slide(blank)
    set_slide_bg(s14)
    add_header(s14, "10", "Key Insights & Findings", "Verified Financial & Audience Findings Across 4,803 Films")
    add_card(s14, 0.6, 1.5, 5.9, 5.2, "Commercial & Profitability Findings", [
        ("Pareto Box Office", "Top 10 profit champions generated $13.55B ($13,548,017,993) — 5.21% of all commercial profit ($260.22B)."),
        ("Portfolio Efficiency", "Across 3,229 valid commercial films ($131.27B budget, $391.49B revenue), net commercial ROI is 198.23%."),
        ("Top ROI Champion", "Minions ($74M budget → $1.16B revenue) delivered 1,463.2% ROI; Avatar leads total profit ($2.55B)."),
        ("Post-1990s Surge", "Global revenue expanded sharply from the mid-1990s to peak during 2010–2016.")
    ], GOLD)
    add_card(s14, 6.8, 1.5, 5.9, 5.2, "Genre & Audience Sentiment Findings", [
        ("Volume vs. Revenue", "Drama leads volume (2,297 films, 6.39 rating), while Adventure ($164.84B) & Action ($162.96B) lead revenue."),
        ("Highest Major ROI Genre", "Animation leads major genres in capital efficiency at 239.56% ROI across 234 films (6.34 rating)."),
        ("Rating Stability", "Catalog TMDB rating averages 6.09/10; History (6.72) and War (6.71) achieve highest niche ratings."),
        ("Multi-Genre Dominance", "80.7% of releases (3,875 films) combine multiple genres.")
    ], CYAN)
    add_footer(s14, 14, total_slides)

    # ==========================================================================
    # SLIDE 15: DATA CHALLENGES AND SOLUTIONS
    # ==========================================================================
    s15 = prs.slides.add_slide(blank)
    set_slide_bg(s15)
    add_header(s15, "11", "Data Challenges & Solutions", "Transparent Handling Without Silent Overwrites or Metric Distortion")
    add_card(s15, 0.6, 1.5, 12.13, 5.2, "Verified Audit Counts & Resolution Rules", [
        ("Missing / Zero Budgets (1,037 films — 21.59%)", "Preserved raw values and set is_budget_missing = 1; excluded from ROI & profit aggregations."),
        ("Zero Box-Office Revenue (1,427 films — 29.71%)", "Flagged is_revenue_zero = 1; 890 overlap with missing budget, 537 zero-revenue only, 147 missing-budget only."),
        ("Profit Isolation Rule (3,229 Clean Commercial)", "Profit & ROI computed strictly where budget > 0 AND revenue > 0 (checksum: 3,229 + 147 + 537 + 890 = 4,803)."),
        ("Multiple Genres per Movie (3,875 films — 80.7%)", "Parsed JSON into 12,188 bridge rows across 21 genres (28 zero-genre films mapped to Uncategorized ID 0)."),
        ("Missing Release Date & Runtime Anomalies", "Imputed validated 2014-04-22 date for ID 380097; flagged 37 invalid runtimes (valid mean: 107.7 min).")
    ], GOLD)
    add_footer(s15, 15, total_slides)

    # ==========================================================================
    # SLIDE 16: VALIDATION AND TESTING
    # ==========================================================================
    s16 = prs.slides.add_slide(blank)
    set_slide_bg(s16)
    add_header(s16, "12", "Validation & Testing", "Manual 3-Genre Verification & 0.00% Cross-Engine Parity")
    add_kpi_tile(s16, 0.6, 1.48, 3.85, 1.85, "Action Genre (N = 1,154)", "5.99 / 10", "Exact: 6,911.90 / 1,154 = 5.9895\nRev: $162.96B | Profit: $105.04B", CYAN)
    add_kpi_tile(s16, 4.74, 1.48, 3.85, 1.85, "Drama Genre (N = 2,297)", "6.39 / 10", "Exact: 14,674.60 / 2,297 = 6.3886\nRev: $119.71B | Profit: $74.85B", GOLD)
    add_kpi_tile(s16, 8.88, 1.48, 3.85, 1.85, "Animation Genre (N = 234)", "6.34 / 10", "Exact: 1,483.90 / 234 = 6.3415\nRev: $52.81B | Profit: $37.24B", GREEN)

    add_card(s16, 0.6, 3.55, 12.13, 3.25, "Comprehensive Automated & Manual Verification Checks", [
        ("Python vs. SQLite Parity", "validate_data.py and verify_sql.py confirm 0.00% variance across counts, ratings, revenue, budget, and profit."),
        ("Power BI TMDL Audit", "PBIR validator passes all 47 visual containers; Genre ROI & Commercial ROI fixed from 100x over-scaling to accurate decimal %."),
        ("Top 10 Math Verification", "10/10 profit champions pass Profit == Revenue - Budget assertion (sum = $13,548,017,993).")
    ], CYAN)
    add_footer(s16, 16, total_slides)

    # ==========================================================================
    # SLIDE 17: CONCLUSION AND FUTURE SCOPE
    # ==========================================================================
    s17 = prs.slides.add_slide(blank)
    set_slide_bg(s17)
    add_header(s17, "13", "Conclusion & Future Scope", "Project Summary, Strategic Takeaways & Next-Phase Enhancements")
    add_card(s17, 0.6, 1.5, 5.9, 5.2, "Conclusion", [
        ("Project Accomplished", "Successfully delivered an industry-grade Movie Ratings & Box-Office Intelligence platform for HCL Tech Project No. 22."),
        ("Methodological Rigor", "Eliminated double-counting and financial zero distortion while preserving 100% of the 4,803-film catalog."),
        ("Verified Parity", "Python and local SQLite 3 parity (0.00% variance) align with Power BI DAX; Oracle SQL scripts (sql/01–05) are untested on live Oracle DB.")
    ], GREEN)
    add_card(s17, 6.8, 1.5, 5.9, 5.2, "Limitations & Future Scope", [
        ("CPI Inflation Adjustment", "Normalize historical 1916–2017 nominal USD figures to constant real dollars."),
        ("Cast & Director Analytics", "Join tmdb_5000_credits.csv to quantify star-power & director ROI impact."),
        ("Live Streaming & Oracle Sync", "Connect SVOD/streaming viewership APIs and deploy DDL directly to an Oracle Cloud Autonomous DB.")
    ], GOLD)
    add_footer(s17, 17, total_slides)

    prs.save(OUTPUT_PPTX)
    print(f"Successfully generated PowerPoint deck: {OUTPUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_presentation()
