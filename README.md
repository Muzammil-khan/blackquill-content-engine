<img src=".claude-plugin/icon.png" alt="BlackQuill logo: a white letter B with a quill" width="120">

# BlackQuill content engine

A plugin that takes a content request through the steps a good content team would: a brief, your brand voice, research, strategy, headline testing, drafting, fact-checking, QA scoring, compliance and platform formatting. You get a finished piece to approve, with anything unverified pointed out.

No server, database or API keys. It runs inside Claude and keeps its files in a `.blackquill/` folder in your project.

## Install

In Claude Code:

```
/plugin marketplace add Muzammil-khan/blackquill-content-engine
/plugin install blackquill@blackquill
```

To try a local copy for one session without installing:

```
claude --plugin-dir path/to/blackquill-content-engine
```

## Use

Just ask, or start with `/blackquill:content-engine`.

- "Set up my brand from https://example.com"
- "Write a LinkedIn post about why we dropped annual contracts"
- "Write an SEO article on choosing a payroll provider"
- "Turn that article into an X thread"
- "Plan a four-week launch campaign for our mobile app"
- "Write a 5-email onboarding sequence"
- "Audit this landing page against our brand"
- "Localize this for Mexico"

## How it works

`skills/content-engine/SKILL.md` directs the work. Each specialist has its own file in `references/`, read only when needed.

| Job | Files |
|---|---|
| Brand voice: set up, apply, learn from your edits | `brand.md` |
| Plan a piece | `brief.md`, `research.md`, `seo.md`, `strategy.md`, `headlines.md` |
| Write it | `drafting.md`, `platform-adapter.md`, `image-brief.md` |
| Check it | `fact-check.md`, `qa.md`, `gate.md`, `compliance.md`, `content-audit.md` |
| Rework it | `revise.md`, `personalization.md`, `localization.md` |
| Plan many pieces | `campaign-planner.md`, `email-sequence.md`, `content-cluster.md` |
| Add your own steps | `custom-stages.md` |

`gate.md` holds the rules that shouldn't depend on taste: banned phrases, forbidden claims, platform limits and the minimum QA score. Claude searches and counts for each one and records the result. A draft that breaks one goes back for revision.

It supports LinkedIn, X posts and threads, Instagram, Facebook, blog and SEO articles, Medium, Ghost, WordPress, Webflow, newsletters, landing pages, video scripts and podcast notes. You can add your own formats in `.blackquill/playbooks.json`.

## What it runs, reads and sends

- **Runs:** no code of its own. The plugin is written instructions and JSON data, with no scripts, hooks, background processes or MCP servers. Claude may use its own tools to search or count the words in a draft, under your usual permissions.
- **Saves:** brand profiles, drafts, research, reviews and, if you agree, style examples, as plain files in `.blackquill/` in your project. They stay there until you delete them. The plugin's author receives nothing: no analytics, no accounts, no tracking.
- **Looks things up:** Claude may search the web and open pages to research a topic, check a claim or read a website you name. Search terms can include your topic or brand name. It uses tools you have connected, such as a keyword tool, only if you ask or agree. All of this goes through Claude's own tools and permissions.
- **Publishes:** nothing, unless you ask Claude to post through a tool you have connected.
- **Your own custom stages** can tell Claude to send content to another service. None are included, and Claude is told to say what would be sent and where, and to get your yes, the first time.

Avoid putting confidential or personal information in brand profiles unless you are happy for it to be used in content.

## Limits

- It doesn't publish or schedule anything.
- Claude does the checks itself, so give the final text a read before you publish.
- QA scores are Claude's judgement. Use them to compare drafts, not to predict results.
- The compliance review catches common problems. It isn't legal advice. Have a qualified person review regulated content, such as finance or health, before you publish it.
- It writes image briefs. It doesn't generate images.

## Troubleshooting

| Problem | Try this |
|---|---|
| Claude answers without using the plugin | Start your message with `/blackquill:content-engine` |
| It writes in a generic voice | Ask "Set up my brand" and give it your website or a few writing samples |
| It uses the wrong brand | Name the brand in your request, or check the files in `.blackquill/brands/` |
| It remembers a style rule you no longer want | Ask Claude to remove it, or delete it from the brand's file |
| You want to start again | Delete the `.blackquill/` folder |

## Support

For questions and bugs, [open an issue](https://github.com/Muzammil-khan/blackquill-content-engine/issues). Issues are public, so leave out private details.

To report a security problem, use the [private report form](https://github.com/Muzammil-khan/blackquill-content-engine/security/advisories/new) instead, so it can be fixed before it is made public.

## Privacy

The plugin's author receives none of your data. See the [Privacy](PRIVACY.md) page for what is read, what is saved and where it can go.

## License

BlackQuill is an independent project. It isn't made, sponsored or endorsed by Anthropic.

Copyright 2026 Muzammil Khan. Licensed under the [Apache License 2.0](LICENSE). The license doesn't grant rights to the BlackQuill name or logo.
