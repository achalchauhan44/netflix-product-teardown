"""
generate_charts.py
------------------
Generates all charts and visualizations for the Netflix Product Teardown.
Run this script to produce PNG outputs in assets/screenshots/.

Usage:
    python src/generate_charts.py

Outputs:
    - conversion_funnel.png
    - rice_scores_chart.png
    - competitor_matrix.png
    - kpi_dashboard.png
    - churn_impact.png
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np

# ── Config ──────────────────────────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "screenshots")
DATA_DIR   = os.path.join(os.path.dirname(__file__), "..", "data")

NETFLIX_RED   = "#E50914"
DARK_GRAY     = "#221F1F"
MID_GRAY      = "#555555"
LIGHT_GRAY    = "#F5F5F5"
OFF_WHITE     = "#FAFAFA"

plt.rcParams.update({
    "font.family":      "DejaVu Sans",
    "axes.spines.top":  False,
    "axes.spines.right":False,
    "axes.facecolor":   OFF_WHITE,
    "figure.facecolor": "white",
    "axes.titlesize":   13,
    "axes.titleweight": "bold",
    "axes.titlepad":    14,
    "axes.labelsize":   10,
    "xtick.labelsize":  9,
    "ytick.labelsize":  9,
})

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ── Helper ───────────────────────────────────────────────────────────────────
def save(fig, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  ✓  Saved {filename}")


# ── 1. Conversion Funnel ─────────────────────────────────────────────────────
def plot_conversion_funnel():
    stages = [
        "Landing Page Visits",
        "Signup Started",
        "Plan Selected",
        "Payment Completed",
        "Active at Day 30",
    ]
    values = [100, 38, 28, 22, 16]
    colors = [NETFLIX_RED if i == 0 else f"#{max(0xe5-i*30, 0x55):02x}0914"
              if i < 3 else "#993333" for i in range(len(stages))]
    # simpler gradient
    bar_colors = ["#E50914", "#C8081A", "#A8050F", "#8B0408", "#6B0005"]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(stages[::-1], values[::-1], color=bar_colors[::-1],
                   height=0.55, edgecolor="white", linewidth=1.5)

    # value labels
    for bar, val in zip(bars, values[::-1]):
        ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
                f"{val}%", va="center", fontsize=10, fontweight="bold", color=DARK_GRAY)

    # drop-off annotations
    drop_offs = [None, 62, 26, 21, 27]
    for i, (bar, drop) in enumerate(zip(bars, drop_offs[::-1])):
        if drop:
            ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2 - 0.28,
                    f"−{drop}% drop-off", va="center", fontsize=7.5, color="#999999")

    ax.set_xlim(0, 120)
    ax.set_xlabel("Cumulative % of visitors", labelpad=8)
    ax.set_title("Netflix Signup → Active User Conversion Funnel (Estimated)")
    ax.axvline(x=0, color=DARK_GRAY, linewidth=0.8)
    ax.tick_params(axis="y", length=0)
    ax.set_facecolor(OFF_WHITE)

    fig.text(0.92, 0.02, "Source: Industry estimates & analyst benchmarks",
             ha="right", fontsize=7, color="#AAAAAA")
    save(fig, "conversion_funnel.png")


# ── 2. RICE Scores Chart ──────────────────────────────────────────────────────
def plot_rice_scores():
    df = pd.read_csv(os.path.join(DATA_DIR, "rice_scores.csv"))
    df = df.sort_values("rice_score", ascending=True)

    priority_colors = {
        "P0": NETFLIX_RED,
        "P1": "#FF6B6B",
        "P2": "#FFAA5C",
        "P3": "#BBBBBB",
    }
    bar_colors = [priority_colors[p] for p in df["priority"]]

    fig, ax = plt.subplots(figsize=(10, 5.5))
    bars = ax.barh(df["feature"], df["rice_score"], color=bar_colors,
                   height=0.6, edgecolor="white", linewidth=1.2)

    for bar, score in zip(bars, df["rice_score"]):
        ax.text(bar.get_width() + 1000, bar.get_y() + bar.get_height() / 2,
                f"{score:,}", va="center", fontsize=9, fontweight="bold", color=DARK_GRAY)

    ax.set_xlabel("RICE Score  (Reach × Impact × Confidence / Effort)", labelpad=8)
    ax.set_title("Feature Prioritization — RICE Scores")
    ax.set_xlim(0, 185000)

    # legend
    legend_patches = [mpatches.Patch(color=c, label=f"{p} — {lbl}") for (p, c), lbl in zip(
        priority_colors.items(),
        ["Must Have", "Should Have", "Could Have", "Won't Have Now"]
    )]
    ax.legend(handles=legend_patches, loc="lower right", fontsize=8,
              framealpha=0.9, edgecolor="#DDDDDD")

    ax.tick_params(axis="y", length=0)
    save(fig, "rice_scores_chart.png")


# ── 3. Competitor Matrix Heatmap ─────────────────────────────────────────────
def plot_competitor_matrix():
    df = pd.read_csv(os.path.join(DATA_DIR, "competitor_comparison.csv"), index_col=0)

    # Friendly labels
    row_labels = {
        "original_content_quality":  "Original Content",
        "live_tv":                   "Live TV",
        "sports_content":            "Sports",
        "offline_downloads":         "Offline Downloads",
        "recommendation_quality":    "Recommendation Quality",
        "max_simultaneous_screens":  "Max Screens",
        "ad_supported_tier":         "Ad-Supported Tier",
        "library_breadth":           "Library Breadth",
        "mobile_app_quality":        "Mobile App Quality",
        "smart_tv_experience":       "Smart TV Experience",
        "international_content":     "International Content",
        "gaming_content":            "Gaming Content",
        "user_interface_score":      "UI / UX Score",
        "parental_controls":         "Parental Controls",
    }
    col_labels = {
        "netflix":       "Netflix",
        "disney_plus":   "Disney+",
        "prime_video":   "Prime Video",
        "hbo_max":       "HBO Max",
        "hulu":          "Hulu",
        "youtube":       "YouTube",
    }

    df = df.rename(index=row_labels, columns=col_labels)

    fig, ax = plt.subplots(figsize=(10, 7))
    cmap = sns.light_palette(NETFLIX_RED, as_cmap=True)
    sns.heatmap(df, annot=True, fmt=".0f", cmap=cmap, linewidths=0.5,
                linecolor="white", ax=ax, cbar_kws={"shrink": 0.6},
                annot_kws={"size": 9})

    ax.set_title("Competitive Feature Comparison Matrix\n(Score 0–5; higher = stronger)", pad=14)
    ax.tick_params(axis="x", length=0, labelsize=9)
    ax.tick_params(axis="y", length=0, labelsize=8.5, rotation=0)
    ax.set_facecolor("white")

    save(fig, "competitor_matrix.png")


# ── 4. KPI Dashboard ─────────────────────────────────────────────────────────
def plot_kpi_dashboard():
    kpis = [
        ("~270M",  "Subscribers"),
        ("~$38.9B","Annual Revenue"),
        ("~$13",   "ARPU / Month"),
        ("~2–3%",  "Monthly Churn"),
        ("18 min", "Avg Time-to-Play"),
        ("~55%",   "Search Success Rate"),
        ("~80%",   "Rec CTR"),
        ("~78%",   "Day-30 Retention"),
    ]

    fig, axes = plt.subplots(2, 4, figsize=(12, 5))
    fig.suptitle("Netflix — Key Product Metrics (Estimated, 2024)",
                 fontsize=14, fontweight="bold", y=1.01, color=DARK_GRAY)

    target_colors = [NETFLIX_RED, "#C8081A", "#A80000",
                     "#E55", "#FF6B6B", "#FF9966", "#FFAA5C", "#44AA77"]

    for ax, (val, label), color in zip(axes.flat, kpis, target_colors):
        ax.set_facecolor(LIGHT_GRAY)
        ax.text(0.5, 0.58, val, ha="center", va="center",
                fontsize=18, fontweight="bold", color=color,
                transform=ax.transAxes)
        ax.text(0.5, 0.25, label, ha="center", va="center",
                fontsize=9, color=MID_GRAY, transform=ax.transAxes,
                wrap=True)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_visible(False)
        # bottom accent line
        ax.axhline(y=0, xmin=0.1, xmax=0.9, color=color, linewidth=3)

    plt.tight_layout(pad=1.5)
    save(fig, "kpi_dashboard.png")


# ── 5. Churn Impact Model ─────────────────────────────────────────────────────
def plot_churn_impact():
    """
    Simple illustrative model: what does reducing churn by 0.5% mean
    for annual revenue at different ARPU levels?
    """
    subscribers = 270  # millions
    arpu_levels = [9, 11, 13, 15]
    churn_reductions = np.arange(0, 1.6, 0.25)

    fig, ax = plt.subplots(figsize=(9, 5))
    line_colors = [NETFLIX_RED, "#C8081A", "#993333", "#661111"]

    for arpu, color in zip(arpu_levels, line_colors):
        # Revenue saved = subscribers * churn_reduction% * ARPU * 12
        revenue_saved = subscribers * (churn_reductions / 100) * arpu * 12
        ax.plot(churn_reductions, revenue_saved, marker="o", color=color,
                linewidth=2, markersize=5, label=f"ARPU ${arpu}/mo")

    ax.set_xlabel("Churn Rate Reduction (%)", labelpad=8)
    ax.set_ylabel("Additional Annual Revenue ($ millions)", labelpad=8)
    ax.set_title("Revenue Impact of Churn Reduction\n(at 270M subscribers, various ARPU levels)")
    ax.legend(fontsize=9, framealpha=0.9, edgecolor="#DDDDDD")
    ax.grid(axis="y", linestyle="--", alpha=0.4, color="#CCCCCC")
    ax.set_facecolor(OFF_WHITE)

    fig.text(0.92, 0.02, "Illustrative model — not official Netflix data",
             ha="right", fontsize=7, color="#AAAAAA")
    save(fig, "churn_impact.png")


# ── Main ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\nGenerating Netflix Product Teardown charts...\n")
    plot_conversion_funnel()
    plot_rice_scores()
    plot_competitor_matrix()
    plot_kpi_dashboard()
    plot_churn_impact()
    print(f"\nAll charts saved to: {os.path.abspath(OUTPUT_DIR)}\n")
