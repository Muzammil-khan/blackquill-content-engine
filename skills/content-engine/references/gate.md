# The gate

The gate is the part of the review that isn't a matter of taste. Reading a draft and feeling sure it is clean isn't a check: a banned phrase hides easily in good writing, and nobody can judge 3,000 characters by eye. So look each thing up, and write down what you found.

Check the saved file, not your memory of it. Load the brand profile, the brief, the playbook, and the latest fact check and QA report if there are any.

## 1. Phrases

Search the file, ignoring case, for every entry in the brand's `banned_phrases` and `forbidden_claims`, one by one. Use your search tool if you have one; otherwise go through the text line by line for each entry.

- Match whole words: banning "AI" doesn't flag "said".
- Straight and curly quotes and apostrophes count as the same, and so does a phrase split over two lines. When an entry has an apostrophe, search for the part without it too.
- Any match **blocks**. A reworded version of a banned phrase or claim is a critical QA issue, which also blocks.

## 2. Length

Compare the text with the playbook's `min_length` and `max_length`, in its `unit`.

- **How to count:** use a counting tool or command if one is available, counting characters and not bytes. A search tool that counts matches works too: a multiline search for `[\s\S]` in count mode gives the number of characters. Count only what gets published, without file headers or notes, and leave HTML tags out of a word count. Spaces, line breaks, emoji and hashtags count as characters.
- **If you can't count exactly:** don't state a number as fact. Tell the user it is an estimate, and when the text is within 10% of a hard limit, shorten it until it is clearly under.
- Over the maximum **blocks** when the playbook has `hard_limit`, and is a warning otherwise. Under the minimum is a warning.
- In an X thread, each numbered post has its own limit of 280 characters, its number included. Count every post. One over the limit **blocks**.

## 3. Facts

- A claim marked `hallucinated` **blocks**.
- The fact-check score is verified claims divided by all claims. Under 0.6 is a warning: source, soften or cut the rest.

## 4. Quality score

Add the QA scores that aren't `null` and divide by how many there are. Write the sum out, such as `6.75 / 8 = 0.84`, so it can be checked. Don't round up to reach the bar: 0.796 is below 0.80.

| Brand's `compliance_sensitivity` | Score needed |
|---|---|
| `standard` | 0.75 |
| `medium` or `custom` | 0.80 |
| `high` | 0.85 |

If the user asked for a stricter bar, use theirs. These **block**: a score below the bar, a `pillar_coverage` under 0.5, and any critical issue.

## 5. Warnings

- No call to action, when the brief's `objective` is `generate_leads`, `drive_traffic` or `announce`
- More than five words of four or more letters in ALL CAPS, not counting text in square brackets
- Em dashes. Keep only those no other punctuation can replace
- Placeholders the user must fill, such as `[PLACEHOLDER: ...]` or `[link]`. List them

## Record it

Save as `gate_v1.json`, or `gate_final.json` for the final text:

```json
{
  "passed": false,
  "phrases_searched": 9,
  "length": {"value": 1240, "unit": "chars", "counted_with": "tool | estimate"},
  "fact_check_score": 0.8,
  "overall_score": 0.78,
  "score_sum": "6.24 / 8",
  "required_score": 0.8,
  "blocking": ["Quality score 0.78 is below 0.80; weakest: engagement, cta_effectiveness"],
  "warnings": []
}
```

`passed` is true only when `blocking` is empty. Leave out the parts that don't apply, such as the scores on a quick piece. A blocked draft goes back for revision. Never change a score, a claim's status or a count to get past the gate.
