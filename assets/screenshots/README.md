# Screenshots

This folder contains generated chart outputs from `src/generate_charts.py`.

## How to Generate

```bash
# From the project root:
python src/generate_charts.py
```

## Expected Files

| File | Description |
|---|---|
| `conversion_funnel.png` | Netflix signup-to-active funnel with drop-off rates |
| `rice_scores_chart.png` | Horizontal bar chart of all 8 feature RICE scores |
| `competitor_matrix.png` | Heatmap-style feature comparison across 6 platforms |
| `kpi_dashboard.png` | Key product metrics overview |
| `churn_impact.png` | Revenue impact of churn reduction at various ARPU levels |

## Adding Your Own Screenshots

If you want to add real UI screenshots for the UX analysis section:
1. Take screenshots of specific Netflix UI moments (homepage, search, profile switcher, etc.)
2. Name them descriptively: `homepage_row_overload.png`, `search_keyword_only.png`, etc.
3. Reference them in the relevant section of `reports/netflix_teardown_full.md`

> Note: `*.png` and `*.jpg` are in `.gitignore` by default.
> Remove those lines from `.gitignore` if you want to commit the generated charts.
