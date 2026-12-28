#!/usr/bin/env python3
"""BlackQuill's deterministic steps. Standard library only.

  bq.py voice BRAND.json                     brand fields -> writing rules
  bq.py playbook [TYPE]                      one format's rules, or the list of formats
  bq.py headlines VARIANTS.json --type TYPE  score and rank hook variants
  bq.py check DRAFT --brand BRAND.json [--brief F] [--type TYPE] [--qa F] [--facts F] [--threshold N]
                                             hard rules + quality gate

Playbooks in ./.blackquill/playbooks.json add to, or replace, the bundled ones.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FLOORS = {"medium": 0.80, "custom": 0.80, "high": 0.85}
CTA_OBJECTIVES = {"generate_leads", "drive_traffic", "announce"}
CTA_WORDS = ["click", "learn more", "sign up", "get started", "book", "download", "try", "contact",
             "subscribe", "register", "join", "reply", "start", "visit", "read"]
COMPETITORS = {
    "never": "Never mention competitors by name or implication.",
    "factual_only": "Only reference competitors with strictly factual, verifiable statements. No disparagement.",
    "freely": "Competitor references are permitted. Keep them accurate and professional.",
}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def playbooks():
    books = load(ASSETS / "playbooks.json")
    custom = Path(".blackquill/playbooks.json")
    if custom.exists():
        for key, value in load(custom).items():
            books[key] = {**books.get(key, {}), **value}
    return books


# ── voice ────────────────────────────────────────────────────────────────────

def pick(scale, value):
    value = max(0.0, min(1.0, float(value)))
    return [step for step in scale if step["min"] <= value][-1]


def compile_voice(brand):
    scales = load(ASSETS / "voice_scales.json")
    rules = []
    for name, field, default in (("formality", "tone_formal", 0.5), ("seriousness", "tone_serious", 0.6),
                                 ("expertise", "tone_expert", 0.7)):
        value = brand.get(field)
        step = pick(scales[name], default if value is None else value)
        rules.append(f"{name.upper()} ({step['label']}): {step['instruction']}")
    rules += [f"BRAND RULE: {r}" for r in brand.get("tone_rules") or [] if r]
    rules += [f"AVOID: {r}" for r in brand.get("avoid_rules") or [] if r]
    for field, label in (("banned_phrases", "BANNED PHRASES (never use)"),
                         ("forbidden_claims", "FORBIDDEN CLAIMS (never make)"),
                         ("approved_claims", "APPROVED CLAIMS (can use confidently)")):
        if brand.get(field):
            rules.append(f"{label}: {'; '.join(brand[field])}")
    rules.append("COMPETITORS: " + COMPETITORS.get(brand.get("competitor_policy"), COMPETITORS["factual_only"]))
    return rules


# ── headlines ────────────────────────────────────────────────────────────────

def rank_headlines(variants, content_type):
    """75% average of the five criteria, 25% how well that hook type does on the channel."""
    weights = load(ASSETS / "headline_weights.json")
    channel = playbooks().get(content_type, {}).get("channel", content_type)
    table = weights.get(channel, weights["default"])
    ranked = []
    for v in variants:
        scores = list(v["scores"].values())
        composite = 0.75 * sum(scores) / len(scores) + 0.25 * table.get(v.get("type"), 0.83)
        ranked.append({**v, "composite_score": round(composite, 3)})
    return sorted(ranked, key=lambda v: v["composite_score"], reverse=True)


# ── check ────────────────────────────────────────────────────────────────────

def contains(text, phrase):
    """Whole-word, case-insensitive, so banning 'AI' does not flag 'said'."""
    def norm(s):
        return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')).lower()
    phrase = norm(phrase).strip()
    return bool(phrase) and re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", norm(text)) is not None


def hard_rules(text, brand, brief, book, content_type):
    blocking, warnings = [], []
    for field, label in (("banned_phrases", "Banned phrase"), ("forbidden_claims", "Forbidden claim")):
        blocking += [f"{label} used: '{p}'" for p in brand.get(field) or [] if contains(text, p)]

    unit = book.get("unit", "words")
    size = len(text.strip()) if unit == "chars" else len(re.sub(r"<[^>]+>", " ", text).split())
    low, high = book.get("min_length") or 0, book.get("max_length") or 0
    if high and size > high:
        (blocking if book.get("hard_limit") else warnings).append(f"{size} {unit}; the maximum is {high}")
    if size < low:
        warnings.append(f"{size} {unit}; the playbook minimum is {low}")
    if content_type == "twitter_thread":
        tweets = [t.strip() for t in re.split(r"(?m)^(?=\d+/)", text) if t.strip()]
        blocking += [f"Tweet {i} is {len(t)} characters; the maximum is 280"
                     for i, t in enumerate(tweets, 1) if len(t) > 280]

    if brief.get("objective") in CTA_OBJECTIVES and not any(contains(text, w) for w in CTA_WORDS):
        warnings.append("No call to action found, and the objective needs one")
    caps = [w for w in re.sub(r"\[[^\]]*\]", " ", text).split() if w.isupper() and len(w) > 3]
    if len(caps) > 5:
        warnings.append(f"{len(caps)} ALL-CAPS words")
    if "\u2014" in text:
        warnings.append(f"{text.count(chr(0x2014))} em dash(es); keep only those no other punctuation can replace")
    holes = sorted(set(re.findall(r"URL_PLACEHOLDER|url-placeholder|\[(?:link|TODO|TBD|PLACEHOLDER)[^\]]*\]", text, re.I)))
    if holes:
        warnings.append("Placeholders the user must fill: " + ", ".join(holes))
    return blocking, warnings


def check(text, brand, brief=None, content_type=None, qa=None, facts=None, threshold=None):
    brief = brief or {}
    content_type = content_type or brief.get("content_type", "")
    blocking, warnings = hard_rules(text, brand, brief, playbooks().get(content_type, {}), content_type)
    report = {}

    if facts is not None:
        claims = facts.get("claims") or []
        verified = sum(c.get("status") == "verified" for c in claims)
        report["fact_check_score"] = round(verified / len(claims), 2) if claims else 1.0
        blocking += [f"Claim conflicts with the research or is made up: {c['claim']}"
                     for c in claims if c.get("status") == "hallucinated"]
        if report["fact_check_score"] < 0.6:
            warnings.append("Under 60% of claims are verified; source, soften or cut the rest")

    if qa is not None:
        needed = max(threshold if threshold is not None else 0.75, FLOORS.get(brand.get("compliance_sensitivity"), 0))
        scores = {k: v for k, v in (qa.get("scores") or {}).items() if v is not None}
        if not scores:
            raise ValueError("the QA report has no scores")
        overall = sum(scores.values()) / len(scores)
        report.update(overall_score=round(overall, 3), required_score=needed)
        if overall < needed:
            weakest = ", ".join(sorted(scores, key=scores.get)[:3])
            blocking.append(f"Quality score {overall:.2f} is below {needed:.2f}; weakest: {weakest}")
        if scores.get("pillar_coverage", 1) < 0.5:
            blocking.append("Fewer than half of the messaging pillars are covered")
        blocking += [f"Critical: {i['issue']} Fix: {i.get('fix', '')}".strip()
                     for i in qa.get("issues") or [] if i.get("severity") == "critical"]

    return {"passed": not blocking, **report, "blocking": blocking, "warnings": warnings}


# ── command line ─────────────────────────────────────────────────────────────

def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("voice").add_argument("brand")
    sub.add_parser("playbook").add_argument("type", nargs="?")
    p = sub.add_parser("headlines")
    p.add_argument("variants")
    p.add_argument("--type", required=True)
    p = sub.add_parser("check")
    p.add_argument("draft")
    p.add_argument("--brand", required=True)
    for flag in ("--brief", "--type", "--qa", "--facts"):
        p.add_argument(flag)
    p.add_argument("--threshold", type=float)
    a = parser.parse_args(argv)

    if a.command == "voice":
        print("\n".join(f"{i}. {r}" for i, r in enumerate(compile_voice(load(a.brand)), 1)))
        return
    if a.command == "playbook":
        books = playbooks()
        if a.type and a.type not in books:
            raise ValueError(f"no playbook '{a.type}'. Available: {', '.join(books)}")
        result = books[a.type] if a.type else {k: v.get("label", k) for k, v in books.items()}
    elif a.command == "headlines":
        data = load(a.variants)
        result = rank_headlines(data["variants"] if isinstance(data, dict) else data, a.type)
    else:
        result = check(Path(a.draft).read_text(encoding="utf-8-sig"), load(a.brand),
                       load(a.brief) if a.brief else None, a.type,
                       load(a.qa) if a.qa else None, load(a.facts) if a.facts else None, a.threshold)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"bq.py: {type(exc).__name__}: {exc}")
