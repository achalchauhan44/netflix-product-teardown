# PM Frameworks Used in This Project

A reference guide for the frameworks applied in this teardown.

---

## RICE Scoring

Used to prioritize the 8 feature proposals.

```
RICE Score = (Reach × Impact × Confidence) / Effort
```

| Input | Definition | Scale Used |
|---|---|---|
| Reach | Users affected per quarter | Millions |
| Impact | Degree of improvement per user | 0.25 / 0.5 / 1 / 2 / 3 |
| Confidence | How certain are the estimates | 0–100% |
| Effort | Person-months to ship | Integer |

Higher score = higher priority. Used alongside MoSCoW for a second-opinion check.

**Why RICE over ICE?** Reach explicitly accounts for the number of users affected, which matters at Netflix's scale. A feature that affects 270M people needs to be weighted differently than one that affects 15M new users per quarter.

---

## MoSCoW Prioritization

A qualitative second-pass on the RICE output.

| Label | Meaning |
|---|---|
| **Must Have** | Product is significantly worse without it |
| **Should Have** | Important but not critical path |
| **Could Have** | Nice to have if capacity allows |
| **Won't Have Now** | Deliberately deferred — revisit in next cycle |

---

## Customer Journey Mapping

Maps the end-to-end user experience across a specific goal (onboarding, discovery, etc.).

Each journey records:
- **Stages** — discrete steps in the experience
- **User Actions** — what they're doing
- **Emotions** — how they feel at each stage
- **Pain Points** — friction or unmet needs
- **UX Gaps** — opportunities for improvement

The goal isn't to document the happy path — it's to find where users struggle, where they drop off, and where their expectations diverge from the actual experience.

---

## SWOT Analysis

Used in the executive summary to frame Netflix's strategic position.

- **Strengths** — internal advantages
- **Weaknesses** — internal problems
- **Opportunities** — external factors Netflix can exploit
- **Threats** — external factors that could hurt the business

SWOT is a starting point, not a conclusion. The interesting PM work is in translating SWOT findings into specific product problems and feature proposals.

---

## Jobs-to-be-Done (JTBD)

Underpins each user persona's goals. The idea: people don't buy products — they "hire" them to do a job.

For Netflix, the core JTBD is:
> "When I have downtime and want to relax, help me find something engaging to watch quickly, so I feel like my time was well spent."

Different personas have different variations of this job. Arjun (casual mobile) needs it done in 2 minutes on a commute. Marcus (working professional) needs it done in 10 minutes on a Smart TV after a long day. Identifying the job variation shapes the feature priority for each persona.

---

## Touchpoint Analysis

Breaks the product into discrete interaction moments and evaluates each one on:
- User expectation
- Current experience
- UX friction level
- Business impact
- Improvement opportunity

Useful for finding the highest-leverage small wins — touchpoints where low-effort changes have outsized business impact.
