# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41112
- Phase: PUBLISHED
- Last fully published postcode: 41111
- Target Supabase row: ID 9529; country_code CZ; postal_code 41112; database status remains validated; data_version 1
- Geographic reference: RÚIAN nationwide inventory updated 2026-12-01; 41112 has 373 address points, municipality Čížkovice, municipality part Čížkovice
- Sequence: Ústecký kraj – řada 41xxx; previous 41111; current 41112; next 41113
- Rework instruction: Muse explicitly authorized rework for exact postcode 41112 (2026-12-09)
- Rework completed (2026-12-09): added five individually researched heritage facts to the existing record: the Baroque bell tower and four separate saint sculptures (St Anthony of Padua, St Wenceslas, St Joseph, St Jude Thaddeus). Municipal history and NPÚ evidence support the group and individual object positions; map pins use approximate accuracy where the register gives relative placement rather than precise coordinates.
- Final validation (2026-12-09): 9 facts; all 7 languages (cs, de, en, es, fr, it, nl) contain 9 aligned translations; JSON Schema PASS; locations 0 null, 0 missing, 0 incomplete.
- Supabase: exact targeted read-back PASS for row ID 9529, country_code CZ, postcode 41112, status validated, data_version 1. No other row changed.
- Neon Production publication (2026-12-09): V5 insert completed in `neondb.public.czechia_cap_records`; `source_record_id=9529`; `workflow_status=published`; `content_version=5`. Exact targeted read-back PASS: one row, postcode 41112, record.postcode match, JSONB source-to-target equality PASS, 9 facts and all 7 language sets 9/9.
- Exact next action: wait for Muse's next postcode instruction; do not start 41113 autonomously.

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
