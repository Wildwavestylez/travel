# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41111
- Phase: PUBLISHED
- Last confirmed operation: V5 publication and exact Neon Production read-back passed for 41111 (2026-12-09)
- Last fully published postcode: 41111
- Supabase targeted read-back: PASS (source row ID 9528; status validated; data_version 1; 6 facts; all 7 languages 6/6; no null/incomplete locations or missing sources)
- Neon target: neondb.public.czechia_cap_records
- Neon targeted read-back: PASS (exactly one row; source_record_id 9528; workflow_status published; content_version 5; record.postcode 41111; JSONB source-to-target equality PASS; 6 facts; all 7 languages 6/6)
- Muse authorization: CONTINUE TO NEON for exact postcode 41111 received (2026-12-09)
- Next expected postcode: 41112 (sequence.json)
- Exact next action: report 41111 publication complete and wait for Muse's explicit instruction before starting another postcode.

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
