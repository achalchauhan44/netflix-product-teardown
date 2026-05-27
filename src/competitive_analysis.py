"""
competitive_analysis.py
-----------------------
Loads the competitor comparison CSV and prints a formatted summary table
to the terminal. Also exports a ranked comparison to a markdown table.

Usage:
    python src/competitive_analysis.py
    python src/competitive_analysis.py --export       # saves markdown table
    python src/competitive_analysis.py --feature recommendation_quality
"""

import os
import argparse
import pandas as pd

DATA_DIR   = os.path.join(os.path.dirname(__file__), "..", "data")
REPORT_DIR = os.path.join(os.path.dirname(__file__), "..", "reports")

FRIENDLY_NAMES = {
    "netflix":      "Netflix",
    "disney_plus":  "Disney+",
    "prime_video":  "Prime Video",
    "hbo_max":      "HBO Max",
    "hulu":         "Hulu",
    "youtube":      "YouTube",
}

FEATURE_NAMES = {
    "original_content_quality":  "Original Content Quality",
    "live_tv":                   "Live TV",
    "sports_content":            "Sports",
    "offline_downloads":         "Offline Downloads",
    "recommendation_quality":    "Recommendation Quality",
    "max_simultaneous_screens":  "Max Simultaneous Screens",
    "ad_supported_tier":         "Ad-Supported Tier",
    "library_breadth":           "Library Breadth",
    "mobile_app_quality":        "Mobile App Quality",
    "smart_tv_experience":       "Smart TV Experience",
    "international_content":     "International Content",
    "gaming_content":            "Gaming Content",
    "user_interface_score":      "UI / UX Score",
    "parental_controls":         "Parental Controls",
}


def load_data():
    path = os.path.join(DATA_DIR, "competitor_comparison.csv")
    df = pd.read_csv(path, index_col=0)
    df.rename(columns=FRIENDLY_NAMES, index=FEATURE_NAMES, inplace=True)
    return df


def print_summary(df):
    """Print overall scores and highlight where Netflix leads vs. lags."""
    totals = df.sum().sort_values(ascending=False)

    print("\n" + "="*52)
    print("  OVERALL COMPETITIVE SCORE RANKING")
    print("="*52)
    for i, (platform, score) in enumerate(totals.items(), 1):
        bar = "█" * int(score / 2)
        marker = "  ← you" if platform == "Netflix" else ""
        print(f"  {i}. {platform:<14} {score:>4.0f}  {bar}{marker}")
    print("="*52)

    # Where Netflix leads vs. lags
    netflix_scores = df["Netflix"]
    wins, losses = [], []

    for feature in df.index:
        row = df.loc[feature]
        nf_score = row["Netflix"]
        best_competitor = row.drop("Netflix").max()
        worst_competitor = row.drop("Netflix").min()

        if nf_score >= best_competitor:
            wins.append((feature, nf_score))
        elif nf_score <= worst_competitor:
            losses.append((feature, nf_score))

    print("\n  ✓  Netflix leads or ties:")
    for f, s in wins:
        print(f"     — {f} ({s:.0f}/5)")

    print("\n  ✗  Netflix lags:")
    for f, s in losses:
        print(f"     — {f} ({s:.0f}/5)")
    print()


def print_feature_detail(df, feature_key):
    """Show a single feature across all platforms."""
    # handle partial match
    matches = [f for f in df.index if feature_key.lower() in f.lower()]
    if not matches:
        print(f"\n  Feature '{feature_key}' not found. Available features:")
        for f in df.index:
            print(f"    — {f}")
        return

    for feature in matches:
        row = df.loc[feature].sort_values(ascending=False)
        print(f"\n  Feature: {feature}")
        print("  " + "-"*38)
        for platform, score in row.items():
            bar = "█" * int(score)
            print(f"  {platform:<16} {score:.0f}  {bar}")


def export_markdown(df):
    """Export the comparison table as a markdown file."""
    os.makedirs(REPORT_DIR, exist_ok=True)
    path = os.path.join(REPORT_DIR, "competitive_comparison_table.md")

    with open(path, "w") as f:
        f.write("# Competitive Feature Comparison\n\n")
        f.write("> Scores are 0–5. Higher = stronger capability. "
                "Based on public feature information and subjective quality assessment.\n\n")

        # Header
        cols = df.columns.tolist()
        f.write("| Feature | " + " | ".join(cols) + " |\n")
        f.write("|" + "---|" * (len(cols) + 1) + "\n")

        # Rows
        for feature, row in df.iterrows():
            scores = " | ".join(
                f"**{v:.0f}**" if row.idxmax() == col else f"{v:.0f}"
                for col, v in row.items()
            )
            f.write(f"| {feature} | {scores} |\n")

        f.write(f"\n*Bold = highest score for that feature.*\n")

    print(f"\n  Markdown table exported to: {path}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Netflix competitive analysis tool"
    )
    parser.add_argument("--export", action="store_true",
                        help="Export comparison table to markdown")
    parser.add_argument("--feature", type=str, default=None,
                        help="Show detail for a specific feature (partial match)")
    args = parser.parse_args()

    df = load_data()

    if args.feature:
        print_feature_detail(df, args.feature)
    else:
        print_summary(df)

    if args.export:
        export_markdown(df)


if __name__ == "__main__":
    main()
