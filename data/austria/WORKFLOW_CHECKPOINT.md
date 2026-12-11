# AUSTRIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Austria PLZ workflow. GitHub is the canonical editorial archive; Neon is production. Never store JSON, facts, translations, source lists, credentials or research notes here.

## Current state

- Current PLZ: not initialized
- Phase: IDLE
- Sequence index: not initialized
- Canonical sequence: 2,234 unique four-digit geographic PLZ, 1010–9992
- Standard batch size: 5 PLZ
- Published PLZ in current batch: 0/5 (batch not initialized)
- Previous published PLZ: not initialized
- Next sequence item: 1010 when the user starts the first batch; verify against current sequence before use
- GitHub record/index status: not checked for the active item
- Neon publication status: not checked for the active item
- Austria Neon target: `public.austria_cap_records` is proposed; live table existence/schema must be verified before first publication
- Last confirmed operation: workflow documentation only; no Austria Neon writes or DDL
- Exact next action: load current Austria schema, country profile, content standard, rework prompt, Muse prompt, Neon prompt, sequence and checkpoint; verify the exact first record before beginning rework.

## Allowed phase values

- IDLE
- REWORK_IN_PROGRESS
- GITHUB_VALIDATED
- NEON_PUBLICATION_PENDING
- PUBLISHED
- BLOCKED

These checkpoint labels do not replace GitHub JSON `status` values (`placeholder`, `validated`, `published`) or Neon `workflow_status`.

## Full-rework scope — no prior-status exemptions

- Every user-authorized sequence item receives a complete rework, including records previously marked `validated`, `published` or V5.
- Previous GitHub status, `data_version` or an existing Neon published row never authorizes skipping or shortening rework.
- After complete rework and the full record-level self-check, set the GitHub record and matching index entry to `validated`; preserve `data_version` until exact Muse publication authorization.
- Rework includes the complete self-check. There is no separate final audit stage.
- If an existing Neon row is older/different, publication updates that exact same-postcode row in place. Skip a write only when the complete expected payload already matches and targeted read-back passes.

## Update rules

- Maintain this one checkpoint file; do not create one per PLZ.
- Before each PLZ, read this checkpoint and the current `sequence.json`. Follow its exact `sequence[]` order; do not infer missing codes numerically.
- Process one PLZ at a time. Standard batch size is five. After each confirmed PUBLISHED, advance exactly one sequence position. Stop after the fifth published PLZ and wait for the user's next batch instruction.
- `REWORK_IN_PROGRESS`: full rework underway; no completion claim.
- `GITHUB_VALIDATED`: complete rework/self-check, all seven languages and IDs aligned, all fact locations complete/non-null, schema/content checks PASS, exact GitHub record save/read-back PASS and matching `database_index.json` update/read-back PASS. Neon not yet published.
- `NEON_PUBLICATION_PENDING`: Muse issued exact `WORKFLOW: CONTINUE TO NEON — PLZ XXXX`; publication in progress.
- `PUBLISHED`: Neon targeted read-back confirms exactly one correct row, `workflow_status=published`, JSON `record.status=published`, `record.data_version=5`, matching postcode and complete JSONB payload; GitHub record and index are also confirmed published.
- `BLOCKED`: any unresolved postal eligibility, geographic, content, source, translation, schema, GitHub, index or Neon issue. Record the precise blocker and safe next action.
- Rework never sets a record to `published` or changes `data_version`. Only exact Muse authorization permits the V5/published operation in `Prompt_neon.md`.
- Never mark a phase complete based only on chat text, spinner, timeout or attempted write. Confirm with exact GitHub/Neon read-back.
- If an operation may have succeeded before interruption, inspect the exact affected file/row before retrying. Never repeat an UPDATE or INSERT blindly.
- After PUBLISHED, wait for Muse's next-postcode instruction; do not begin another postcode automatically.
- Do not modify schema, Content Standard, Country Profile, sequence, Neon schema, RLS or indexes as part of checkpoint maintenance.
- Keep this file short and do not store record content.

## Confirmed history

- 2026-12-11: Austria workflow architecture selected: GitHub working archive → Muse coordination → Neon production. No Supabase use. Documentation unified; sequence and records untouched. Neon Austria table not yet created or verified.
