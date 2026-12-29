# Quality assurance

Review the draft strictly against the brand and the brief. Score each dimension from 0 to 1, where 0.9 and above means near-perfect. Use `null` when a dimension doesn't apply, and it is left out of the average.

| Dimension | Question | `null` when |
|---|---|---|
| `brand_voice` | Does it sound like this brand and follow its writing rules? | |
| `accuracy` | Do the claims match the research? Score cautiously if nothing was searched | |
| `clarity` | Is it easy going for the target reader? | |
| `engagement` | Does it hook, and then hold? | |
| `cta_effectiveness` | Is the CTA clear, compelling and well placed? | |
| `seo_alignment` | Does it carry out the SEO plan? | no SEO plan |
| `completeness` | Is every must-include point there? | |
| `pillar_coverage` | What share of the pillars chosen for this piece does it reinforce? | no pillars |
| `persona_fit` | Do the language, examples and framing suit the persona's role, pain and goal? | no persona |

Save as `qa_v1.json`:

```json
{
  "scores": {"brand_voice": 0.85, "accuracy": 0.9, "clarity": 0.9, "engagement": 0.75, "cta_effectiveness": 0.8, "seo_alignment": null, "completeness": 1.0, "pillar_coverage": 1.0, "persona_fit": 0.8},
  "issues": [{"severity": "critical | major | minor", "dimension": "", "issue": "", "location": "quote from the draft", "fix": "a specific instruction"}],
  "strengths": []
}
```

- **Critical** means it can't go out like this: a banned phrase or a reworded form of one, a forbidden claim, a false statement, a compliance breach. Any critical issue fails the draft.
- Quote the exact place and give a fix the writer can act on. "Paragraph 3 restates the hook; cut it" helps. "Improve flow" doesn't.

Score each dimension on its own merits, before you work out the average. `gate.md` turns the scores into an overall score and compares it with the bar the brand needs, which is 0.75, 0.80 or 0.85 depending on its compliance sensitivity.
