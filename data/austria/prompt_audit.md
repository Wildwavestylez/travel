# AUSTRIA — LEGACY AUDIT PROMPT RETIRED

The Austrian workflow has been unified with the Czech content/research methodology and the Slovak low-overhead publication model.

**This file is retained only for compatibility with existing links. It is not an active workflow stage and must not be used to insert a separate audit gate between rework and publication.**

For every Austrian postcode, perform the complete research, geographic verification, source verification, editorial review, seven-language translation review, location completion, schema validation and final self-check inside the single execution defined by:

- `data/austria/prompt_rework.md`
- `data/austria/schema.json`
- `data/austria/COUNTRY_PROFILE.md`
- `data/austria/CONTENT_STANDARD.md`

The main assistant is responsible for that full record-level self-check and exact GitHub record/index read-back. Muse is a workflow coordinator, not a second content or database auditor. Muse receives only a concise status report and never receives JSON or `facts[]`.

After a PASS, the record and matching `database_index.json` entry remain `validated`. Publication requires Muse's explicit instruction `WORKFLOW: CONTINUE TO NEON` for the exact postcode and follows only:

- `data/austria/prompt_muse.md`
- `data/austria/Prompt_neon.md`
- `data/austria/WORKFLOW_CHECKPOINT.md`

Do not skip full rework because a record was previously `validated`, `published` or V5. Do not publish without the exact Muse instruction. Do not use this retired file to re-audit or delay a record that has already passed the complete self-check in `prompt_rework.md`.
