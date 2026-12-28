# Platform adapter

Turn the approved draft into exactly what gets pasted into the platform. The draft was written for this format, so this is usually a light pass. Keep the hook, the argument and the CTA; don't redraft.

1. Run `bq.py playbook TYPE` and apply its structure, formatting, tone, avoid and CTA rules. Where the brand's rules and the playbook disagree, the brand wins on voice and the playbook wins on format and limits.
2. Produce the parts the platform needs separately: a title, subtitle or excerpt, a subject line and preview text, the meta description and slug, hashtags.
3. Save as `final.md` (`final.html` for WordPress) and run `bq.py check` on it with `--brand` and `--brief`.

Mind the difference between what a platform shows and what you see here. LinkedIn, X, Instagram and Facebook show markdown symbols as plain characters, so use line breaks instead of `**` and `##`. Limits marked `hard_limit` are the platform's own: a post over them can't be published.

For several channels at once, make a separate `final_<type>.md` for each, starting from the argument and not from a trimmed copy of the longest one. See `revise.md` for repurposing.

**The user's own formats.** If they describe their own house format, save it in `.blackquill/playbooks.json` under a short name, with any of the fields `bq.py playbook` shows. It is merged over the bundled one of the same name.
