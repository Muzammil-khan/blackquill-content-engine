# Brief builder

Turn the request into a brief that every later stage works from. Fill every field, inferring from the brand and the request. Save as `brief.json`:

```json
{
  "content_type": "linkedin_post",
  "platform": "linkedin",
  "topic": "",
  "audience": "",
  "objective": "build_authority | generate_leads | educate | announce | entertain | seo_rank | drive_traffic",
  "tone": "",
  "must_include": [],
  "must_avoid": [],
  "keywords": [],
  "requires_research": true,
  "requires_seo": false,
  "estimated_word_count": 200
}
```

- `content_type` should be the name of a playbook in `<skill>/assets/playbooks/`: `linkedin_post`, `twitter_post`, `twitter_thread`, `instagram_caption`, `facebook_post`, `blog_post`, `seo_blog`, `medium_article`, `ghost`, `wordpress`, `webflow_blog`, `email_newsletter`, `landing_page`, `video_script` or `podcast_notes`. For anything else (press release, case study, ad copy, product description, whitepaper) use a plain name such as `press_release` and follow that format's normal conventions.
- `requires_research` is true unless the piece is personal, purely opinion, or the user supplied all the facts.
- `requires_seo` is true for `seo_blog`, and for other long-form web content when the user mentions search, ranking or keywords.
- Put facts, numbers and links the user gave you in `must_include` word for word. They count as verified later.
- For a piece in a campaign, read the finished pieces in the same campaign first, so this one builds on them without repeating an angle.
