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

Then rank them:

```
python <skill>/scripts/bq.py headlines headlines.json --type linkedin_post
```

The script blends your scores (75%) with how well each hook type tends to do on that channel (25%). Those channel weights are BlackQuill's editorial judgement, not measured click rates, so don't present the score as a predicted CTR. The top variant replaces `recommended_hook` in the strategy.
