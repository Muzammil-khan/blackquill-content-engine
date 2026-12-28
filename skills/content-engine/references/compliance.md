# Compliance review

Runs when the brand's `compliance_sensitivity` is `medium`, `high` or `custom`, or when the user asks. `custom` means the medium checks plus the brand's `compliance_notes`. The brand's approved claims are already cleared; its forbidden claims never are.

This review catches common problems before a person looks. It isn't legal advice, and for regulated content you should say so when you deliver. Rules change and vary by country, so look up the current rule when a decision turns on it.

## Medium: every check

- **Disclosure (FTC, ASA):** sponsored, affiliate, paid or gifted content is clearly disclosed.
- **Substantiation:** "best", "#1", "guaranteed" and similar have evidence behind them.
- **Privacy:** nothing implies collecting data without consent.
- **Competitors:** mentions are factual and don't disparage.
- **Disclaimers:** performance claims carry the qualification they need.

## High: medium, plus whichever apply

- **Endorsements (FTC, ASA/CAP):** testimonials and material connections disclosed; before-and-after claims given context.
- **Medical (HIPAA):** no identifiable patient information, no promised outcomes, no advice that needs a licensed professional. Health claims are qualified ("may", "can help"), never "will cure".
- **Financial (FINRA, SEC, FCA):** no guaranteed returns or unqualified forecasts; "past performance does not guarantee future results" where relevant; investment content carries a disclaimer.
- **Health products (FDA):** no unapproved drug or supplement claims; structure/function claims carry their disclaimer; no hint of clinical proof without a cited study.
- **Privacy (GDPR, CCPA):** consent and opt-out are mentioned where personal data is involved.
- **Legal:** no absolute liability waivers, no unqualified legal advice, every statistic attributed.

## By industry

| Industry | Pay attention to |
|---|---|
| Finance, fintech | FINRA, SEC and FCA advertising rules |
| Healthcare | HIPAA, FDA health claims |
| Health, wellness | FDA structure/function claims |
| Pharmaceutical | FDA drug advertising rules, strictly |
| Legal services | No unqualified advice; jurisdiction disclaimers |
| Insurance | State advertising rules; no guaranteed coverage |
| Supplements | DSHEA structure/function rules |
| Crypto, web3 | SEC and FCA crypto promotion rules; no guaranteed returns |
| Real estate | RESPA, fair housing advertising |

If the request itself asks for a claim that can't be made, such as guaranteed returns, don't write it in softened form. Leave it out, say why, and write the strongest honest version.

## Report

Save as `compliance.json`:

```json
{
  "passed": false,
  "compliance_score": 0.8,
  "frameworks_checked": [],
  "required_disclosures": ["exact text to add"],
  "flagged_phrases": [{"phrase": "exact text", "framework": "", "reason": "", "severity": "blocking | advisory", "suggested_replacement": ""}],
  "reviewer_notes": "plain summary"
}
```

It fails if any phrase is blocking, a required disclosure is missing from the text, or the score is under 0.80 (0.85 for `high`). On a failure, revise once with these fixes, then review the new version. If it still fails, deliver it marked **not cleared for publishing**, with the reasons.
