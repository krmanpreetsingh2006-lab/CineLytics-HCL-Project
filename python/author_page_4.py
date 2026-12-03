import json
import os

# ==============================================================================
# CINELYTICS — PAGE 4: MOVIE EXPLORER & DATA QUALITY
# Native PBIR v1.1.0 Authoring Script
# ==============================================================================

WORKSPACE = r"C:\Users\krman\OneDrive\Desktop\CineLytics"
REPORT_DIR = os.path.join(WORKSPACE, r"Cinelytics_AI_Working\Cinelytics_AI_Working.Report")
SEMANTIC_DIR = os.path.join(WORKSPACE, r"Cinelytics_AI_Working\Cinelytics_AI_Working.SemanticModel")

PAGE_4_ID = "d1e2f3a4b5c64d7e8f02"
PAGE_4_NAME = "Movie Explorer & Data Quality"
PAGE_DIR = os.path.join(REPORT_DIR, "definition", "pages", PAGE_4_ID)
VISUALS_DIR = os.path.join(PAGE_DIR, "visuals")

# Ensure directories exist
os.makedirs(VISUALS_DIR, exist_ok=True)

# ------------------------------------------------------------------------------
# STEP 1: Add data_quality_report.tmdl & Update model.tmdl
# ------------------------------------------------------------------------------
print("[1/5] Updating Semantic Model with data_quality_report and Page 4 measures...")

TABLES_DIR = os.path.join(SEMANTIC_DIR, "definition", "tables")
DQR_TMDL_PATH = os.path.join(TABLES_DIR, "data_quality_report.tmdl")

dqr_tmdl_content = '''table data_quality_report
\tlineageTag: e1a2b3c4-d5e6-4f7a-8b9c-0d1e2f3a4b5c

\tcolumn Category
\t\tdataType: string
\t\tlineageTag: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d
\t\tsummarizeBy: none
\t\tisNameInferred
\t\tsourceColumn: [Category]

\t\tannotation SummarizationSetBy = Automatic

\tcolumn Metric
\t\tdataType: string
\t\tlineageTag: b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e
\t\tsummarizeBy: none
\t\tisNameInferred
\t\tsourceColumn: [Metric]

\t\tannotation SummarizationSetBy = Automatic

\tcolumn Value
\t\tdataType: string
\t\tlineageTag: c3d4e5f6-a7b8-4c9d-0e1f-2a3b4c5d6e7f
\t\tsummarizeBy: none
\t\tisNameInferred
\t\tsourceColumn: [Value]

\t\tannotation SummarizationSetBy = Automatic

\tcolumn Status
\t\tdataType: string
\t\tlineageTag: d4e5f6a7-b8c9-4d0e-1f2a-3b4c5d6e7f8a
\t\tsummarizeBy: none
\t\tisNameInferred
\t\tsourceColumn: [Status]

\t\tannotation SummarizationSetBy = Automatic

\tcolumn Notes
\t\tdataType: string
\t\tlineageTag: e5f6a7b8-c9d0-4e1f-2a3b-4c5d6e7f8a9b
\t\tsummarizeBy: none
\t\tisNameInferred
\t\tsourceColumn: [Notes]

\t\tannotation SummarizationSetBy = Automatic

\tpartition data_quality_report = calculated
\t\tmode: import
\t\tsource =
\t\t\tDATATABLE (
\t\t\t\t"Category", STRING,
\t\t\t\t"Metric", STRING,
\t\t\t\t"Value", STRING,
\t\t\t\t"Status", STRING,
\t\t\t\t"Notes", STRING,
\t\t\t\t{
\t\t\t\t\t{ "Volume", "Total Records in Raw Dataset", "4,803", "PASS", "Complete TMDB 5000 catalog preserved" },
\t\t\t\t\t{ "Duplicates", "Duplicate Movie IDs", "0", "PASS", "Zero primary key duplicates" },
\t\t\t\t\t{ "Duplicates", "Duplicate Titles", "3", "INFO", "Remakes/distinct releases with unique IDs" },
\t\t\t\t\t{ "Financials", "Missing / Zero Budgets", "1,037", "FLAGGED", "21.59% flagged via is_budget_missing" },
\t\t\t\t\t{ "Financials", "Zero Revenues", "1,427", "FLAGGED", "29.71% flagged via is_revenue_zero" },
\t\t\t\t\t{ "Financials", "Both Budget & Revenue Zero", "890", "FLAGGED", "Preserved; excluded from profit aggregations" },
\t\t\t\t\t{ "Financials", "Valid Financial Records (Profit Calculable)", "3,229", "PASS", "67.23% ready for box-office ROI analysis" },
\t\t\t\t\t{ "Genres", "Multi-Genre Movies (>1 genre)", "3,875", "PASS", "Handled via normalized Movie_Genres bridge table" },
\t\t\t\t\t{ "Genres", "Single Genre Movies", "900", "PASS", "Direct 1:1 genre mapping" },
\t\t\t\t\t{ "Genres", "Zero Genre Movies", "28", "HANDLED", "Classified under 'Uncategorized' genre (ID 0)" },
\t\t\t\t\t{ "Attributes", "Missing / Invalid Runtime (<=0 or NaN)", "37", "HANDLED", "Preserved; median reference=104.0 mins" },
\t\t\t\t\t{ "Attributes", "Missing Release Dates", "1", "RESOLVED", "Imputed validated release date for movie ID 380097" }
\t\t\t\t}
\t\t\t)

\tannotation PBI_Id = 7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d
'''

with open(DQR_TMDL_PATH, "w", encoding="utf-8") as f:
    f.write(dqr_tmdl_content)
print("  Created data_quality_report.tmdl")

# Update model.tmdl to reference data_quality_report
MODEL_TMDL_PATH = os.path.join(SEMANTIC_DIR, "definition", "model.tmdl")
with open(MODEL_TMDL_PATH, "r", encoding="utf-8") as f:
    model_tmdl = f.read()

if "ref table data_quality_report" not in model_tmdl:
    model_tmdl = model_tmdl.strip() + "\nref table data_quality_report\n"
    with open(MODEL_TMDL_PATH, "w", encoding="utf-8") as f:
        f.write(model_tmdl)
    print("  Added ref table data_quality_report to model.tmdl")

# ------------------------------------------------------------------------------
# STEP 2: Update cleaned_movies.tmdl with Commercial Status column & Page 4 measures
# ------------------------------------------------------------------------------
CLEANED_MOVIES_TMDL = os.path.join(TABLES_DIR, "cleaned_movies.tmdl")
with open(CLEANED_MOVIES_TMDL, "r", encoding="utf-8") as f:
    cm_content = f.read()

page_4_measures = """
\tmeasure 'Missing Budget Movies Count' = CALCULATE(COUNTROWS('cleaned_movies'), 'cleaned_movies'[is_budget_missing] = 1)
\t\tformatString: #,##0

\tmeasure 'Missing Budget Pct' = DIVIDE([Missing Budget Movies Count], [Total Movies], 0)
\t\tformatString: 0.0%

\tmeasure 'Zero Revenue Movies Count' = CALCULATE(COUNTROWS('cleaned_movies'), 'cleaned_movies'[is_revenue_zero] = 1)
\t\tformatString: #,##0

\tmeasure 'Zero Revenue Pct' = DIVIDE([Zero Revenue Movies Count], [Total Movies], 0)
\t\tformatString: 0.0%

\tmeasure 'Multi Genre Movies Count' = CALCULATE(COUNTROWS('cleaned_movies'), 'cleaned_movies'[genre_count] > 1)
\t\tformatString: #,##0

\tmeasure 'Multi Genre Pct' = DIVIDE([Multi Genre Movies Count], [Total Movies], 0)
\t\tformatString: 0.0%
"""

commercial_status_col = """
\tcolumn 'Commercial Status' =
\t\t\tSWITCH(
\t\t\t\tTRUE(),
\t\t\t\t'cleaned_movies'[is_profit_calculable] = 1, "Clean Commercial",
\t\t\t\t'cleaned_movies'[is_budget_missing] = 1 && 'cleaned_movies'[is_revenue_zero] = 0, "Missing/Zero Budget Only",
\t\t\t\t'cleaned_movies'[is_budget_missing] = 0 && 'cleaned_movies'[is_revenue_zero] = 1, "Zero Revenue Only",
\t\t\t\t'cleaned_movies'[is_budget_missing] = 1 && 'cleaned_movies'[is_revenue_zero] = 1, "Both Budget and Revenue Invalid",
\t\t\t\t"Unknown"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: e6a7b8c9-d0e1-4f2a-b3c4-d5e6f7a8b9c0
\t\tsummarizeBy: none

\t\tannotation SummarizationSetBy = Automatic
"""

if "'Missing Budget Movies Count'" not in cm_content:
    # Insert measures after the existing Page 3 measures
    target = "measure 'Commercial ROI'"
    idx = cm_content.find(target)
    if idx != -1:
        end_of_block = cm_content.find("\n\n\tcolumn", idx)
        if end_of_block != -1:
            cm_content = cm_content[:end_of_block] + page_4_measures + cm_content[end_of_block:]
        else:
            cm_content += page_4_measures
    print("  Added Page 4 measures to cleaned_movies.tmdl")

if "'Commercial Status'" not in cm_content:
    cm_content += commercial_status_col
    print("  Added 'Commercial Status' calculated column to cleaned_movies.tmdl")

with open(CLEANED_MOVIES_TMDL, "w", encoding="utf-8") as f:
    f.write(cm_content)

# ------------------------------------------------------------------------------
# STEP 3: Create Page 4 definition (page.json)
# ------------------------------------------------------------------------------
print("[2/5] Creating Page 4 definition (page.json)...")

page_json = {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json",
    "name": PAGE_4_ID,
    "displayName": PAGE_4_NAME,
    "displayOption": "FitToPage",
    "height": 1080,
    "width": 1920,
    "objects": {
        "background": [
            {
                "properties": {
                    "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0B0E14'"}}}}},
                    "transparency": {"expr": {"Literal": {"Value": "0D"}}}
                }
            }
        ]
    }
}

with open(os.path.join(PAGE_DIR, "page.json"), "w", encoding="utf-8") as f:
    json.dump(page_json, f, indent=2)
print(f"  Created page.json for {PAGE_4_ID}")

# ------------------------------------------------------------------------------
# STEP 4: Author 14 Visual Containers
# ------------------------------------------------------------------------------
print("[3/5] Authoring Page 4 Visuals...")

schema_vc = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.15.0/schema.json"

def write_visual(v_name, v_data):
    v_dir = os.path.join(VISUALS_DIR, v_name)
    os.makedirs(v_dir, exist_ok=True)
    with open(os.path.join(v_dir, "visual.json"), "w", encoding="utf-8") as vf:
        json.dump(v_data, vf, indent=2)

# 1. Header Textbox (x: 30, y: 20, w: 1860, h: 60)
write_visual("visual_header", {
    "$schema": schema_vc,
    "name": "visual_header",
    "position": {"x": 30, "y": 20, "z": 0, "width": 1860, "height": 60, "tabOrder": 0},
    "visual": {
        "visualType": "textbox",
        "objects": {
            "general": [
                {
                    "properties": {
                        "paragraphs": [
                            {
                                "textRuns": [
                                    {
                                        "value": "CINELYTICS | MOVIE EXPLORER & DATA QUALITY",
                                        "textStyle": {
                                            "fontFamily": "Segoe UI Semibold, sans-serif",
                                            "fontSize": "18pt",
                                            "color": "#F5C518"
                                        }
                                    },
                                    {
                                        "value": "   —   Deep-Dive Movie Analysis, Data Completeness & Commercial Eligibility",
                                        "textStyle": {
                                            "fontFamily": "Segoe UI, sans-serif",
                                            "fontSize": "11pt",
                                            "color": "#A0AEC0"
                                        }
                                    }
                                ]
                            }
                        ]
                    }
                }
            ]
        }
    }
})

# 2. KPI 1: TOTAL MOVIES (x: 30, y: 90, w: 356, h: 75)
write_visual("kpi_total_movies", {
    "$schema": schema_vc,
    "name": "kpi_total_movies",
    "position": {"x": 30, "y": 90, "z": 1, "width": 356, "height": 75, "tabOrder": 1},
    "visual": {
        "visualType": "cardVisual",
        "query": {
            "queryState": {
                "Data": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Movies"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Movies",
                            "nativeQueryRef": "Total Movies"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Total Movies Catalog'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'4,803 Movies (100% Ingested)'"}}}}}]
        }
    }
})

# 3. KPI 2: MISSING BUDGET (x: 406, y: 90, w: 356, h: 75)
write_visual("kpi_missing_budget", {
    "$schema": schema_vc,
    "name": "kpi_missing_budget",
    "position": {"x": 406, "y": 90, "z": 2, "width": 356, "height": 75, "tabOrder": 2},
    "visual": {
        "visualType": "cardVisual",
        "query": {
            "queryState": {
                "Data": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Missing Budget Movies Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Missing Budget Movies Count",
                            "nativeQueryRef": "Missing Budget"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Missing / Zero Budget'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'1,037 Movies (21.6% of Catalog)'"}}}}}]
        }
    }
})

# 4. KPI 3: ZERO REVENUE (x: 782, y: 90, w: 356, h: 75)
write_visual("kpi_zero_revenue", {
    "$schema": schema_vc,
    "name": "kpi_zero_revenue",
    "position": {"x": 782, "y": 90, "z": 3, "width": 356, "height": 75, "tabOrder": 3},
    "visual": {
        "visualType": "cardVisual",
        "query": {
            "queryState": {
                "Data": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Zero Revenue Movies Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Zero Revenue Movies Count",
                            "nativeQueryRef": "Zero Revenue"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Zero Box Office Revenue'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'1,427 Movies (29.7% of Catalog)'"}}}}}]
        }
    }
})

# 5. KPI 4: MULTI-GENRE MOVIES (x: 1158, y: 90, w: 356, h: 75)
write_visual("kpi_multi_genre", {
    "$schema": schema_vc,
    "name": "kpi_multi_genre",
    "position": {"x": 1158, "y": 90, "z": 4, "width": 356, "height": 75, "tabOrder": 4},
    "visual": {
        "visualType": "cardVisual",
        "query": {
            "queryState": {
                "Data": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Multi Genre Movies Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Multi Genre Movies Count",
                            "nativeQueryRef": "Multi-Genre Movies"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Multi-Genre Movies (>1)'"}}}}}] ,
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'3,875 Movies (80.7% of Catalog)'"}}}}}]
        }
    }
})

# 6. KPI 5: VALID COMMERCIAL MOVIES (x: 1534, y: 90, w: 356, h: 75)
write_visual("kpi_valid_commercial", {
    "$schema": schema_vc,
    "name": "kpi_valid_commercial",
    "position": {"x": 1534, "y": 90, "z": 5, "width": 356, "height": 75, "tabOrder": 5},
    "visual": {
        "visualType": "cardVisual",
        "query": {
            "queryState": {
                "Data": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Valid Commercial Movies Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Valid Commercial Movies Count",
                            "nativeQueryRef": "Valid Commercial"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Valid Commercial Movies'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'3,229 Movies (67.2% Calculable)'"}}}}}]
        }
    }
})

# 7. Slicer 1: Release Year (x: 30, y: 175, w: 356, h: 75)
write_visual("slicer_release_year", {
    "$schema": schema_vc,
    "name": "slicer_release_year",
    "position": {"x": 30, "y": 175, "z": 6, "width": 356, "height": 75, "tabOrder": 6},
    "visual": {
        "visualType": "slicer",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "release_year"
                                }
                            },
                            "queryRef": "cleaned_movies.release_year",
                            "nativeQueryRef": "Release Year"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Filter by Year'"}}}}}]
        }
    }
})

# 8. Slicer 2: Genre (x: 406, y: 175, w: 356, h: 75)
write_visual("slicer_genre", {
    "$schema": schema_vc,
    "name": "slicer_genre",
    "position": {"x": 406, "y": 175, "z": 7, "width": 356, "height": 75, "tabOrder": 7},
    "visual": {
        "visualType": "slicer",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "genres"}},
                                    "Property": "genre_name"
                                }
                            },
                            "queryRef": "genres.genre_name",
                            "nativeQueryRef": "Genre"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Filter by Genre'"}}}}}]
        }
    }
})

# 9. Slicer 3: TMDB Rating (x: 782, y: 175, w: 356, h: 75)
write_visual("slicer_rating", {
    "$schema": schema_vc,
    "name": "slicer_rating",
    "position": {"x": 782, "y": 175, "z": 8, "width": 356, "height": 75, "tabOrder": 8},
    "visual": {
        "visualType": "slicer",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "vote_average"
                                }
                            },
                            "queryRef": "cleaned_movies.vote_average",
                            "nativeQueryRef": "TMDB Rating"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Filter by Rating'"}}}}}]
        }
    }
})

# 10. Slicer 4: Vote Count (x: 1158, y: 175, w: 356, h: 75)
write_visual("slicer_vote_count", {
    "$schema": schema_vc,
    "name": "slicer_vote_count",
    "position": {"x": 1158, "y": 175, "z": 9, "width": 356, "height": 75, "tabOrder": 9},
    "visual": {
        "visualType": "slicer",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "vote_count"
                                }
                            },
                            "queryRef": "cleaned_movies.vote_count",
                            "nativeQueryRef": "Vote Count"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Filter by Vote Count'"}}}}}]
        }
    }
})

# 11. Slicer 5: Commercial Eligibility (x: 1534, y: 175, w: 356, h: 75)
write_visual("slicer_commercial_status", {
    "$schema": schema_vc,
    "name": "slicer_commercial_status",
    "position": {"x": 1534, "y": 175, "z": 10, "width": 356, "height": 75, "tabOrder": 10},
    "visual": {
        "visualType": "slicer",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Commercial Status"
                                }
                            },
                            "queryRef": "cleaned_movies.Commercial Status",
                            "nativeQueryRef": "Commercial Status"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Filter by Commercial Status'"}}}}}]
        }
    }
})

# 12. Visual 1: COMMERCIAL DATA QUALITY DISTRIBUTION (Donut Chart, x: 30, y: 260, w: 600, h: 340)
write_visual("visual_data_quality_donut", {
    "$schema": schema_vc,
    "name": "visual_data_quality_donut",
    "position": {"x": 30, "y": 260, "z": 11, "width": 600, "height": 340, "tabOrder": 11},
    "visual": {
        "visualType": "donutChart",
        "query": {
            "queryState": {
                "Category": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Commercial Status"
                                }
                            },
                            "queryRef": "cleaned_movies.Commercial Status",
                            "nativeQueryRef": "Category"
                        }
                    ]
                },
                "Y": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Movies"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Movies",
                            "nativeQueryRef": "Movie Count"
                        }
                    ]
                }
            },
            "sortDefinition": {
                "sort": [
                    {
                        "field": {
                            "Measure": {
                                "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                "Property": "Total Movies"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'COMMERCIAL DATA QUALITY DISTRIBUTION'"}}}}}]
        }
    }
})

# 13. Visual 2: DATA QUALITY AUDIT (Table, x: 650, y: 260, w: 1240, h: 340)
write_visual("visual_data_quality_table", {
    "$schema": schema_vc,
    "name": "visual_data_quality_table",
    "position": {"x": 650, "y": 260, "z": 12, "width": 1240, "height": 340, "tabOrder": 12},
    "visual": {
        "visualType": "tableEx",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "data_quality_report"}},
                                    "Property": "Category"
                                }
                            },
                            "queryRef": "data_quality_report.Category",
                            "nativeQueryRef": "Category",
                            "displayName": "Category"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "data_quality_report"}},
                                    "Property": "Metric"
                                }
                            },
                            "queryRef": "data_quality_report.Metric",
                            "nativeQueryRef": "Metric",
                            "displayName": "Audit Metric"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "data_quality_report"}},
                                    "Property": "Value"
                                }
                            },
                            "queryRef": "data_quality_report.Value",
                            "nativeQueryRef": "Value",
                            "displayName": "Value / Count"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "data_quality_report"}},
                                    "Property": "Status"
                                }
                            },
                            "queryRef": "data_quality_report.Status",
                            "nativeQueryRef": "Status",
                            "displayName": "Status"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "data_quality_report"}},
                                    "Property": "Notes"
                                }
                            },
                            "queryRef": "data_quality_report.Notes",
                            "nativeQueryRef": "Notes",
                            "displayName": "Engineering Notes & Resolution"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'DATA QUALITY AUDIT'"}}}}}]
        }
    }
})

# 14. Visual 3: MOVIE DATABASE EXPLORER (Table, x: 30, y: 615, w: 1860, h: 440)
write_visual("visual_movie_explorer_table", {
    "$schema": schema_vc,
    "name": "visual_movie_explorer_table",
    "position": {"x": 30, "y": 615, "z": 13, "width": 1860, "height": 440, "tabOrder": 13},
    "visual": {
        "visualType": "tableEx",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "title"
                                }
                            },
                            "queryRef": "cleaned_movies.title",
                            "nativeQueryRef": "Movie Title",
                            "displayName": "Movie Title"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "release_year"
                                }
                            },
                            "queryRef": "cleaned_movies.release_year",
                            "nativeQueryRef": "Year",
                            "displayName": "Year"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "genre_names"
                                }
                            },
                            "queryRef": "cleaned_movies.genre_names",
                            "nativeQueryRef": "Genres",
                            "displayName": "Genres"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "vote_average"
                                }
                            },
                            "queryRef": "cleaned_movies.vote_average",
                            "nativeQueryRef": "TMDB Rating",
                            "displayName": "TMDB Rating"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "vote_count"
                                }
                            },
                            "queryRef": "cleaned_movies.vote_count",
                            "nativeQueryRef": "Votes",
                            "displayName": "Votes"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "budget"
                                }
                            },
                            "queryRef": "cleaned_movies.budget",
                            "nativeQueryRef": "Budget ($)",
                            "displayName": "Budget ($)"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.revenue",
                            "nativeQueryRef": "Revenue ($)",
                            "displayName": "Revenue ($)"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "profit"
                                }
                            },
                            "queryRef": "cleaned_movies.profit",
                            "nativeQueryRef": "Profit ($)",
                            "displayName": "Profit ($)"
                        },
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "roi_percentage"
                                }
                            },
                            "queryRef": "cleaned_movies.roi_percentage",
                            "nativeQueryRef": "ROI (%)",
                            "displayName": "ROI (%)"
                        }
                    ]
                }
            },
            "sortDefinition": {
                "sort": [
                    {
                        "field": {
                            "Column": {
                                "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                "Property": "vote_count"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'MOVIE DATABASE EXPLORER'"}}}}}]
        }
    }
})

print("  Successfully authored all 14 visuals for Page 4!")

# ------------------------------------------------------------------------------
# STEP 5: Register Page 4 in pages.json
# ------------------------------------------------------------------------------
print("[4/5] Updating pages.json with Page 4 in pageOrder...")

PAGES_JSON_PATH = os.path.join(REPORT_DIR, "definition", "pages", "pages.json")
with open(PAGES_JSON_PATH, "r", encoding="utf-8") as f:
    pages_meta = json.load(f)

if PAGE_4_ID not in pages_meta.get("pageOrder", []):
    pages_meta["pageOrder"].append(PAGE_4_ID)
    with open(PAGES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(pages_meta, f, indent=2)
    print(f"  Appended {PAGE_4_ID} to pageOrder: {pages_meta['pageOrder']}")
else:
    print(f"  Page 4 already present in pages.json")

print("[5/5] Page 4 Authoring Complete!")
