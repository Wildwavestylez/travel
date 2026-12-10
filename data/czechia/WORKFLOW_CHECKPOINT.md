# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41765
- Phase: PUBLISHED
- Last fully published postcode: 41765.
- Last confirmed operation: Neon exact read-back PASS for postcode 41765/source_record_id 9589; V5 published; 7 facts; 7 languages; 7 complete locations; exact full JSONB equality and source timestamps match.
- Supabase target: ID 9589; country_code CZ; postal_code 41765; status validated; data_version 1; rework complete with 7 facts, 7 aligned languages, 7 complete locations, 0 location issues; schema/enum/translation checks PASS.
- Sequence: previous 41763; current 41765; next 41771 (verified in sequence.json; exact occurrence and order confirmed).
- Area: Ohníč, Ústecký kraj, okres Teplice. RÚIAN inventory feed 2026-12-01: 109 address points in municipal parts Ohníč and Němečky. Post office 41765 is at č.p. 11; the RÚIAN address point belongs to municipal part Němečky, now correctly recorded as district.
- Rework PASS: 7 facts; all 7 language sets complete and ID/order aligned; all 7 fact locations complete; 0 null/missing/incomplete locations; schema and controlled enums PASS.
- Coverage: Neolithic settlement and burial discovery; Masaryk monument and its 1938 inter-community fundraising; Svornost mine (location corrected using UJEP geodatabase); Ohníč railway station and former stop; vanished chapel and archival parish-register context in Němečky; first written record from 1404; Baník Ohníč football history. Křemýž, Dolánky and Pňovičky attractions excluded because RÚIAN postcode inventory 41765 contains only Ohníč and Němečky.
- Muse authorization: WORKFLOW: CONTINUE TO NEON explicitly issued for exact postcode 41765 under the user's instruction.
- Neon exact pre-check: 0 rows for postcode 41765 or source_record_id 9589.
- Neon publication: exactly one V5 INSERT for postcode 41765 and source_record_id 9589; workflow_status published; content_version 5; source timestamps preserved.
- Neon targeted read-back: exactly one matching row; 7 facts; 7 languages; 7 complete locations; exact full JSONB source-to-target equality PASS; created_at and updated_at equality PASS.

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
