# Content strategy

Decide the direction before anyone drafts. Most weak content is well-written text with no angle.

Read the format's playbook (see "Playbooks" in `SKILL.md`) and use its `beats` as the backbone, reshaped to fit the topic. If there is an SEO outline, line the beats up with its headings.

**The angle** is one specific claim someone could disagree with.
- Weak: "AI helps businesses."
- Strong: "Most content teams fail at brand consistency because they lack a system, not because they lack tools."

If a competitor could publish the same piece by swapping the logo, find another angle. Use what only this brand knows: its data, its customers, its opinion.

If the user has shared performance data from past content, lean towards the patterns that worked.

Save as `strategy.json`:

```json
{
  "angle": "the core thesis",
  "key_insight": "the one idea to take away",
  "opening_tension": "the problem to establish at the start",
  "hook_options": [{"hook": "", "type": "question | statement | statistic | contrast | story"}],
  "recommended_hook": "",
  "structure": ["beat 1", "beat 2"],
  "cta": "",
  "tone_notes": "guidance for this piece in particular"
}
```

Give three hook options, each a different type.
