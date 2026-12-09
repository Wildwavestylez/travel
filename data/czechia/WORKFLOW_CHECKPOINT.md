# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41115
- Phase: PUBLISHED
- Last fully published postcode: 41115
- Target Supabase row: ID 9532; country_code CZ; postal_code 41115; status validated; data_version 1
- Sequence: Ústecký kraj – řada 41xxx; previous 41114; current 41115; next 41116. Process only the postcode explicitly assigned by Muse.
- Rework for 41115 started 2026-12-09 after Muse instruction WORKFLOW: PUBLISHED for 41114. Sequence confirms 41115 immediately follows 41114; RÚIAN inventory associates it with Chodovlice, Dlažkovice, Děčany, Jenčice, Lkáň, Podsedice, Sedlec, Třebenice and Třebívlice.
- Last fully published postcode 41114: Neon V5/published and exact targeted read-back PASS; source_record_id 9531.
- Supabase 41115 exact-row read-back: PASS (one row, ID 9532, country CZ, postcode 41115, status validated, data_version 1, 16 facts, seven language sets 16/16, schema PASS, 0 null/missing/incomplete locations). Rework completed 2026-12-09; one verified omitted monument added: Baroque Chapel of St John of Nepomuk with balustrade in Třebívlice. Thematic candidate Muzeum českého granátu was excluded because its physical address is 41113, not 41115. Neon V5 publication completed 2026-12-09: one insert into neondb.public.czechia_cap_records; source_record_id 9532; workflow_status published; content_version 5; exact JSONB equality and targeted read-back PASS; created_at and updated_at preserved.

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
\n- 41115: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9532.\n