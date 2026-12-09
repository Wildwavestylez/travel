# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41142
- Phase: REWORK_IN_PROGRESS
- Last fully published postcode: 41141
- Target Supabase row: ID 9543; country_code CZ; postal_code 41142; status validated; data_version 1.
- Sequence: previous 41141; current 41142; next 41143.
- Rework started: exact source row and sequence confirmed; shared RÚIAN inventory loaded from main (manifest feed updated 2026-12-01). Research and content work pending. 41134 is not present after 41133 in sequence.json and was not started.
- Supabase targeted read-back: PASS; exact content equality PASS; recursive schema validation PASS; 8 facts; all 7 language sets 8/8; 0 null/missing/incomplete locations; 0 unlinked fact/location sources; 0 duplicate root sources; CS/master match PASS.
- Rework additions: updated current 2026 bell restoration story (origin unconfirmed; possible Přísečnice stated as hypothesis only); representative point moved to Žitenice Castle. Confirmed Skalice belongs to PSČ 41201 and excluded it from 41141 facts.
- Neon Production: one INSERT for exact postcode 41141/source_record_id 9542; workflow_status published; content_version 5; record.postcode 41141; 8 facts; all 7 languages 8/8; exact JSONB equality PASS; targeted read-back PASS; source timestamps preserved.
- Publication status: PUBLISHED; no duplicate or conflicting row.
- Exact next step: proceed to 41142 according to sequence.json.
- Supabase targeted read-back: PASS; exact content equality PASS; recursive schema validation PASS; 8 facts; all 7 language sets 8/8; 0 null/missing/incomplete locations; 0 unlinked fact/location sources; 0 duplicate root sources; CS/master match PASS.
- Rework additions: Franz Kutscher biography corrected against Austrian and Czech parliamentary records; his lost memorial plaque in the St John Nepomuk chapel; Litochovice First World War memorial documented with municipal chronicle and 2019 newsletter. Representative place changed to St Matthew church.
- Neon Production: one INSERT for exact postcode 41133/source_record_id 9541; workflow_status published; content_version 5; record.postcode 41133; 8 facts; all 7 languages 8/8; exact JSONB equality PASS; targeted read-back PASS; source timestamps preserved.
- Publication status: PUBLISHED; no duplicate or conflicting row.
- Exact next step: proceed to 41134 according to sequence.json.
- Supabase targeted read-back: PASS; exact content equality PASS; recursive schema validation PASS; 7 facts; all 7 language sets 7/7; 0 null/missing/incomplete locations; 0 unlinked fact/location sources; 0 duplicate root sources; access point verified.
- Rework additions: Milešovka meteorological observatory and its long measurement history; Milešov manor farmyard and its 18th/19th-century development plus 1975 Páni kluci film location. Church fact enriched with NPÚ-documented 17th-century bell tower and its 1983 collapse.
- Muse authorization: self-issued WORKFLOW: CONTINUE TO NEON under the user's explicit conditional instruction; exact postcode 41132 only.
- Neon Production: one INSERT for exact postcode 41132/source_record_id 9540; workflow_status published; content_version 5; record.postcode 41132; 7 facts; all 7 languages 7/7; exact JSONB equality PASS; targeted read-back PASS; source timestamps preserved.
- Publication status: PUBLISHED; no duplicate or conflicting row.
- Exact next step: proceed to 41133 according to sequence.json.
- Supabase targeted read-back: PASS; exact content equality PASS; schema PASS; 7 facts; all 7 language sets 7/7; 0 null/missing/incomplete locations; 0 missing fact/location source links; 0 duplicate root sources; access point verified.
- Rework additions confirmed in Supabase: protected former coaching inn at Velemín 1; Velemín/Bílý Újezd population and language history including late-19th-century railway construction, German-language schooling, 1938–1945 annexation, post-war expulsion and resettlement. Existing Mannstein hill story retained.
- Neon Production exact existing row updated in place: one UPDATE, no INSERT/DELETE/duplicate. Exactly one row for postcode 41131/source_record_id 9539; workflow_status published; content_version 5; record.postcode 41131; 7 facts; all seven language sets 7/7; exact JSONB equality PASS; created_at preserved; updated_at synchronized to Supabase.
- Existing V5 row was safely updated in place under explicit user authorization. No new INSERT, duplicate, or DELETE.
- Neon publication status: PUBLISHED; UPDATE PASS; targeted read-back PASS; JSONB equality PASS.
- Exact next step: begin rework of 41132; do not skip sequence.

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

- 41141: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9542; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41133: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9541; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41132: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9540; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41131: existing Neon V5 row updated in place after explicit user authorization; UPDATE PASS; exact targeted read-back PASS; JSONB equality PASS; source_record_id 9539; created_at preserved; published 2026-12-09.

- 41112: last fully published postcode before the 41113 workflow.
- 41113: rework completed, Supabase validated, V5 published to Neon Production, and exact Neon read-back passed on 2026-12-09.
\n- 41115: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9532.
- 41118: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9535; JSONB equality and source timestamp preservation PASS.
- 41117: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9534; JSONB equality and source timestamp preservation PASS.
- 41116: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9533; JSONB equality and source timestamp preservation PASS.
