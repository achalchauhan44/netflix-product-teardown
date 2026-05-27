# Methodology

This document explains how the Netflix product teardown was structured and what sources were used.

---

## Research Process

### Step 1 — Product Audit (2 weeks)
Used the Netflix app across three platforms:
- **Mobile** (iOS, Android) — focus on browse, search, onboarding
- **Web** (Chrome, desktop) — focus on IA, account management, payment flow
- **Smart TV** (Samsung Tizen) — focus on remote navigation, playback, voice search

Documented specific friction points, missing features, and notable good UX decisions as I encountered them.

### Step 2 — Secondary Research
Collected data from:
- Netflix investor relations pages and quarterly earnings transcripts (Q1–Q4 2024)
- Netflix Tech Blog (netflixtechblog.com) — recommendation system architecture
- Industry analyst reports (Antenna, MoffettNathanson, Bloomberg Second Measure)
- User feedback from Reddit (r/netflix, r/cordcutters) and App Store reviews
- TechCrunch, The Verge, Variety — product launch and strategy coverage
- SimilarWeb and App Annie for platform usage estimates

### Step 3 — Framework Application

| Framework | Where Used |
|---|---|
| SWOT | Executive summary competitive position |
| Jobs-to-be-Done (JTBD) | Underlying each user persona's goals |
| Customer Journey Mapping | 4 key journeys across onboarding, discovery, watching, subscription |
| RICE Scoring | Feature prioritization |
| MoSCoW | Secondary prioritization view |
| Touchpoint Analysis | 12 product touchpoints evaluated |

### Step 4 — Benchmarking
Compared Netflix against 5 competitors across 14 features using a 0–5 scoring system. Scores are subjective quality assessments based on hands-on use and secondary research, not official data.

### Step 5 — Synthesis
Translated findings into actionable product proposals. Each proposal was written from a PM perspective: problem → solution → user benefit → business impact → success metrics → priority.

---

## Data Notes

All metrics in this project are **estimates** based on:
- Public earnings reports
- Analyst estimates
- Industry benchmark research
- Platform usage data from 3rd-party trackers

Netflix does not publicly disclose most product-level metrics (time-to-play, search success rate, completion rate). The values here are informed estimates consistent with available public commentary and industry norms.

**None of this data is from inside Netflix.**

---

## Limitations

- No primary user research (interviews or surveys) — persona assumptions are based on behavioral archetypes, not validated data
- Competitor scores are subjective — another analyst may weight features differently
- Metric estimates have wide confidence intervals — treat as directionally correct, not precise
- Platform experience varies by region — analysis is primarily US/India market focused

---

## What I Would Do Differently with More Time

1. Conduct 6–8 user interviews across the 4 persona types to validate pain point assumptions
2. Run a proper survey (n=50+) to quantify feature preference rankings
3. Build Figma wireframes for the Mood Filter and Smart Search proposals
4. Add a cohort churn simulation model with sensitivity analysis
5. Expand competitor analysis to include regional platforms (Hotstar, Peacock, Canal+)
