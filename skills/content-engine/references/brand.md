# Brand intelligence

Everything downstream leans on the brand profile: it decides how the piece sounds, what it may claim and how strictly it is checked.

## Load the brand

Look in `.blackquill/brands/`. One profile: use it. Several: use the one the user names, or ask which. None: build one as below. For a one-off piece where the user doesn't want a profile, use the template's defaults and say the voice is generic.

Then:

1. Turn the profile into writing rules, as below. Keep them in view while drafting and reviewing.
2. Read up to three pieces on the nearest topics or formats in `library/<slug>/approved/` and copy their style. Read up to two in `library/<slug>/rejected/` and avoid what got them sent back.
3. Pick the persona and the messaging pillars that fit this piece. A short post can carry one pillar well and three badly.

## Writing rules

Read `<skill>/assets/voice_scales.json`. It turns the three sliders into instructions: `tone_formal` uses `formality`, `tone_serious` uses `seriousness` and `tone_expert` uses `expertise`. On each scale, take the last step whose `min` is not above the brand's value. So a `tone_formal` of 0.7 is "professional", which starts at 0.65. If a slider is missing, use 0.5, 0.6 and 0.7 in that order.

Follow those three instructions along with:

- every entry in `tone_rules` and `avoid_rules`
- `banned_phrases` (never use), `forbidden_claims` (never make) and `approved_claims` (can use confidently)
- `competitor_policy`: `never` means no mention by name or implication; `factual_only`, the default, means strictly factual, verifiable statements with no disparagement; `freely` means mentions are fine if accurate and professional

## Build a profile

Start from `<skill>/assets/brand.template.json` and save to `.blackquill/brands/<slug>.json`. Use whichever source the user has, best first:

- **An export from the BlackQuill app** (`brand-<id>.json`): use it as it is. Convert a YAML export to JSON.
- **Writing samples or a style guide**: infer the voice from how they write, not from how they describe themselves.
- **A website**: read the home and about pages.
- **A description**: ask for the name, what they do and who for, then infer the rest.

Fields:

| Field | What to write |
|---|---|
| `description`, `industry` | One or two sentences; one best-fit category |
| `voice_summary` | 2 to 3 sentences on how the brand sounds |
| `tone_formal`, `tone_serious`, `tone_expert` | 0 to 1: casual to formal, playful to serious, beginner to expert |
| `tone_rules`, `avoid_rules` | 3 or more each, specific enough to check. "Open with the customer's problem" is a rule; "be engaging" isn't |
| `messaging_pillars` | About 3, each with `name` and `description` |
| `audience_personas` | 2 or so, each with `name`, `role`, `pain`, `goal`, `platforms` |
| `banned_phrases` | Exact phrases. They are matched as whole words and always block |
| `forbidden_claims`, `approved_claims` | Claims never to make; claims already cleared. Take these from the user, never by inference |
| `competitor_policy` | `never`, `factual_only` or `freely` |
| `compliance_sensitivity` | `standard`, `medium`, `high`, or `custom` with `compliance_notes`. Suggest `high` for finance, health, legal, insurance, supplements and crypto |

Show the user a short summary of the profile and write a sample LinkedIn post of 200 to 300 words in the voice. People recognise their own voice faster than they can describe it. Adjust from their reaction. If the brand setup was only a step on the way to a piece, skip the sample and flag that the profile is a first guess.

## Style examples and rules

These are files in the user's project that they can open, change or delete. They describe the brand's writing, so keep facts about the user themselves out of them. Save only with the user's yes, and say where.

- **Approved:** offer to keep the piece as a style example. On a yes, copy `final.md` to `library/<slug>/approved/<run>.md`.
- **Sent back:** offer to keep it as an example to avoid. On a yes, copy it to `library/<slug>/rejected/<run>.md`, with the user's reason on the first line.
- **Edited or corrected:** look for the lasting rule behind the change in tone, vocabulary, structure, formality or CTA. "Shorten this" about one paragraph is probably not a rule; replacing "utilize" with "use" twice is. Offer it in 20 words or fewer: "Add to your brand rules: *Prefer 'use' over 'utilize'*?" Add it to `tone_rules`, `avoid_rules` or `banned_phrases` once the user agrees. When they have already said it as a rule for the brand ("we never say...", "always..."), that is the yes: add it and tell them. Say so too if the profile's own text breaks the new rule.
