# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41113
- Phase: PUBLISHED
- Last fully published postcode: 41113
- Target Supabase row: ID 9530; country_code CZ; postal_code 41113; status validated; data_version 1
- Neon Production: project Europe Explorer (`dry-rain-69965329`), default branch `production`, database `neondb`, table `public.czechia_cap_records`
- Publication: exact source row 9530 inserted as postcode 41113; `source_record_id=9530`; `content_version=5`; `workflow_status=published`.
- Mandatory Neon targeted read-back: exactly one matching row; postcode and record.postcode 41113; source_record_id 9530; V5/published metadata correct; JSONB MD5 identical to Supabase source (`459db26ea22ac28d8954c265b33b9aa1)); 11 facts; cs/de/en/es/fr/it/nl each 11. All checks PASS (2026-12-09).
- Geographic reference: RÚIAN nationwide inventory updated 2026-12-01; 41113 has 546 address points, municipality/municipal part Třebenice. Official Česká pošta confirms branch 41113 at Sokolská 87, Třebenice.
- Sequence: Ústecký kraj – řada 41xxx; previous 41112; published 41113; next 41114. Wait for Muse's explicit instruction before processing another postcode.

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

- 41112: last fully published postcode before this workflow.
- 41113: rework completed and Supabase row 9530 validated on 2026-12-09. Fresh scope review retained 10 verified facts and added the 2025 RAF memorial park fact; all seven language sets completed to 11 aligned facts. The previous 20-fact content was reduced to 11 because the old translations covered only the first 10.
- 41113: V5 publication completed on 2026-12-09. One insert into Neon Production; exact targeted read-back confirmed all required fields and source-to-target JSONB equality. No other postcode or country was touched.
