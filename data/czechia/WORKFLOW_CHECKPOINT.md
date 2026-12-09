# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41112
- Phase: BLOCKED
- Last fully published postcode: 41111
- Target Supabase row: ID 9529; country_code CZ; postal_code 41112; database status remains validated; data_version 1
- Geographic reference: RÚIAN nationwide inventory updated 2026-12-01; 41112 has 373 address points, municipality Čížkovice, municipality part Čížkovice
- Sequence: Ústecký kraj – řada 41xxx; previous 41111; current 41112; next 41113
- Rework instruction: Muse explicitly authorized rework for exact postcode 41112 (2026-12-09)
- Recovery finding (2026-12-09): prior interrupted run did not persist a rework update. Exact Supabase read-back confirms the pre-existing 4-fact record is still present. Structural schema validation PASS; seven-language structure and fact-ID alignment PASS; locations currently 0 null, 0 missing and 0 incomplete. These checks do not complete the required two-phase content research/rework.
- Blocker: official municipal and NPÚ research surfaced omitted independent heritage items (including the listed bell tower and individual sculptures). Complete candidate verification, map placement, editorial updates and translations before any targeted Supabase update.
- Neon: untouched for 41112; no publication authorization.
- Exact next action: finish the two-phase research and candidate selection for Čížkovice, update the existing row only, validate all seven translations and schema, then targeted read-back; report and wait.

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
