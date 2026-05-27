"""
rice_calculator.py
------------------
Interactive CLI tool to calculate RICE scores for product features.
Also loads and displays the existing scores from the project data.

RICE = (Reach × Impact × Confidence) / Effort

Usage:
    python src/rice_calculator.py             # View existing scores
    python src/rice_calculator.py --new       # Add a new feature interactively
    python src/rice_calculator.py --compare   # Compare all features ranked
"""

import os
import csv
import argparse


DATA_DIR  = os.path.join(os.path.dirname(__file__), "..", "data")
CSV_PATH  = os.path.join(DATA_DIR, "rice_scores.csv")

PRIORITY_COLORS = {
    "P0": "\033[91m",   # red
    "P1": "\033[93m",   # yellow
    "P2": "\033[94m",   # blue
    "P3": "\033[90m",   # gray
    "RESET": "\033[0m",
}

PRIORITY_THRESHOLDS = [
    (80000, "P0"),
    (30000, "P1"),
    (10000, "P2"),
    (0,     "P3"),
]


def color(text, code):
    return f"{PRIORITY_COLORS.get(code, '')}{text}{PRIORITY_COLORS['RESET']}"


def classify_priority(score):
    for threshold, label in PRIORITY_THRESHOLDS:
        if score >= threshold:
            return label
    return "P3"


def calculate_rice(reach, impact, confidence, effort):
    """
    reach       : estimated users affected per quarter (millions)
    impact      : 0.25 = minimal, 0.5 = low, 1 = medium, 2 = high, 3 = massive
    confidence  : 0–100 (percentage)
    effort      : person-months to build and ship

    Returns: RICE score (float)
    """
    if effort == 0:
        raise ValueError("Effort cannot be zero.")
    return (reach * impact * (confidence / 100)) / effort


def load_existing():
    """Load existing RICE scores from CSV."""
    rows = []
    with open(CSV_PATH, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def print_table(rows, title="Existing Feature RICE Scores"):
    print(f"\n  {'─'*62}")
    print(f"  {title}")
    print(f"  {'─'*62}")
    print(f"  {'Feature':<35} {'Score':>8}  {'Priority':<8}")
    print(f"  {'─'*62}")

    sorted_rows = sorted(rows, key=lambda r: float(r["rice_score"]), reverse=True)
    for row in sorted_rows:
        score    = float(row["rice_score"])
        priority = row["priority"]
        score_str = f"{score:>10,.0f}"
        feature   = row["feature"][:34]
        p_colored = color(f"{priority:<6}", priority)
        print(f"  {feature:<35} {score_str}  {p_colored}")

    print(f"  {'─'*62}\n")


def interactive_new_feature(existing_rows):
    """Walk user through entering a new feature and calculating its RICE score."""
    print("\n  ── New Feature RICE Calculator ──────────────────────\n")

    name = input("  Feature name: ").strip()
    if not name:
        print("  Feature name required. Exiting.")
        return

    print("\n  Reach: how many users (millions) will this affect per quarter?")
    reach = float(input("  Reach (M): "))

    print("\n  Impact: how much will this improve their experience?")
    print("    0.25 = minimal  |  0.5 = low  |  1 = medium  |  2 = high  |  3 = massive")
    impact = float(input("  Impact: "))

    print("\n  Confidence: how confident are you in the above estimates? (0–100)")
    confidence = float(input("  Confidence (%): "))

    print("\n  Effort: how many person-months to build and ship?")
    effort = float(input("  Effort (person-months): "))

    score    = calculate_rice(reach, impact, confidence, effort)
    priority = classify_priority(score)

    print(f"\n  {'─'*42}")
    print(f"  Feature    : {name}")
    print(f"  RICE Score : {score:,.0f}")
    print(f"  Priority   : {color(priority, priority)}")
    print(f"  {'─'*42}")

    # Compare against existing
    all_scores = sorted(
        [float(r["rice_score"]) for r in existing_rows] + [score],
        reverse=True
    )
    rank = all_scores.index(score) + 1
    print(f"  Rank       : #{rank} of {len(all_scores)} features\n")

    save = input("  Save to rice_scores.csv? (y/n): ").strip().lower()
    if save == "y":
        new_row = {
            "feature": name,
            "reach_millions": reach,
            "impact": impact,
            "confidence_pct": confidence,
            "effort_months": effort,
            "rice_score": round(score),
            "priority": priority,
            "moscow": {"P0": "Must Have", "P1": "Should Have",
                       "P2": "Could Have", "P3": "Won't Have Now"}.get(priority, ""),
        }
        with open(CSV_PATH, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=new_row.keys())
            writer.writerow(new_row)
        print(f"\n  Saved! View updated scores with: python src/rice_calculator.py --compare\n")
    else:
        print("  Not saved.\n")


def main():
    parser = argparse.ArgumentParser(description="RICE Score Calculator")
    parser.add_argument("--new",     action="store_true", help="Calculate score for a new feature")
    parser.add_argument("--compare", action="store_true", help="Display ranked comparison table")
    args = parser.parse_args()

    rows = load_existing()

    if args.new:
        print_table(rows, "Current Feature Scores (for reference)")
        interactive_new_feature(rows)
    else:
        # Default: show the table
        print_table(rows, "Netflix Product Features — RICE Prioritization")

        print("  Tips:")
        print("  • Run with --new to calculate a score for a new feature")
        print("  • Run with --compare to see the ranked table\n")


if __name__ == "__main__":
    main()
