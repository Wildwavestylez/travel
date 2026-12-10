# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41901
- Phase: PUBLISHED
- Last fully published postcode: 41901.
- Supabase target: ID 9595; country_code CZ; postal_code 41901; status validated; data_version 1; updated_at 2026-12-10 02:26:03.135918+00.
- Sequence: previous 41804; current 41901; next 43001 (verified in sequence.json; exact occurrence and order confirmed).
- Postal administration: Czech Post office 41901 at Osecká 1531, Duchcov; district null; county Teplice; state Ústecký kraj. Geographic scope: municipalities Duchcov and Mikulov. RÚIAN inventory 2026-11-30 confirms 1,607 address points across the two municipal parts Duchcov and Mikulov.
- Rework PASS: 13 facts; all 7 language sets complete and ID/order aligned; all 13 fact locations complete; 0 null/missing/incomplete locations; schema and controlled enums PASS.
- Coverage: Duchcov Chateau and Casanova; Annunciation church and Reiner fresco pavilion; medieval town and fortifications; Mikulov silver mining and Lehnschafter mine; St Nicholas Church; Mikulov railway tunnel and Moldava mountain railway; Buky na Bouřňáku nature monument; Duchcov Viaduct and the 1931 hunger march; St Barbara's Chapel and Casanova burial tradition; Art Nouveau Evangelical Church and Owl Tower; HIKO / Children's Vehicle Factory industrial heritage.
- Geographical quality: new viaduct fact points to the relocated memorial in the chateau park, not the original bridge location; the St Barbara chapel and Owl Tower use verified GPS points; the former HIKO/TDV factory uses an approximate representative point for its historic industrial site. Existing Mikulov tunnel location type normalized to railway_heritage_site.
- Muse authorization: WORKFLOW: CONTINUE TO NEON explicitly issued for exact postcode 41901 under the user's instruction after rework PASS and Supabase read-back.
- Neon publication: exactly one V5 INSERT for postcode 41901 and source_record_id 9595; workflow_status published; content_version 5; source timestamps preserved.
- Neon targeted read-back: exactly one matching row; 13 facts; 7 languages; 13 complete locations; exact full JSONB source-to-target equality PASS; created_at and updated_at equality PASS.

## Allowed phase values

- IDLE
- REWORK_IN_PROGRESS
- SUPABASE_VALIDATED
- NEON_PUBLICATION_PENDING
- PUBLISHED
- BLOCKED

These checkpoint labels do not replace Supabase status=validated or Neon workflow_status=published.

## Update rules

- Maintain this one file; do not create one checkpoint per postcode.
- Update it at every safe milestone in prompt_rework.md and Prompt_neon.md.
- Only after exact Neon read-back passes, set PUBLISHED and update the last fully published postcode.
- On any unresolved issue, set BLOCKED and record the precise blocker and safe next action.
- Never mark a phase complete based only on chat text, timeout, spinner or attempted write; confirm with targeted database read-back.
- If an operation may have succeeded before interruption, inspect the exact row before retrying. Never repeat an INSERT blindly.
- After PUBLISHED, follow Muse's next-postcode instruction; do not begin another postcode automatically.
- Do not modify schema, Content Standard, sequence, database schema, RLS or indexes as part of checkpoint maintenance.
- Keep this file short and do not store record content.

## Recent publication history

- 41901: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9595; workflow_status published; content_version 5; 13 facts; 7 languages; 13 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41804: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9594; workflow_status published; content_version 5; 14 facts; 7 languages; 14 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41801: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9593; workflow_status published; content_version 5; 12 facts; 7 languages; 12 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41781: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9592; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41772: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9591; workflow_status published; content_version 5; 7 facts; 7 languages; 7 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.


- 41771: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9590; workflow_status published; content_version 5; 12 facts; 7 languages; 12 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.


- 41762: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9587; workflow_status published; content_version 5; 7 facts; 7 languages; 7 complete locations; source timestamps preserved to millisecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41761: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9586; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved to millisecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.

- 41757: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9585; workflow_status published; content_version 5; 4 facts; 7 languages; 4 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41754: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9584; workflow_status published; content_version 5; 14 facts; 7 languages; 14 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41753: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9583; workflow_status published; content_version 5; 10 facts; 7 languages; 10 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41752: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9582; workflow_status published; content_version 5; 7 facts; 7 languages; 7 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41742: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9581; workflow_status published; content_version 5; 15 facts; 7 languages; 15 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41741: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9580; workflow_status published; content_version 5; 12 facts; 7 languages; 12 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41731: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9579; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41725: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9578; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41724: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9577; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41723: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9576; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41722: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9575; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41713: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9574; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41712: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9573; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41705: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9572; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
