# Feature Priority Matrix

A 2x2 impact vs. effort view of the 8 proposed features.
Use this alongside the RICE scores for a visual prioritization check.

---

## Matrix

```
HIGH IMPACT
     │
     │  [Quick Wins]              [Big Bets]
     │  ─────────────────────     ─────────────────────
     │  • Time-Aware Recs         • Intent-Based Search
     │    (low effort, high ROI)    (high effort, critical gap)
     │                            • Shared Household Intel
     │
     │  [Consider]                [Hard Nos (for now)]
     │  ─────────────────────     ─────────────────────
     │  • Enhanced Onboarding     • Native Social Watch
     │  • Loyalty Program           (high effort, uncertain ROI)
     │  • AI Summarization
LOW  │
IMPACT
     └─────────────────────────────────────────────────
          LOW EFFORT                         HIGH EFFORT
```

---

## Quadrant Breakdown

### Quick Wins (High Impact, Low Effort)
These should ship first. Small investment, immediate visible improvement for users.

| Feature | Why it's a quick win |
|---|---|
| Time-Aware Recommendations | Uses existing signals; no new data collection; 1–2 month build |
| Mood Filter (part of AI Mood Recs) | UI layer over existing algorithm; fast A/B testable |

### Big Bets (High Impact, High Effort)
Worth investing in, but require proper resourcing and phased rollout.

| Feature | Why it's a big bet |
|---|---|
| Intent-Based Smart Search | Requires LLM integration, index redesign, TV voice input |
| Shared Household Intelligence | ML behavioral modeling; complex edge cases |

### Consider (Lower Impact, Lower Effort)
Good for long-term retention and polish. Don't block on these, but don't ignore them either.

| Feature | Notes |
|---|---|
| Enhanced Onboarding Profile | High impact for new users only (small % of base at any time) |
| Loyalty Program | Medium effort; emotional retention value harder to quantify |
| AI Content Summarization | Moderate impact; strong on detail page CTR |

### Hard Nos for Now (High Effort, Uncertain ROI)
Revisit in a future cycle when platform infrastructure is more mature.

| Feature | Why it's deferred |
|---|---|
| Native Social Watch | 12+ person-months; content moderation complexity; competitive pressure not yet urgent |

---

## Notes on Using This Matrix

- This is a **directional tool**, not a precise framework. Use it to have conversations, not end them.
- The RICE scores in `data/rice_scores.csv` provide a more rigorous quantitative view.
- "Effort" here means full end-to-end shipping effort, not just engineering time.
- "Impact" is assessed relative to Netflix's scale — what's "low impact" at 270M users is still large in absolute terms.
