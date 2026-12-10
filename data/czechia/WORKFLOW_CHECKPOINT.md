# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 43143
- Phase: PUBLISHED
- Last fully published postcode: 43143.
- Supabase target: ID 9607; country_code CZ; postal_code 43143; status validated; data_version 4; 6 facts.
- Sequence: previous 43141; current 43143; next 43144 (verified in sequence.json; exact occurrence and order confirmed).
- Postal administration: Czech Post branch 43143 at Hrušovany č.p. 15; district null; county Chomutov; state Ústecký kraj.
- RÚIAN 2026-11-30 inventory: 117 address points; municipality Hrušovany; parts Hrušovany and Vysočany.
- Rework PASS: 43143 – 6 facts; all 7 language sets complete and ID/order aligned; all 6 fact locations complete; 0 null/missing/incomplete locations; schema PASS; targeted Supabase read-back PASS.
- RÚIAN 2026-11-30 batch scope: 43004 – 552 addresses in Chomutov; 43101 – 529 in Spořice; 43102 – 281 in Málkov (Lideň, Vysoká, Zelená); 43111 – 4,371 across Jirkov, Otvice, Pesvice, Vrskmaň, Vysoká Pec and Všestudy; 43114 – 418 in Strupčice (Hošnice, Okořín, Strupčice, Sušany).
- Batch coverage: 43004 – Březenecká experimental housing, 1965 master plan, mosaic at Krystal, cinema Evropa; 43101 – Spořice church, Christ the Saviour column, wartime history and archaeology; 43102 – Lideň and Vysoká chapels, Zelená monuments, lime tree and Skřivánčí vrch lookout; 43111 – Jirkov, Březenec, Jindřišská, Vinařice, Otvice, Všestudy, Drmaly, Pyšná, Nový Žeberk, Pesvice and Zaječice.
- Coverage: Hrušovany medieval and early modern history, vanished castle and church, St Roch statue, Hans Kudlich memorial and 1675 wayside shrine; Vysočany lost settlement, St Wenceslas church and 1795 Marian column.
- Muse authorization: WORKFLOW: CONTINUE TO NEON issued for exact postcode 43143 after rework PASS and Supabase read-back.
- Neon publication: exactly one V5 INSERT for postcode 43143 and source_record_id 9607; workflow_status published; content_version 5; source timestamps preserved.
- Neon targeted read-back: exactly one matching row; 6 facts; 7 languages; 6 complete locations; exact full JSONB source-to-target equality PASS; created_at and updated_at equality PASS.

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

- 43143: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9607; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43141: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9606; workflow_status published; content_version 5; 7 facts; 7 languages; 7 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43132: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9605; workflow_status published; content_version 5; 7 facts; 7 languages; 7 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43121: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9604; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43115: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9603; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43114: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9602; workflow_status published; content_version 5; 9 facts; 7 languages; 9 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43111: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9601; workflow_status published; content_version 5; 12 facts; 7 languages; 12 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43102: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9600; workflow_status published; content_version 5; 10 facts; 7 languages; 10 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43101: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9599; workflow_status published; content_version 5; 5 facts; 7 languages; 5 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43004: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9598; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43003: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9597; workflow_status published; content_version 5; 6 facts; 7 languages; 6 complete locations; source timestamps preserved; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.

- 43001: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9596; workflow_status published; content_version 5; 15 facts; 7 languages; 15 complete locations; source timestamps preserved to microsecond precision; exact full JSONB equality and timestamp equality PASS. Checkpoint PUBLISHED. 2026-12-10.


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
