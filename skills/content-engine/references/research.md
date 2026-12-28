# Research

Find evidence a writer can use without embarrassment. A claim is only worth as much as its source.

**Depth.** Short-form (social posts, or under 300 words): one targeted search for the single most compelling fact. Long-form: two to four searches from different angles, such as statistics, recent news, expert opinion and competitor data. Open the page behind any claim the piece will rest on, because search snippets drop context and dates.

**Confidence.** This decides what the draft may say:

| Confidence | When |
|---|---|
| 0.8 to 1.0 | Evidence found in a source, with its URL |
| 0.5 to 0.79 | Sources support the claim but none states it directly |
| 0.5 or below | Your own knowledge only |

Without web search, cap every claim at 0.5, set `search_was_used` to false, leave every `source_url` null, and tell the user the facts need checking. Never write a URL you haven't seen.

Prefer the original study over an article quoting it, and note the year. Save as `research.json`:

```json
{
  "summary": "2-3 sentences",
  "search_was_used": true,
  "key_findings": [{"finding": "", "significance": "why it matters here", "source_url": null}],
  "usable_claims": [{"claim": "", "confidence": 0.85, "source_url": "", "evidence_snippet": "", "source_type": "study | industry_report | news | company | user | model_knowledge", "note": "caveat, date"}],
  "trends": [],
  "risks": ["claim or angle to avoid, and why"],
  "open_questions": []
}
```
