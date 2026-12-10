# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41731
- Phase: PUBLISHED
- Last fully published postcode: 41731.
- Supabase target: ID 9579; country_code CZ; postal_code 41731; status validated; data_version 1.
- Sequence: previous 41725; current 41731; next 41741 (verified in sequence.json; sequence/groups exact-set and uniqueness checks PASS).
- Area: Novosedlice, Ústecký kraj, okres Teplice; RÚIAN reference row: 581 address points, municipality and municipal part Novosedlice.
- Rework PASS: 8 facts; all 7 language sets complete and ID/order aligned; schema PASS; all 8 fact locations complete; 0 null/missing/incomplete locations; every fact has one allowed map_category.
- Coverage: St Valentine pilgrimage church and bell tower; Swiss Mill and Louisa Radziwill park; Purkert paper mill and local factories; railway and Teplice electric narrow-gauge tram; historical place names and Thirty Years' War; Baroque wayside shrine by cemetery; Anna/Bruno and Karl coal mines; historic school and Czech-language education movement.
- Supabase targeted read-back: PASS for exact row ID 9579; status validated; 8 facts; 7 language sets; 0 location issues; schema PASS.
- Neon exact pre-check: 0 rows for postcode 41731 or source_record_id 9579.
- Muse authorization: WORKFLOW: CONTINUE TO NEON explicitly issued in this conversation for exact postcode 41731 after all rework gates passed.
- Neon exact pre-check: 0 rows for postcode 41725 or source_record_id 9578.
- Neon publication: exactly one V5 INSERT for postcode 41731 and source_record_id 9579; workflow_status published; content_version 5; source timestamps preserved.
- Neon targeted read-back: exactly one matching row; 8 facts; 7 languages; 8 complete locations; exact full JSONB source-to-target equality PASS; source timestamps match to microsecond precision. Publication COMPLETE.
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

- 41731: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9579; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41725: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9578; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41724: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9577; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41723: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9576; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41722: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9575; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41713: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9574; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41712: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9573; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
- 41705: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9572; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
