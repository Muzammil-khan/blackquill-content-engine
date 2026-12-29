# SEO plan

Start from search intent: what does this reader actually want when they type the query? Then plan keywords and an outline that satisfy it. Ranking content that disappoints doesn't keep ranking.

Look at what currently ranks, and don't quote search volumes you don't have. If the user asked for keyword data from a tool they have connected, use it. Otherwise finish the plan without it, and mention at the end that you can add real volumes from their tool if they want.

Save as `seo.json`:

```json
{
  "primary_keyword": "exact phrase",
  "secondary_keywords": ["3 to 5"],
  "related_terms": [],
  "search_intent": "informational | commercial | navigational | transactional",
  "intent_notes": "what the searcher wants",
  "seo_title": "under 60 characters",
  "meta_description": "under 155 characters",
  "slug": "",
  "outline": [{"heading": "", "level": 2, "purpose": "", "keywords": []}],
  "word_count_target": 1500,
  "internal_link_suggestions": ["anchor text: target topic"],
  "featured_snippet_opportunity": null,
  "risks": []
}
```

Put the primary keyword in the title, the first 100 words and at least one H2, and keep it under 2% of the words. Give the user the title, meta description and slug along with the finished article.
