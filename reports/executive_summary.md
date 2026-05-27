# Netflix Product Teardown — Executive Summary

> **One-page overview for quick review. Full analysis in `netflix_teardown_full.md`.**

---

## What Is This?

A structured product teardown of Netflix analyzing its UX, business model, competitive position, and product opportunities — built as a PM portfolio case study.

---

## The 5 Things That Matter Most

**1. Discovery is broken.**
The average time from opening Netflix to pressing play is ~18 minutes. The platform has 6,000+ titles but no way to navigate by mood, occasion, or intent. This is the single highest-leverage problem to fix.

**2. Search doesn't understand people.**
~45% of search sessions end without the user selecting anything. Typing "something funny for a first date" returns nothing. A semantic/NLP search layer would immediately improve this.

**3. Shared accounts hurt everyone.**
When 2+ people share a profile, the recommendation algorithm tries to serve everyone and ends up serving no one. Behavioral viewer detection would fix this without forcing profile creation.

**4. Long-term subscribers feel invisible.**
There is no loyalty program, no milestone recognition, and no proactive value communication before price increases hit. This is a retention problem, not a content problem.

**5. The catalog is underutilized.**
Netflix spends ~$17B/year on content. Most of it is discovered through the recommendation rows. The algorithm over-indexes on recent history, meaning years of catalog content goes unseen. A serendipity mode or expanded taste-mapping would unlock this.

---

## Top 3 Recommended Features (by RICE Score)

| Rank | Feature | RICE Score | Why Now |
|---|---|---|---|
| 1 | AI Mood-Based Recommendations | 153,000 | Low effort, massive reach, directly fixes time-to-play |
| 2 | Time-Aware Recommendations | 90,000 | Very low effort, uses existing data, no new infrastructure |
| 3 | Intent-Based Smart Search | 50,625 | High effort but critical gap; competitors already moving on this |

---

## Quick Stats

| Metric | Estimate |
|---|---|
| Subscribers | ~270M |
| Annual Revenue | ~$38.9B |
| Monthly Churn | ~2–3% |
| Time-to-Play | ~18 min (target: <7) |
| Search Success Rate | ~55% (target: 78%+) |
| Recommendation CTR | ~80% |

---

## One-Line on Each Competitor

- **Disney+** — wins on IP depth; loses on genre diversity and adult content
- **Prime Video** — bundling is the moat, not the product
- **HBO Max** — high quality per title, low volume, poor UX
- **Hulu** — live TV niche; weak original content strategy
- **YouTube** — free tier and creator diversity are real threats in mobile-first markets

---

*Full analysis: `reports/netflix_teardown_full.md` · Charts: `assets/screenshots/` · Data: `data/`*
