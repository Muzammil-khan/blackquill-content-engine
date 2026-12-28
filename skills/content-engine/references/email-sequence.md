# Email sequence

Work out: the goal (nurture, launch, onboarding, re-engagement or win-back), how many emails (5 if not given), the audience, the product or offer, and any change of tone. Load the brand.

Plan the arc first. Each email has one job and assumes the one before it was read, but still makes sense if it wasn't. Set delays to suit the goal: onboarding is dense early, nurture is spread out, a launch tightens towards its date.

For each email:

- number, send day and delay
- purpose: its job in the sequence
- subject line, under 60 characters
- preview text, 40 to 90 characters, adding to the subject instead of repeating it
- body, in the brand voice
- one CTA: the button text and where it leads
- any personalization tokens, such as `{{first_name}}`, that the user's email tool must fill

Then add a short note on why the sequence is built this way, and what should take someone out of it (they bought, replied or unsubscribed).

Don't use false urgency, a fake "Re:" or an invented deadline. Marketing emails need an unsubscribe link and a postal address in most markets; remind the user if their tool doesn't add them.

Save as `.blackquill/runs/<date>-<slug>/sequence.md`, run `bq.py check` on it for banned phrases and claims (ignore its length warning), and do one QA pass over the whole sequence. To redo one email, keep its purpose and place, and write it fresh.
