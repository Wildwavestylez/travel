# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41131
- Phase: BLOCKED
- Last fully published postcode: 41121
- Target Supabase row: ID 9539; country_code CZ; postal_code 41131; status validated; data_version 1.
- Sequence: previous 41121; current 41131; next 41132. Do not advance while blocked.
- Supabase targeted read-back: PASS; exact content equality PASS; schema PASS; 7 facts; all 7 language sets 7/7; 0 null/missing/incomplete locations; 0 missing fact/location source links; 0 duplicate root sources; access point verified.
- Rework additions confirmed in Supabase: protected former coaching inn at Velemín 1; Velemín/Bílý Újezd population and language history including late-19th-century railway construction, German-language schooling, 1938–1945 annexation, post-war expulsion and resettlement. Existing Mannstein hill story retained.
- Neon Production contains exactly one row for postcode 41131/source_record_id 9539: workflow_status published, content_version 5, record.postcode 41131. Its current record has 5 facts and all seven language sets 5/5; exact JSONB equality against the current 7-fact Supabase source is FAIL. created_at preserved; updated_at no longer matches after source rework.
- One Neon INSERT already exists from the earlier publication attempt; never repeat it. No Neon overwrite, update or deletion has been performed.
- Neon publication status: BLOCKED because the existing published V5 row contains the older 5-fact record and conflicts with the current validated 7-fact Supabase source. Prompt_neon.md forbids automatic overwrite or destructive upsert.
- Exact safe next step: await explicit safe repair instructions for the existing Neon V5 conflict. Do not alter Neon, repeat INSERT, or start 41132.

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

- 41119: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9536; JSONB equality and source timestamp preservation PASS.
- 41120: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9537; workflow_status published; content_version 5; complete JSONB source-to-target equality PASS.

## Publication history

- 41112: last fully published postcode before the 41113 workflow.
- 41113: rework completed, Supabase validated, V5 published to Neon Production, and exact Neon read-back passed on 2026-12-09.
\n- 41115: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9532.
- 41118: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9535; JSONB equality and source timestamp preservation PASS.
- 41117: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9534; JSONB equality and source timestamp preservation PASS.
- 41116: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9533; JSONB equality and source timestamp preservation PASS.
