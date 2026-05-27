# Journey Map — Content Discovery

**User:** Returning subscriber, typical evening session.
**Goal:** Find something good to watch within a few minutes.
**Why this matters:** This is the most frequent user journey. Every returning session starts here.

---

## Stage Map

```
[Arrive] → [Browse] → [Search] → [Settle] → [Watch or Abandon]
```

---

## Detailed Breakdown

### Stage 1: Arrive
- **Action:** Opens app on TV or phone; homepage loads
- **Emotion:** Neutral, slightly anticipatory
- **First thing they see:** Auto-playing preview with audio
- **Common complaint:** Autoplay audio is jarring, especially at night or in public
- **Gap:** No user control over autoplay audio by default

### Stage 2: Browse
- **Action:** Scrolls horizontally through content rows
- **Emotion:** Mild frustration building
- **What they see:** 20+ rows; "Continue Watching", "Top 10", trending rows, genre rows
- **What they notice:** Same titles appearing in multiple rows; heavy recency bias
- **Time spent here (avg):** 12–15 minutes before selecting or giving up
- **Gap:** No way to filter by mood, occasion, or session length

### Stage 3: Search (for ~40% of sessions)
- **Action:** Opens search and types a descriptive query
- **Common queries:** "something scary", "a good drama", "movies like Parasite"
- **Reality:** Keyword search returns titles matching words literally, not intent
- **Result:** ~45% of search sessions end without selecting anything
- **Gap:** No NLP layer; no semantic understanding of mood or description

### Stage 4: Settle
- **Action:** User gives up finding something new; rewatches a familiar show
- **Emotion:** Slightly defeated, resigned
- **This is called "Netflix paralysis"** — a recognized pattern where the abundance of choice leads to no choice
- **Business signal:** Sessions that end in a rewatch (vs. new content) are lower-value for content ROI
- **Gap:** No "Decide For Me" escape hatch; no single strong recommendation for the moment

### Stage 5: Watch or Abandon
- **Outcome A — Watch:** User plays something; if it holds for 15 min, session is successful
- **Outcome B — Abandon:** User closes app without watching; ~20–30% of sessions end this way
- **Post-abandon:** No follow-up mechanism; app doesn't ask "couldn't find something?"
- **Gap:** No feedback loop after abandonment; lost signal for recommendation improvement

---

## Key Opportunities

1. **Mood filter** on homepage: 8–10 tiles (e.g. "Need a laugh", "Something intense") → filtered row
2. **"Decide For Me" button**: one strong AI recommendation based on time, device, recent history
3. **Semantic search**: LLM-powered query understanding ("something like Succession but funnier")
4. **Post-abandon prompt**: "Couldn't find anything?" → 3 quick picks based on the session context
5. **Reduce homepage rows** from 20+ to 8–10 high-confidence rows

---

## Metric This Journey Affects Most

- **Time-to-Play** (target: <7 min, current: ~18 min)
- **Session abandonment rate** (no official figure; estimated 20–30% of sessions)
- **Recommendation CTR** (already high at ~80%, but quality of those clicks matters)
