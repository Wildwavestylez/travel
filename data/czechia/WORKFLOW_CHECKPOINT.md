# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41113
- Phase: REWORK_IN_PROGRESS
- Last fully published postcode: 41112
- Target Supabase row: ID 9530; country_code CZ; postal_code 41113; existing database status validated; data_version 1
- Geographic reference: RÚIAN nationwide inventory updated 2026-12-01; 41113 has 546 address points, municipality Třebenice, municipality part Třebenice
- Sequence: Ústecký kraj – řada 41xxx; previous 41112; current 41113; next 41114
- Rework instruction: Muse explicitly authorized rework for exact postcode 41113 (2026-12-09)
- Rework restarted from the beginning (2026-12-09, new conversation): exact row 9530 confirmed for 41113. Supabase currently reports status `validated`, but the checkpoint remains `REWORK_IN_PROGRESS` and records that discovery/thematic audit were unfinished. Treat all existing content as unverified working material; do not rely on prior-chat research or facts as completed. Do not downgrade the database status. Complete fresh research, rebuild the record, then update only this exact row after full validation.
- Neon remains untouched during this rework. Confirmed sequence position: 41112 → 41113 → 41114. Next action: fresh discovery and verification for 41113, then rebuild all facts/locations and seven languages, validate, update only row 9530 in Supabase, then targeted read-back.

## Allowed phase values

- IDLE
- REWORK_IN_PROGRESS
- SUPABASE_VALIDATED
- NEON_PUBLICATION_PENDING
- PUBLISHED
- BLOCKED

These checkpoint labels do not replace Supabase `status = validated` or Neon `workflow_status = published`.

## Update rules

- Maintain this one file; do not create one checkpoint per postcode.
- Update it at every safe milestone in `prompt_rework.md` and `Prompt_neon.md`.
- Only after exact Neon read-back passes, set `PUBLISHED` and update the last fully published postcode.
- On any unresolved issue, set `BLOCKED` and record the precise blocker and safe next action.
- Never mark a phase complete based only on chat text, timeout, spinner or attempted write; confirm with targeted database read-back.
- If an operation may have succeeded before interruption, inspect the exact row before retrying. Never repeat an INSERT blindly.
- After PUBLISHED, follow Muse's next-postcode instruction; do not select or begin the next postcode autonomously.
- Do not modify schema, Content Standard, sequence, database schema, RLS or indexes as part of checkpoint maintenance.
- Keep this file short and do not store record content.

## Recovery rule

A new chat must read this checkpoint and the relevant prompts, then verify the exact active postcode in Supabase and Neon when publication may have started. The checkpoint guides recovery; database read-back decides what actually happened.
