import json
import os

WORKSPACE = r"C:\Users\krman\OneDrive\Desktop\CineLytics"
PAGE_3_VISUALS = os.path.join(
    WORKSPACE,
    r"Cinelytics_AI_Working\Cinelytics_AI_Working.Report\definition\pages\c9d3f1a2e4b54c6d8e01\visuals"
)

schema_vc = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.15.0/schema.json"

# ==============================================================================
# 1. Correct visual_top_10_profit_movies
# ==============================================================================
top_10_path = os.path.join(PAGE_3_VISUALS, "visual_top_10_profit_movies", "visual.json")
with open(top_10_path, "r", encoding="utf-8") as f:
    top_10_data = json.load(f)

# Official TopN filter definition
top_10_filter = {
    "name": "FilterTop10Profit",
    "field": {
        "Column": {
            "Expression": {
                "SourceRef": {
                    "Entity": "cleaned_movies"
                }
            },
            "Property": "title"
        }
    },
    "type": "TopN",
    "filter": {
        "Version": 2,
        "From": [
            {
                "Name": "subquery",
                "Expression": {
                    "Subquery": {
                        "Query": {
                            "Version": 2,
                            "From": [
                                {
                                    "Name": "c",
                                    "Entity": "cleaned_movies",
                                    "Type": 0
                                }
                            ],
                            "Select": [
                                {
                                    "Column": {
                                        "Expression": {
                                            "SourceRef": {
                                                "Source": "c"
                                            }
                                        },
                                        "Property": "title"
                                    },
                                    "Name": "field"
                                }
                            ],
                            "OrderBy": [
                                {
                                    "Direction": 2,
                                    "Expression": {
                                        "Aggregation": {
                                            "Expression": {
                                                "Column": {
                                                    "Expression": {
                                                        "SourceRef": {
                                                            "Source": "c"
                                                        }
                                                    },
                                                    "Property": "profit"
                                                }
                                            },
                                            "Function": 0
                                        }
                                    }
                                }
                            ],
                            "Top": 10
                        }
                    }
                },
                "Type": 2
            },
            {
                "Name": "c1",
                "Entity": "cleaned_movies",
                "Type": 0
            }
        ],
        "Where": [
            {
                "Condition": {
                    "In": {
                        "Expressions": [
                            {
                                "Column": {
                                    "Expression": {
                                        "SourceRef": {
                                            "Source": "c1"
                                        }
                                    },
                                    "Property": "title"
                                }
                            }
                        ],
                        "Table": {
                            "SourceRef": {
                                "Source": "subquery"
                            }
                        }
                    }
                }
            }
        ]
    },
    "howCreated": "User"
}

top_10_corrected = {
    "$schema": schema_vc,
    "name": top_10_data["name"],
    "position": top_10_data["position"],
    "visual": {
        "visualType": top_10_data["visual"]["visualType"],
        "query": top_10_data["visual"]["query"],
        "visualContainerObjects": {
            "title": [
                {
                    "properties": {
                        "text": {
                            "expr": {
                                "Literal": {
                                    "Value": "'TOP 10 HIGHEST PROFIT MOVIES'"
                                }
                            }
                        }
                    }
                }
            ]
        }
    },
    "filterConfig": {
        "filters": [top_10_filter]
    }
}

with open(top_10_path, "w", encoding="utf-8") as f:
    json.dump(top_10_corrected, f, indent=2)
print("Corrected visual_top_10_profit_movies/visual.json")

# ==============================================================================
# 2. Correct visual_budget_vs_revenue
# ==============================================================================
budget_rev_path = os.path.join(PAGE_3_VISUALS, "visual_budget_vs_revenue", "visual.json")
with open(budget_rev_path, "r", encoding="utf-8") as f:
    budget_rev_data = json.load(f)

commercial_only_filter = {
    "name": "FilterCommercialOnly",
    "field": {
        "Column": {
            "Expression": {
                "SourceRef": {
                    "Entity": "cleaned_movies"
                }
            },
            "Property": "is_profit_calculable"
        }
    },
    "type": "Advanced",
    "howCreated": "User",
    "filter": {
        "Version": 2,
        "From": [
            {
                "Name": "c",
                "Entity": "cleaned_movies",
                "Type": 0
            }
        ],
        "Where": [
            {
                "Condition": {
                    "Comparison": {
                        "ComparisonKind": 0,
                        "Left": {
                            "Column": {
                                "Expression": {
                                    "SourceRef": {
                                        "Source": "c"
                                    }
                                },
                                "Property": "is_profit_calculable"
                            }
                        },
                        "Right": {
                            "Literal": {
                                "Value": "1L"
                            }
                        }
                    }
                }
            }
        ]
    }
}

budget_rev_corrected = {
    "$schema": schema_vc,
    "name": budget_rev_data["name"],
    "position": budget_rev_data["position"],
    "visual": {
        "visualType": budget_rev_data["visual"]["visualType"],
        "query": budget_rev_data["visual"]["query"],
        "visualContainerObjects": {
            "title": [
                {
                    "properties": {
                        "text": {
                            "expr": {
                                "Literal": {
                                    "Value": "'BUDGET VS REVENUE — COMMERCIAL PERFORMANCE'"
                                }
                            }
                        }
                    }
                }
            ]
        }
    },
    "filterConfig": {
        "filters": [commercial_only_filter]
    }
}

with open(budget_rev_path, "w", encoding="utf-8") as f:
    json.dump(budget_rev_corrected, f, indent=2)
print("Corrected visual_budget_vs_revenue/visual.json")

# ==============================================================================
# 3. Correct visual_yearly_trends
# ==============================================================================
yearly_path = os.path.join(PAGE_3_VISUALS, "visual_yearly_trends", "visual.json")
with open(yearly_path, "r", encoding="utf-8") as f:
    yearly_data = json.load(f)

year_1980_filter = {
    "name": "FilterYear1980Onward",
    "field": {
        "Column": {
            "Expression": {
                "SourceRef": {
                    "Entity": "cleaned_movies"
                }
            },
            "Property": "release_year"
        }
    },
    "type": "Advanced",
    "howCreated": "User",
    "filter": {
        "Version": 2,
        "From": [
            {
                "Name": "c",
                "Entity": "cleaned_movies",
                "Type": 0
            }
        ],
        "Where": [
            {
                "Condition": {
                    "Comparison": {
                        "ComparisonKind": 2,
                        "Left": {
                            "Column": {
                                "Expression": {
                                    "SourceRef": {
                                        "Source": "c"
                                    }
                                },
                                "Property": "release_year"
                            }
                        },
                        "Right": {
                            "Literal": {
                                "Value": "1980L"
                            }
                        }
                    }
                }
            }
        ]
    }
}

yearly_corrected = {
    "$schema": schema_vc,
    "name": yearly_data["name"],
    "position": yearly_data["position"],
    "visual": {
        "visualType": yearly_data["visual"]["visualType"],
        "query": yearly_data["visual"]["query"],
        "visualContainerObjects": {
            "title": [
                {
                    "properties": {
                        "text": {
                            "expr": {
                                "Literal": {
                                    "Value": "'YEARLY REVENUE & PROFIT TRENDS'"
                                }
                            }
                        }
                    }
                }
            ]
        }
    },
    "filterConfig": {
        "filters": [year_1980_filter]
    }
}

with open(yearly_path, "w", encoding="utf-8") as f:
    json.dump(yearly_corrected, f, indent=2)
print("Corrected visual_yearly_trends/visual.json")

print("All 3 visual.json files successfully corrected!")
