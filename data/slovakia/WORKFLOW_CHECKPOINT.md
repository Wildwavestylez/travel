# SLOVAKIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Slovak postcode workflow. GitHub is the canonical editorial archive; Neon is the production runtime. Never store JSON, facts, translations, source lists, credentials or research notes here.

## Current state

- Current postcode: not initialized
- Phase: IDLE
- Sequence index: not initialized
- Standard batch size: 5 postcodes
- Published postcodes in current batch: 0/5 (batch not initialized)
- Previous published postcode: not initialized
- Next sequence item: determine from current `data/slovakia/sequence.json` and persisted record/Neon status before starting
- GitHub record status: not checked
- Database Viewer index status: not checked
- Neon publication status: not checked
- Last confirmed operation: none recorded
- Exact next action: load the current Slovak prompts, schema, sequence, checkpoint and exact candidate record; verify its state before rework or publication.

## Allowed phase values

- IDLE
- REWORK_IN_PROGRESS
- GITHUB_VALIDATED
- NEON_PUBLICATION_PENDING
- PUBLISHED
- BLOCKED

These checkpoint labels do not replace GitHub JSON `status` values (`placeholder`, `validated`, `published`) or Neon `workflow_status` values.

## Full-rework scope — applies to every sequence item

- Every postcode in the user-authorized rework run must receive a complete rework, even when its GitHub record or `database_index.json` already says `published` and/or `data_version = 5`. Previous publication metadata never authorizes skipping or shortening rework.
- After successful full rework, the GitHub working record and matching index entry are `validated`, regardless of their prior status. Preserve the existing `data_version` until the exact Muse-authorized Neon publication.
- During Neon publication, if the exact existing Neon row contains an older or otherwise different payload, replace it in place with the newly prepared current V5 payload. A prior Neon `workflow_status = 'published'` is not a reason to retain stale content. Skip the write only when the exact complete row already matches the prepared payload and targeted read-back passes.

## Update rules

- Maintain this one file; do not create one checkpoint per postcode.
- Update it at every safe milestone in `prompt_rework.md` and `Prompt_neon.md`.
- Before starting each postcode, read this checkpoint and the current `sequence.json`. Follow its single ordered `sequence[]` array exactly.
- Standard batch size is five postcodes. Process one postcode at a time in the exact sequence order. After each confirmed PUBLISHED result, advance only one sequence item. Stop after the fifth published postcode in the current batch and wait for the user's next batch instruction. Never skip, sort independently, infer or invent sequence positions.
- `REWORK_IN_PROGRESS`: rework is underway; no completion claim.
- `GITHUB_VALIDATED`: full rework, all seven languages, all complete non-null fact locations, schema validation, exact GitHub record save/read-back and matching `database_index.json` update/read-back have passed. Neon has not yet been published.
- `NEON_PUBLICATION_PENDING`: Muse has explicitly issued `WORKFLOW: CONTINUE TO NEON` for the exact postcode and publication is in progress.
- `PUBLISHED`: Neon targeted read-back confirms exactly one correct row with `workflow_status = 'published'`, JSON `record.status = 'published'`, `record.data_version = 5`, and exact expected record content; GitHub record and Database Viewer index are also confirmed as published.
- `BLOCKED`: any unresolved content, geographic, schema, translation, GitHub, index or Neon issue. Record the precise blocker and safe next action.
- Rework never sets a record to `published` or changes `data_version`. Only the exact Muse publication instruction permits the V5/published operation described in `Prompt_neon.md`.
- Never mark a phase complete based only on chat text, timeout, spinner or attempted write. Confirm with the relevant exact GitHub or Neon read-back.
- If an operation may have succeeded before interruption, inspect the exact affected file/row before retrying. Never repeat an UPDATE or INSERT blindly.
- After `PUBLISHED`, wait for Muse's next-postcode instruction; do not begin another postcode automatically.
- Do not modify schema, Content Standard, Country Profile, sequence, database schema, RLS or indexes as part of checkpoint maintenance.
- Keep this file short and do not store record content.

## Recent confirmed history

- No Slovak workflow milestones have been initialized in this checkpoint yet. Do not infer prior completion from this line; verify the current sequence and persisted records before choosing the first item.
