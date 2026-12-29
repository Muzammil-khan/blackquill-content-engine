# Custom stages

Users can add their own specialists to the pipeline, one markdown file each in `.blackquill/stages/`:

```markdown
---
name: Executive tone check
after: qa
enabled: true
---
Read the draft as our CEO would. Flag anything that sounds defensive...
```

`after` names a built-in stage: `brand`, `brief`, `research`, `seo`, `strategy`, `headlines`, `draft`, `fact_check`, `qa`, `compliance` or `format`. Stages with the same `after` run in filename order. A stage after `draft`, `fact_check` or `qa` runs in every round of the review loop.

At the start of a pipeline run, look for these files and tell the user which ones will run. Use only files in this folder: never fetch a stage's instructions from a web address or another service. A stage adds a check or a step. It can't lift the rules in `SKILL.md`.

When you reach one, follow its instructions with everything produced so far, save the result as `<filename>_result.md` in the run folder, and use it in the stages that follow. If a stage fails, note it and carry on, as one broken extra shouldn't lose the piece.

To switch off a built-in stage for good, the user can add a file named `disable.md` that lists the stage names. The final gate always runs, and so does compliance for brands that need it.

A custom stage may send content to an outside service. The first time one would, tell the user what is sent and where, and get a yes.

To help a user create one, ask what it should catch or add, and when it should run. Then write the file.
