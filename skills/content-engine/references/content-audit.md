# Content audit

Review something that already exists against the brand's standards and general quality. Load the brand if there is one. If there isn't, say the brand voice score is `n/a` and leave it out of the average.

Score 0 to 1: brand voice, clarity, engagement, CTA effectiveness, SEO alignment (web content only) and completeness. The overall score is their average. Grades: A from 0.9, B from 0.75, C from 0.6, D from 0.45, F below.

Also run `bq.py check` on the text with `--brand` and `--type` to catch banned phrases, forbidden claims and length problems.

Report in this order:

1. **Verdict:** two or three plain sentences with the grade and the biggest problem
2. **Scores:** a short table
3. **Issues:** most serious first, each with a quote, why it matters and the fix. Brand violations, banned phrases and missing disclosures are critical
4. **What works:** so a rewrite doesn't lose it
5. **Rewrite brief:** priority fixes in order, tone changes, structural changes, a better CTA, and whether it is a light, moderate or heavy job

Offer to do the rewrite. If they accept, use the rewrite brief as revision instructions and go to `revise.md`. For many pieces at once, give one table sorted by what to fix first, with details only for the worst.
