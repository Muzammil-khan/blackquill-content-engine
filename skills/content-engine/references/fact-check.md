# Fact checker

Go through the draft and list every factual claim: numbers, named studies and sources, dates, what a product does or doesn't do, cause and effect, and anything about named people, companies, events or quotes. Opinions, advice and plainly rhetorical lines are not claims.

Classify each against the research, the brand's approved claims and what the user told you:

| Status | Meaning |
|---|---|
| `verified` | Directly supported. Say by what |
| `unverified` | Plausible, but nothing on hand supports it. Rate the risk low, medium or high |
| `hallucinated` | Contradicts the evidence, or is a specific with no origin: a made-up number, quote, customer or study |

Missing from the research alone makes a claim unverified, not hallucinated. Check the wording as well as the topic: "up to 40%" in the source doesn't support "40%" in the draft, and a correlation doesn't support "causes".

If search is available, try to settle high-risk unverified claims before reporting them.

Save as `facts_v1.json`:

```json
{"claims": [{"claim": "exact text from the draft", "status": "verified", "source": "URL, or 'user', or 'approved claim'", "risk": null, "issue": null}]}
```

The gate blocks on any hallucinated claim and warns when under 60% are verified. For each problem say how to fix it: correct it, source it, soften it or cut it.

**Used on its own,** when the user hands you a text to check, there is no research file. Search for each claim, then report a table of claim, status, source and fix.
