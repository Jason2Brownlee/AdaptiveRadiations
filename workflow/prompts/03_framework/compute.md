# Decide whether computation would change the answer

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names compute. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Decide whether computation would change the answer.
Name the uncertainty that code could resolve and the observation that would change the conclusion. Prefer an exact hand check where sufficient. Set report.experiment true only for a useful executable verification, replication or experiment. Otherwise record why and omit the experiment branch. Keep consequential numerical examples testable even without a full experimental chapter. Consider a small existing model before inventing one. Distinguish showing how an update works from testing whether an interaction changes an outcome. Preserve a readable trace or pseudocode when informative even if no study is justified.

Finish when a bounded computation has a scientific purpose or the book can proceed without it.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
