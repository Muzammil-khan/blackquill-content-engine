<img src=".claude-plugin/icon.png" alt="BlackQuill logo: a white letter B with a quill" width="120">

# BlackQuill content engine for Claude

A Claude plugin that takes a content request through the steps a good content team would: a brief, your brand voice, research, strategy, headline testing, drafting, fact-checking, QA scoring, compliance and platform formatting. You get a finished piece to approve, with anything unverified pointed out.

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

Python 3 is used for the hard checks. Without it, Claude applies the same rules by hand.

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
| Check it | `fact-check.md`, `qa.md`, `compliance.md`, `content-audit.md` |
| Rework it | `revise.md`, `personalization.md`, `localization.md` |
| Plan many pieces | `campaign-planner.md`, `email-sequence.md`, `content-cluster.md` |
| Add your own steps | `custom-stages.md` |

`scripts/bq.py` applies the rules that shouldn't depend on judgement: banned phrases, forbidden claims, platform limits and the minimum QA score. A draft that breaks one doesn't pass, however good Claude thinks it is.

It supports LinkedIn, X posts and threads, Instagram, Facebook, blog and SEO articles, Medium, Ghost, WordPress, Webflow, newsletters, landing pages, video scripts and podcast notes. You can add your own formats in `.blackquill/playbooks.json`.

## What it runs, reads and sends

- **Runs:** one readable Python script, `skills/content-engine/scripts/bq.py`. It uses only the standard library, installs nothing, makes no network requests and changes no files. It reads the bundled rules and the files it is pointed at, then prints a result. There are no hooks, background processes or MCP servers.
- **Saves:** brand profiles, drafts, research and reviews, as plain files in `.blackquill/` in your project. They stay there until you delete them. The plugin's author receives nothing: no analytics, no accounts, no tracking.
- **Looks things up:** Claude may search the web and open pages to research a topic, check a claim or read a website you name. Search terms can include your topic or brand name. It may also use tools you have connected, such as a keyword tool. All of this goes through Claude's own tools and permissions.
- **Publishes:** nothing, unless you ask Claude to post through a tool you have connected.
- **Your own custom stages** can tell Claude to send content to another service. None are included, and Claude is told to say what would be sent and where, and to get your yes, the first time.

Avoid putting confidential or personal information in brand profiles unless you are happy for it to be used in content.

## Limits

- It doesn't publish or schedule anything.
- QA scores are Claude's judgement. Use them to compare drafts, not to predict results.
- The compliance review catches common problems. It isn't legal advice.

## Test

```
python -m unittest discover tests
claude plugin validate .
```

## License

Copyright 2026 Muzammil Khan. Licensed under the [Apache License 2.0](LICENSE). The license doesn't grant rights to the BlackQuill name or logo.
