# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41114
- Phase: PUBLISHED
- Last fully published postcode: 41114
- Target Supabase row: ID 9531; country_code CZ; postal_code 41114; status validated; data_version 1
- Sequence: Ústecký kraj – řada 41xxx; previous 41113; current 41114; next 41115. Process only the postcode explicitly assigned by Muse.
- Rework and targeted Supabase read-back completed 2026-12-09. Final record contains 11 facts; all 7 language sets contain 11 matching fact IDs. Schema and location checks passed; no unresolved source references.
- RÚIAN nationwide address-point CSV feed updated 2026-12-01; 41114 is associated with Vlastislav. Supabase validated; Neon V5 publication and exact targeted read-back passed on 2026-12-09.
- Supabase read-back: PASS. Neon V5/published insert: PASS. Exact Neon read-back: PASS (one row; source_record_id 9531; JSONB equality; 11 facts; seven language sets 11/11).
- Next action: wait for Muse's explicit instruction. Do not start 41115 before Muse assigns it.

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

## Publication history

- 41112: last fully published postcode before the 41113 workflow.
- 41113: rework completed, Supabase validated, V5 published to Neon Production, and exact Neon read-back passed on 2026-12-09.
