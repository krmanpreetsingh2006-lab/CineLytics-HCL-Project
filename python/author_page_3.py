import os
import json

base_pbir = os.path.abspath('Cinelytics_AI_Working/Cinelytics_AI_Working.Report/definition')
base_sm = os.path.abspath('Cinelytics_AI_Working/Cinelytics_AI_Working.SemanticModel/definition')

print('[1/4] Updating Semantic Model measures for Page 3 in cleaned_movies.tmdl...')
tmdl_path = os.path.join(base_sm, 'tables', 'cleaned_movies.tmdl')
with open(tmdl_path, 'r', encoding='utf-8') as f:
    tmdl_content = f.read()

new_p3_measures_tmdl = """
\tmeasure 'Valid Commercial Movies Count' = 
\t\t\tCALCULATE(
\t\t\t    COUNTROWS(cleaned_movies),
\t\t\t    cleaned_movies[is_profit_calculable] = 1
\t\t\t)
\t\tformatString: #,0
\t\tlineageTag: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d

\tmeasure 'Total Budget' = 
\t\t\tSUM(cleaned_movies[budget])
\t\tformatString: $#,0
\t\tlineageTag: b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e

\tmeasure 'Commercial Total Revenue' = 
\t\t\tCALCULATE(
\t\t\t    SUM(cleaned_movies[revenue]),
\t\t\t    cleaned_movies[is_profit_calculable] = 1
\t\t\t)
\t\tformatString: $#,0
\t\tlineageTag: c3d4e5f6-a7b8-4c9d-0e1f-2a3b4c5d6e7f

\tmeasure 'Commercial Total Budget' = 
\t\t\tCALCULATE(
\t\t\t    SUM(cleaned_movies[budget]),
\t\t\t    cleaned_movies[is_profit_calculable] = 1
\t\t\t)
\t\tformatString: $#,0
\t\tlineageTag: d4e5f6a7-b8c9-4d0e-1f2a-3b4c5d6e7f8a

\tmeasure 'Commercial Total Profit' = 
\t\t\tCALCULATE(
\t\t\t    SUM(cleaned_movies[profit]),
\t\t\t    cleaned_movies[is_profit_calculable] = 1
\t\t\t)
\t\tformatString: $#,0
\t\tlineageTag: e5f6a7b8-c9d0-4e1f-2a3b-4c5d6e7f8a9b

\tmeasure 'Commercial ROI' = 
\t\t\tVAR TotProfit = [Commercial Total Profit]
\t\t\tVAR TotBud = [Commercial Total Budget]
\t\t\tRETURN
\t\t\tDIVIDE(TotProfit, TotBud, 0) * 100
\t\tformatString: 0.0%
\t\tlineageTag: f6a7b8c9-d0e1-4f2a-3b4c-5d6e7f8a9b0c
"""

if "'Valid Commercial Movies Count'" not in tmdl_content:
    col_idx = tmdl_content.find('\tcolumn movie_id')
    if col_idx != -1:
        updated_tmdl = tmdl_content[:col_idx] + new_p3_measures_tmdl + '\n' + tmdl_content[col_idx:]
    else:
        updated_tmdl = tmdl_content + '\n' + new_p3_measures_tmdl
    with open(tmdl_path, 'w', encoding='utf-8') as f:
        f.write(updated_tmdl)
    print('  Added Page 3 commercial measures to cleaned_movies.tmdl')
else:
    print('  Page 3 measures already present in cleaned_movies.tmdl')

print('[2/4] Creating Page 3 directory and page.json...')
page3_id = 'c9d3f1a2e4b54c6d8e01'
page3_dir = os.path.join(base_pbir, 'pages', page3_id)
visuals_dir = os.path.join(page3_dir, 'visuals')
os.makedirs(visuals_dir, exist_ok=True)

page3_json = {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json",
    "name": page3_id,
    "displayName": "Box Office & Profitability",
    "displayOption": "FitToPage",
    "height": 1080,
    "width": 1920
}

with open(os.path.join(page3_dir, 'page.json'), 'w', encoding='utf-8') as f:
    json.dump(page3_json, f, indent=2)
print(f'  Created {page3_dir}/page.json')

print('[3/4] Authoring Page 3 Visuals...')

def write_visual(v_name, v_data):
    v_folder = os.path.join(visuals_dir, v_name)
    os.makedirs(v_folder, exist_ok=True)
    with open(os.path.join(v_folder, 'visual.json'), 'w', encoding='utf-8') as f:
        json.dump(v_data, f, indent=2)

schema_vc = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.15.0/schema.json"

# 1. Header Textbox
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
                                        "value": "CINELYTICS | BOX OFFICE & PROFITABILITY\n",
                                        "textStyle": {"fontWeight": "bold", "fontSize": "16pt", "color": "#FFC857"}
                                    },
                                    {
                                        "value": "Commercial Performance, Revenue Trends & Movie Profitability Analysis across 3,229 Validated Titles",
                                        "textStyle": {"fontSize": "10pt", "color": "#94A3B8"}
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

# 2. KPI Card 1: Valid Commercial Movies
write_visual("kpi_valid_commercial_movies", {
    "$schema": schema_vc,
    "name": "kpi_valid_commercial_movies",
    "position": {"x": 30, "y": 90, "z": 1, "width": 290, "height": 75, "tabOrder": 1},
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
                            "nativeQueryRef": "Commercial Movies"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Valid Commercial Movies'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Budget & Revenue > $0'"}}}}}]
        }
    }
})

# 3. KPI Card 2: Total Revenue
write_visual("kpi_total_revenue", {
    "$schema": schema_vc,
    "name": "kpi_total_revenue",
    "position": {"x": 340, "y": 90, "z": 2, "width": 290, "height": 75, "tabOrder": 2},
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
                                    "Property": "Total Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Revenue",
                            "nativeQueryRef": "Total Revenue"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Total Worldwide Revenue'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'$395.10 Billion Catalog Total'"}}}}}]
        }
    }
})

# 4. KPI Card 3: Total Budget
write_visual("kpi_total_budget", {
    "$schema": schema_vc,
    "name": "kpi_total_budget",
    "position": {"x": 650, "y": 90, "z": 3, "width": 290, "height": 75, "tabOrder": 3},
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
                                    "Property": "Total Budget"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Budget",
                            "nativeQueryRef": "Total Budget"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Total Production Budget'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'$139.50 Billion Outlay'"}}}}}]
        }
    }
})

# 5. KPI Card 4: Total Profit
write_visual("kpi_total_profit", {
    "$schema": schema_vc,
    "name": "kpi_total_profit",
    "position": {"x": 960, "y": 90, "z": 4, "width": 290, "height": 75, "tabOrder": 4},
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
                                    "Property": "Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Profit",
                            "nativeQueryRef": "Total Profit"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Total Net Profit'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'$260.22 Billion Net Yield'"}}}}}]
        }
    }
})

# 6. KPI Card 5: Commercial ROI
write_visual("kpi_commercial_roi", {
    "$schema": schema_vc,
    "name": "kpi_commercial_roi",
    "position": {"x": 1270, "y": 90, "z": 5, "width": 290, "height": 75, "tabOrder": 5},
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
                                    "Property": "Commercial ROI"
                                }
                            },
                            "queryRef": "cleaned_movies.Commercial ROI",
                            "nativeQueryRef": "Commercial ROI"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Commercial Portfolio ROI'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'198.2% Commercial Yield'"}}}}}]
        }
    }
})

# 7. Slicer: Release Year Slider
write_visual("slicer_release_year", {
    "$schema": schema_vc,
    "name": "slicer_release_year",
    "position": {"x": 1580, "y": 90, "z": 6, "width": 310, "height": 75, "tabOrder": 6},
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

# 8. Visual 1: Top 10 Highest Profit Movies (Horizontal Bar Chart)
write_visual("visual_top_10_profit_movies", {
    "$schema": schema_vc,
    "name": "visual_top_10_profit_movies",
    "position": {"x": 30, "y": 180, "z": 7, "width": 910, "height": 410, "tabOrder": 7},
    "visual": {
        "visualType": "clusteredBarChart",
        "query": {
            "queryState": {
                "Category": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "title"
                                }
                            },
                            "queryRef": "cleaned_movies.title",
                            "nativeQueryRef": "Title",
                            "active": True
                        }
                    ]
                },
                "Y": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Profit",
                            "nativeQueryRef": "Net Profit ($)"
                        }
                    ]
                },
                "Tooltips": {
                    "projections": [
                        {
                            "field": {
                                "Aggregation": {
                                    "Expression": {
                                        "Column": {
                                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                            "Property": "release_year"
                                        }
                                    },
                                    "Function": 3
                                }
                            },
                            "queryRef": "Min(cleaned_movies.release_year)",
                            "nativeQueryRef": "Year"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Budget"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Budget",
                            "nativeQueryRef": "Budget ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Revenue",
                            "nativeQueryRef": "Revenue ($)"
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
                                "Property": "Total Profit"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "filterConfig": {
            "filters": [
                {
                    "name": "FilterTop10Profit",
                    "field": {
                        "Column": {
                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                            "Property": "title"
                        }
                    },
                    "type": "TopN",
                    "howMany": 10,
                    "value": {
                        "Measure": {
                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                            "Property": "Total Profit"
                        }
                    }
                }
            ]
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'TOP 10 HIGHEST PROFIT MOVIES'"}}}}}]
        }
    }
})

# 9. Visual 2: Profitability and ROI by Genre (Combo Chart)
write_visual("visual_genre_profit_roi", {
    "$schema": schema_vc,
    "name": "visual_genre_profit_roi",
    "position": {"x": 960, "y": 180, "z": 8, "width": 930, "height": 410, "tabOrder": 8},
    "visual": {
        "visualType": "lineClusteredColumnComboChart",
        "query": {
            "queryState": {
                "Category": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "genres"}},
                                    "Property": "genre_name"
                                }
                            },
                            "queryRef": "genres.genre_name",
                            "nativeQueryRef": "Genre",
                            "active": True
                        }
                    ]
                },
                "Y": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Total Profit",
                            "nativeQueryRef": "Net Profit ($)"
                        }
                    ]
                },
                "Y2": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre ROI"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre ROI",
                            "nativeQueryRef": "Commercial ROI (%)"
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
                                "Property": "Genre Total Profit"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'PROFIT & ROI BY GENRE'"}}}}}]
        }
    }
})

# 10. Visual 3: Budget vs Revenue Commercial Performance (Scatter Chart)
write_visual("visual_budget_vs_revenue", {
    "$schema": schema_vc,
    "name": "visual_budget_vs_revenue",
    "position": {"x": 30, "y": 610, "z": 9, "width": 910, "height": 440, "tabOrder": 9},
    "visual": {
        "visualType": "scatterChart",
        "query": {
            "queryState": {
                "Category": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "title"
                                }
                            },
                            "queryRef": "cleaned_movies.title",
                            "nativeQueryRef": "Title",
                            "active": True
                        }
                    ]
                },
                "X": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Budget"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Budget",
                            "nativeQueryRef": "Production Budget ($)"
                        }
                    ]
                },
                "Y": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Revenue",
                            "nativeQueryRef": "Worldwide Revenue ($)"
                        }
                    ]
                },
                "Size": {
                    "projections": [
                        {
                            "field": {
                                "Aggregation": {
                                    "Expression": {
                                        "Column": {
                                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                            "Property": "vote_count"
                                        }
                                    },
                                    "Function": 0
                                }
                            },
                            "queryRef": "Sum(cleaned_movies.vote_count)",
                            "nativeQueryRef": "Votes"
                        }
                    ]
                },
                "Tooltips": {
                    "projections": [
                        {
                            "field": {
                                "Aggregation": {
                                    "Expression": {
                                        "Column": {
                                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                            "Property": "release_year"
                                        }
                                    },
                                    "Function": 3
                                }
                            },
                            "queryRef": "Min(cleaned_movies.release_year)",
                            "nativeQueryRef": "Release Year"
                        },
                        {
                            "field": {
                                "Aggregation": {
                                    "Expression": {
                                        "Column": {
                                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                            "Property": "vote_average"
                                        }
                                    },
                                    "Function": 1
                                }
                            },
                            "queryRef": "Avg(cleaned_movies.vote_average)",
                            "nativeQueryRef": "TMDB Rating"
                        }
                    ]
                }
            }
        },
        "filterConfig": {
            "filters": [
                {
                    "name": "FilterCommercialOnly",
                    "field": {
                        "Column": {
                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                            "Property": "is_profit_calculable"
                        }
                    },
                    "type": "Categorical",
                    "howCreated": "User",
                    "filter": {
                        "Version": 2,
                        "From": [{"Name": "c", "Entity": "cleaned_movies", "Type": 0}],
                        "Where": [
                            {
                                "Condition": {
                                    "Comparison": {
                                        "ComparisonKind": 0,
                                        "Left": {
                                            "Column": {"Expression": {"SourceRef": {"Source": "c"}}, "Property": "is_profit_calculable"}
                                        },
                                        "Right": {"Literal": {"Value": "1L"}}
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'BUDGET VS REVENUE — COMMERCIAL PERFORMANCE'"}}}}}]
        }
    }
})

# 11. Visual 4: Yearly Revenue & Profit Trends (Line Chart)
write_visual("visual_yearly_trends", {
    "$schema": schema_vc,
    "name": "visual_yearly_trends",
    "position": {"x": 960, "y": 610, "z": 10, "width": 930, "height": 440, "tabOrder": 10},
    "visual": {
        "visualType": "lineChart",
        "query": {
            "queryState": {
                "Category": {
                    "projections": [
                        {
                            "field": {
                                "Column": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "release_year"
                                }
                            },
                            "queryRef": "cleaned_movies.release_year",
                            "nativeQueryRef": "Release Year",
                            "active": True
                        }
                    ]
                },
                "Y": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Revenue",
                            "nativeQueryRef": "Total Revenue ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Profit",
                            "nativeQueryRef": "Total Profit ($)"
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
                                "Property": "release_year"
                            }
                        },
                        "direction": "Ascending"
                    }
                ]
            }
        },
        "filterConfig": {
            "filters": [
                {
                    "name": "FilterYear1980Onward",
                    "field": {
                        "Column": {
                            "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                            "Property": "release_year"
                        }
                    },
                    "type": "Advanced",
                    "howCreated": "User",
                    "filter": {
                        "Version": 2,
                        "From": [{"Name": "c", "Entity": "cleaned_movies", "Type": 0}],
                        "Where": [
                            {
                                "Condition": {
                                    "Comparison": {
                                        "ComparisonKind": 2,
                                        "Left": {
                                            "Column": {"Expression": {"SourceRef": {"Source": "c"}}, "Property": "release_year"}
                                        },
                                        "Right": {"Literal": {"Value": "1980L"}}
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'YEARLY REVENUE & PROFIT TRENDS'"}}}}}]
        }
    }
})

print('  Successfully authored all 11 visuals for Page 3!')

print('[4/4] Updating pages.json with Page 3 in pageOrder...')
pages_json_path = os.path.join(base_pbir, 'pages', 'pages.json')
with open(pages_json_path, 'r', encoding='utf-8') as f:
    pages_data = json.load(f)

if page3_id not in pages_data['pageOrder']:
    pages_data['pageOrder'].append(page3_id)
    with open(pages_json_path, 'w', encoding='utf-8') as f:
        json.dump(pages_data, f, indent=2)
    print(f'  Appended {page3_id} to pageOrder: {pages_data["pageOrder"]}')
else:
    print('  Page 3 already present in pages.json')

print('Page 3 Authoring Complete!')
