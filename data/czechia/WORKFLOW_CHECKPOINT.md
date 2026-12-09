# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41131
- Phase: BLOCKED
- Last fully published postcode: 41121
- Target Supabase row: ID 9539; country_code CZ; postal_code 41131; status validated; data_version 1.
- Sequence: previous 41121; current 41131; next 41132. Do not advance while blocked.
- Intended rework validation reported 7 facts and seven language sets 7/7, but a subsequent fresh targeted Supabase read shows only 5 facts (fact_001–fact_005) and all seven language sets 5/5. The intended two additions are not present in the current authoritative source row.
- Neon Production contains exactly one row for postcode 41131/source_record_id 9539: workflow_status published, content_version 5, record.postcode 41131. Its current content has 5 facts and seven language sets 5/5; exact JSONB equality with the current Supabase row is PASS. This does not satisfy the intended 7-fact rework and is not accepted as completed publication.
- One Neon INSERT was executed; never repeat it. No overwrite, update or deletion was performed.
- Trigger inspection shows only the existing map-point sync and updated_at triggers applicable to the table; no trigger named for the 41131 postcode range was found.
- Neon publication status: BLOCKED pending investigation of the discrepancy between the intended 7-fact rework/read-back and the current 5-fact Supabase source. Do not alter Neon or repeat the INSERT.
- Exact safe next step: investigate why the intended Supabase content did not remain persisted; verify the exact current Supabase row before any further write. After the source row is safely corrected and read-back confirms 7 facts/7 languages, separately resolve the existing Neon V5 row without destructive overwrite or duplicate insert. Await explicit safe repair instructions.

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
