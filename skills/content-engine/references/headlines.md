# Headline variants

The first line decides whether the rest is read, so write several and choose between them.

Write 7 variants on the strategy's angle: same idea, different framing. Use every hook type at least once, and don't repeat a sentence structure.

| Type | What it does | Needs |
|---|---|---|
| `question` | Opens a curiosity gap or challenges an assumption | |
| `statement` | Makes a bold claim | |
| `statistic` | Leads with a number | A number from the research or the user |
| `contrast` | Sets two things against each other | |
| `story` | Opens on a scene or moment | Something that really happened, from the user or a source |

If there is no real number or story, skip that type and write another of the rest. An invented "67% of buyers" or "last Tuesday a client told me" is a false claim in the most visible line of the piece.

Score each from 0 to 1 on `specificity`, `curiosity_gap`, `brand_fit`, `platform_fit` and `angle_alignment`. Score honestly and spread the scores out: 0.95 means near-perfect. Save to `headlines.json`:

```json
{"variants": [{"headline": "", "type": "statement", "scores": {"specificity": 0.8, "curiosity_gap": 0.7, "brand_fit": 0.9, "platform_fit": 0.8, "angle_alignment": 0.9}, "rationale": "one sentence"}]}
```

Then rank them. Your scores count for 75%, and how well that hook type tends to do on the channel for 25%:

**composite = 0.15 × (the five scores added up) + 0.25 × (the weight below)**

Use the row that matches the playbook's `channel`, or `default` if there isn't one. Add `composite_score` to each variant and sort them, best first.

| Channel | question | statement | statistic | contrast | story |
|---|---|---|---|---|---|
| `linkedin` | 0.85 | 0.90 | 0.95 | 0.88 | 0.80 |
| `blog` | 0.80 | 0.85 | 0.90 | 0.85 | 0.88 |
| `twitter_x` | 0.88 | 0.92 | 0.90 | 0.85 | 0.70 |
| `email` | 0.92 | 0.85 | 0.88 | 0.90 | 0.83 |
| `facebook` | 0.80 | 0.85 | 0.82 | 0.78 | 0.90 |
| `instagram` | 0.82 | 0.80 | 0.78 | 0.75 | 0.92 |
| `landing_page` | 0.75 | 0.95 | 0.92 | 0.88 | 0.78 |
| `video` | 0.90 | 0.85 | 0.88 | 0.85 | 0.92 |
| `podcast` | 0.88 | 0.82 | 0.85 | 0.80 | 0.95 |
| `default` | 0.83 | 0.87 | 0.88 | 0.83 | 0.83 |

The weights are BlackQuill's editorial judgement, not measured click rates, so don't present the score as a predicted CTR. If the top two are within 0.01, choose the one that fits the brand better. The top variant replaces `recommended_hook` in the strategy.
