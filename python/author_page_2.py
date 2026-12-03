import os
import json
import uuid

base_pbir = os.path.abspath('Cinelytics_AI_Working/Cinelytics_AI_Working.Report/definition')
base_sm = os.path.abspath('Cinelytics_AI_Working/Cinelytics_AI_Working.SemanticModel/definition')

print('[1/5] Updating Semantic Model measures in cleaned_movies.tmdl...')
tmdl_path = os.path.join(base_sm, 'tables', 'cleaned_movies.tmdl')
with open(tmdl_path, 'r', encoding='utf-8') as f:
    tmdl_content = f.read()

new_measures_tmdl = """
\tmeasure 'Total Genres' = DISTINCTCOUNT(genres[genre_name])
\t\tformatString: 0
\t\tlineageTag: b01a8f9c-7b44-4822-a982-cb8a9926d701

\tmeasure 'Genre Movie Count' = 
\t\t\tCALCULATE(
\t\t\t    DISTINCTCOUNT(movie_genres[movie_id]),
\t\t\t    TREATAS(
\t\t\t        VALUES(genres[genre_id]),
\t\t\t        movie_genres[genre_id]
\t\t\t    )
\t\t\t)
\t\tformatString: #,0
\t\tlineageTag: c12b9e0d-8c55-4933-ba93-dc9b0037e802

\tmeasure 'Genre Total Budget' = 
\t\t\tCALCULATE(
\t\t\t    SUM(cleaned_movies[budget]),
\t\t\t    TREATAS(
\t\t\t        VALUES(movie_genres[movie_id]),
\t\t\t        cleaned_movies[movie_id]
\t\t\t    )
\t\t\t)
\t\tformatString: $#,0
\t\tlineageTag: d23c0f1e-9d66-4a44-cb04-ed0c1148f903

\tmeasure 'Genre Total Profit' = 
\t\t\tCALCULATE(
\t\t\t    SUM(cleaned_movies[profit]),
\t\t\t    TREATAS(
\t\t\t        VALUES(movie_genres[movie_id]),
\t\t\t        cleaned_movies[movie_id]
\t\t\t    )
\t\t\t)
\t\tformatString: $#,0
\t\tlineageTag: e34d1a2f-0e77-4b55-dc15-fe1d2259a014

\tmeasure 'Genre ROI' = 
\t\t\tVAR Rev = [Genre Revenue]
\t\t\tVAR Bud = [Genre Total Budget]
\t\t\tRETURN
\t\t\tDIVIDE(Rev - Bud, Bud, 0) * 100
\t\tformatString: 0.0%
\t\tlineageTag: f45e2b3a-1f88-4c66-ed26-af2e336ab125
"""

if "'Total Genres'" not in tmdl_content:
    # Insert before the first column
    col_idx = tmdl_content.find('\tcolumn movie_id')
    if col_idx != -1:
        updated_tmdl = tmdl_content[:col_idx] + new_measures_tmdl + '\n' + tmdl_content[col_idx:]
    else:
        updated_tmdl = tmdl_content + '\n' + new_measures_tmdl
    with open(tmdl_path, 'w', encoding='utf-8') as f:
        f.write(updated_tmdl)
    print('  Added 5 genre measures to cleaned_movies.tmdl')
else:
    print('  Genre measures already present in cleaned_movies.tmdl')

print('[2/5] Creating Page 2 directory and page.json...')
page2_id = 'b8a2e5d9c3f14a7e9124'
page2_dir = os.path.join(base_pbir, 'pages', page2_id)
visuals_dir = os.path.join(page2_dir, 'visuals')
os.makedirs(visuals_dir, exist_ok=True)

page2_json = {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json",
    "name": page2_id,
    "displayName": "Genre Intelligence",
    "displayOption": "FitToPage",
    "height": 1080,
    "width": 1920
}

with open(os.path.join(page2_dir, 'page.json'), 'w', encoding='utf-8') as f:
    json.dump(page2_json, f, indent=2)
print(f'  Created {page2_dir}/page.json')

print('[3/5] Authoring Page 2 Visuals...')

# Helper to write a visual
def write_visual(v_name, v_data):
    v_folder = os.path.join(visuals_dir, v_name)
    os.makedirs(v_folder, exist_ok=True)
    with open(os.path.join(v_folder, 'visual.json'), 'w', encoding='utf-8') as f:
        json.dump(v_data, f, indent=2)

schema_vc = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.15.0/schema.json"

# 1. Page Header Textbox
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
                                        "value": "CINELYTICS | GENRE INTELLIGENCE\n",
                                        "textStyle": {"fontWeight": "bold", "fontSize": "16pt", "color": "#FFC857"}
                                    },
                                    {
                                        "value": "Genre Performance, Audience Reception & Commercial Benchmarking across 21 Distinct Genres",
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

# 2. KPI Card: Total Genres
write_visual("kpi_total_genres", {
    "$schema": schema_vc,
    "name": "kpi_total_genres",
    "position": {"x": 30, "y": 90, "z": 1, "width": 350, "height": 75, "tabOrder": 1},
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
                                    "Property": "Total Genres"
                                }
                            },
                            "queryRef": "cleaned_movies.Total Genres",
                            "nativeQueryRef": "Total Genres"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Total Classified Genres'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'21 Distinct Categories'"}}}}}]
        }
    }
})

# 3. KPI Card: Highest Revenue Genre
write_visual("kpi_highest_rev_genre", {
    "$schema": schema_vc,
    "name": "kpi_highest_rev_genre",
    "position": {"x": 400, "y": 90, "z": 2, "width": 350, "height": 75, "tabOrder": 2},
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
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Top Box Office Revenue Genre'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Adventure ($164.84B)'"}}}}}]
        }
    }
})

# 4. KPI Card: Highest Movie Count Genre
write_visual("kpi_highest_volume_genre", {
    "$schema": schema_vc,
    "name": "kpi_highest_volume_genre",
    "position": {"x": 770, "y": 90, "z": 3, "width": 350, "height": 75, "tabOrder": 3},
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
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Highest Movie Catalog Volume'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Drama (2,297 Titles)'"}}}}}]
        }
    }
})

# 5. KPI Card: Highest Rated Major Genre
write_visual("kpi_highest_rated_genre", {
    "$schema": schema_vc,
    "name": "kpi_highest_rated_genre",
    "position": {"x": 1140, "y": 90, "z": 4, "width": 350, "height": 75, "tabOrder": 4},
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
                                    "Property": "Average TMDB Rating"
                                }
                            },
                            "queryRef": "cleaned_movies.Average TMDB Rating",
                            "nativeQueryRef": "Average TMDB Rating"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Top Rated Major Genre (N>500)'"}}}}}],
            "subTitle": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Drama (6.39 / 10)'"}}}}}]
        }
    }
})

# 6. Slicer: Searchable Genre Dropdown
write_visual("slicer_genre", {
    "$schema": schema_vc,
    "name": "slicer_genre",
    "position": {"x": 1510, "y": 90, "z": 5, "width": 380, "height": 75, "tabOrder": 5},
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
                            "nativeQueryRef": "Genre Name"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Select Genre Filter'"}}}}}]
        }
    }
})

# 7. Visual 1: Movie Count by Genre (Horizontal Bar Chart)
write_visual("visual_movie_count_by_genre", {
    "$schema": schema_vc,
    "name": "visual_movie_count_by_genre",
    "position": {"x": 30, "y": 180, "z": 6, "width": 600, "height": 410, "tabOrder": 6},
    "visual": {
        "visualType": "clusteredBarChart",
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
                                    "Property": "Genre Movie Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Movie Count",
                            "nativeQueryRef": "Film Count"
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
                                "Property": "Genre Movie Count"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Movie Count by Genre (Multi-Genre Normalized)'"}}}}}]
        }
    }
})

# 8. Visual 2: Revenue and Profit by Genre (Comparison Chart)
write_visual("visual_revenue_profit_by_genre", {
    "$schema": schema_vc,
    "name": "visual_revenue_profit_by_genre",
    "position": {"x": 650, "y": 180, "z": 7, "width": 650, "height": 410, "tabOrder": 7},
    "visual": {
        "visualType": "clusteredBarChart",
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
                                    "Property": "Genre Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Revenue",
                            "nativeQueryRef": "Revenue ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Total Profit",
                            "nativeQueryRef": "Profit ($)"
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
                                "Property": "Genre Revenue"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Worldwide Revenue & Net Profit by Genre ($)'"}}}}}]
        }
    }
})

# 9. Visual 3: Average TMDB Rating by Genre (Bar Chart)
write_visual("visual_avg_rating_by_genre", {
    "$schema": schema_vc,
    "name": "visual_avg_rating_by_genre",
    "position": {"x": 1320, "y": 180, "z": 8, "width": 570, "height": 410, "tabOrder": 8},
    "visual": {
        "visualType": "clusteredBarChart",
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
                                    "Property": "Genre Average Rating"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Average Rating",
                            "nativeQueryRef": "Average TMDB Rating"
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
                                "Property": "Genre Average Rating"
                            }
                        },
                        "direction": "Descending"
                    }
                ]
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Average TMDB Community Rating by Genre (0-10)'"}}}}}]
        }
    }
})

# 10. Visual 4: Genre Performance Benchmarking Table (TableEx)
write_visual("visual_genre_performance_table", {
    "$schema": schema_vc,
    "name": "visual_genre_performance_table",
    "position": {"x": 30, "y": 610, "z": 9, "width": 1860, "height": 440, "tabOrder": 9},
    "visual": {
        "visualType": "tableEx",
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
                            "nativeQueryRef": "Genre",
                            "displayName": "Genre"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Movie Count"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Movie Count",
                            "nativeQueryRef": "Movie Count",
                            "displayName": "Movie Count"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Average Rating"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Average Rating",
                            "nativeQueryRef": "TMDB Rating",
                            "displayName": "TMDB Rating"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Revenue"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Revenue",
                            "nativeQueryRef": "Total Revenue",
                            "displayName": "Total Revenue ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Total Budget"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Total Budget",
                            "nativeQueryRef": "Total Budget",
                            "displayName": "Total Budget ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre Total Profit"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre Total Profit",
                            "nativeQueryRef": "Net Profit",
                            "displayName": "Net Profit ($)"
                        },
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {"SourceRef": {"Entity": "cleaned_movies"}},
                                    "Property": "Genre ROI"
                                }
                            },
                            "queryRef": "cleaned_movies.Genre ROI",
                            "nativeQueryRef": "Commercial ROI (%)",
                            "displayName": "Commercial ROI (%)"
                        }
                    ]
                }
            }
        },
        "visualContainerObjects": {
            "title": [{"properties": {"text": {"expr": {"Literal": {"Value": "'Comprehensive Genre Performance Benchmarking Matrix'"}}}}}]
        }
    }
})

print('  Successfully generated all 10 visuals for Page 2!')

print('[4/5] Updating pages.json with page order...')
pages_json_path = os.path.join(base_pbir, 'pages', 'pages.json')
with open(pages_json_path, 'r', encoding='utf-8') as f:
    pages_data = json.load(f)

if page2_id not in pages_data['pageOrder']:
    pages_data['pageOrder'].append(page2_id)
    with open(pages_json_path, 'w', encoding='utf-8') as f:
        json.dump(pages_data, f, indent=2)
    print(f'  Appended {page2_id} to pageOrder: {pages_data["pageOrder"]}')
else:
    print('  Page 2 already present in pages.json')

print('[5/5] Checking schema metadata in .pbip and definition.pbir...')
# Update .pbip schema URL if missing
pbip_path = os.path.abspath('Cinelytics_AI_Working/Cinelytics_AI_Working.pbip')
if os.path.exists(pbip_path):
    with open(pbip_path, 'r', encoding='utf-8') as f:
        pbip_data = json.load(f)
    if '$schema' not in pbip_data:
        pbip_data['$schema'] = "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/pbip/1.0.0/schema.json"
        with open(pbip_path, 'w', encoding='utf-8') as f:
            json.dump(pbip_data, f, indent=2)
        print('  Added $schema to Cinelytics_AI_Working.pbip')

# Update definition.pbir schema URL if missing
pbir_file = os.path.join(base_pbir, '..', 'definition.pbir')
if os.path.exists(pbir_file):
    with open(pbir_file, 'r', encoding='utf-8') as f:
        pbir_data = json.load(f)
    if '$schema' not in pbir_data:
        pbir_data['$schema'] = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pbir/1.0.0/schema.json"
        with open(pbir_file, 'w', encoding='utf-8') as f:
            json.dump(pbir_data, f, indent=2)
        print('  Added $schema to definition.pbir')

print('All authoring steps completed successfully!')
