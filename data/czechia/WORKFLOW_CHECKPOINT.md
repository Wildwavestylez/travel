# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41712
- Phase: PUBLISHED
- Last fully published postcode: 41712.
- Supabase target: ID 9573; country_code CZ; postal_code 41712; status validated; data_version 1.
- Sequence: previous 41705; current 41712; next 41713 (verified in sequence.json).
- RÚIAN reference: 859 address points; municipality Proboštov; municipality parts Proboštov and Přítkov; CSV SHA c1ba740d99660070e71719d8ebc35edbb3461007.
- Rework PASS: 11 facts; all 7 language sets complete and ID/order aligned; schema enums and structure PASS; all 11 fact locations complete; 0 null/missing/incomplete locations; every fact source is present in root sources.
- Repaired original coverage: medieval Proboštov and church/rectory; St Anthony chapel; Přítkov historic core; Vápenka quarry; Proboštovský pond. Conflicting first-attestation references normalized to centuries only (12th vs 14th century).
- New verified coverage: industrial growth and railway halt; bilingual school history; memorial sites for the world wars and Nazi occupation; protected oak on Na Pěnkavce; local-born graphic artist and geographer František Josef Havelka.
- Supabase targeted read-back: PASS for exact row ID 9573; status validated; 11 facts; 7 language sets; 0 location issues; all fact source URLs present in root sources.
- Neon exact pre-check: 0 rows for postcode 41712 or source_record_id 9573.
- Neon publication: exactly one V5 INSERT for postcode 41712 and source_record_id 9573; workflow_status published; content_version 5; source timestamps preserved.
- Neon targeted read-back: exactly one matching row; 11 facts; 7 languages; 0 location issues; exact full JSONB source-to-target equality PASS; timestamps match. Publication COMPLETE.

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

- 41503: Supabase rework validated; 6 facts; 7 languages; 0 location issues; exact targeted read-back PASS. Neon target absence confirmed before retry; authentication restored; one V5 INSERT; targeted read-back and JSONB equality PASS; source timestamps preserved; published 2026-12-09.

## Publication review notes

- 41181: user-authorized correction standardized the disputed first written mention to “13th century” in all seven languages. Supabase ID 9556 updated and validated; existing Neon V5 row updated in place; no INSERT, DELETE or duplicate; created_at preserved; targeted read-back and Supabase→Neon JSONB equality PASS; 2026-12-09.

- 41172: existing V5/published row confirmed in Neon Production; source_record_id 9553; exact targeted read-back PASS; JSONB equality PASS; source timestamps preserved; 10 facts; 7 languages; 0 location issues; 2026-12-09. Previous checkpoint phase was stale; no INSERT or UPDATE performed.

- 41184: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9559; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 10 facts; 7 languages; 2026-12-09.

- 41184: Supabase rework validated (11 facts, 7 languages, all locations complete), but existing Neon V5/published row has 10 facts and JSONB mismatch; HOLD, no write; awaiting user decision.

- 41185: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9560; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 8 facts; 7 languages; 2026-12-09.

- 41186: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9561; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 7 facts; 7 languages; 2026-12-09.

- 41187: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9562; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 11 facts; 7 languages; 2026-12-09.

- 41201: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9563; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 20 facts; 7 languages; 2026-12-09.

- 41301: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9564; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 16 facts; 7 languages; 2026-12-09.

- 41501: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9565; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 25 facts; 7 languages; 0 location issues; 2026-12-09.

- 41503: V5 published to Neon Production after authentication recovery; exactly one INSERT; targeted read-back PASS; source_record_id 9566; workflow_status published; content_version 5; JSONB source-to-target equality PASS; source timestamps preserved; 6 facts; 7 languages; 0 location issues; 2026-12-09.

## Publication history

- 41712: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9573; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.


- 41705: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9572; workflow_status published; content_version 5; 11 facts; 7 languages; 11 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.


- 41172: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9553; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 10 facts; 7 languages; 2026-12-09.

- 41173: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9554; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 7 facts; 7 languages; 2026-12-09.

- 41174: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9555; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 7 facts; 7 languages; 2026-12-09.

- 41181: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9556; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 9 facts; 7 languages; 2026-12-09.

- 41182: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9557; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 8 facts; 7 languages; 2026-12-09.

- 41183: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9558; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 7 facts; 7 languages; 2026-12-09.

- 41147: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9546; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41146: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9545; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41145: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9544; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

- 41142: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9543; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved; 2026-12-09.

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


## Active work — 41510

- Current postcode: 41510
- Phase: PUBLISHED
- Last fully published postcode: 41510
- Supabase source row: ID 9567, CZ/41510, status validated, data_version 1.
- Rework result: 7 facts; cs/de/en/es/fr/it/nl complete; schema PASS; zero missing/null/incomplete fact locations.
- Supabase targeted read-back: PASS.
- Muse authorization: explicit user-requested WORKFLOW: CONTINUE TO NEON for exact postcode 41510.
- Neon target: neondb.public.czechia_cap_records.
- Neon insert: PASS; exactly one row inserted for postcode 41510 and source_record_id 9567.
- Neon targeted read-back: PASS; workflow_status published; content_version 5; record.postcode 41510; exact JSONB source-to-target equality PASS; 7 language sets; 0 location issues.
- Source timestamps: created_at and updated_at preserved exactly.
- Last successful operation: Neon V5 published read-back PASS.
- Exact next step: wait for Muse/user instruction; do not begin another postcode automatically.
- Next expected postcode: 41701 (verified as next item in data/czechia/sequence.json).

## Active work - 41701
- Current postcode: 41701
- Phase: SUPABASE_VALIDATED
- Last fully published postcode: 41701
- Supabase target: ID 9568; country_code CZ; postal_code 41701; status validated; data_version 1.
- Neon pre-check: no row found for postcode 41701 or source_record_id 9568.
- Sequence: previous 41510; current 41701; next 41702 (verified in sequence.json).
- RUIAN reference row: 778 address points; municipalities Dubi; municipality parts Bystřice, Běhánky, Dubí; feed refreshed 2026-12-01.
- Rework PASS: 9 facts; all 7 languages complete; schema/self-check PASS; 1 null location found and repaired; 0 incomplete locations.
- Supabase targeted read-back PASS; all 9 facts and 7 language sets present; 0 location issues. User directly authorized WORKFLOW: CONTINUE TO NEON for 41701. Exact next step: inspect Neon schema, repeat exact collision pre-check, then V5 insert and targeted read-back.


## Active work - 41702
- Current postcode: 41702
- Phase: PUBLISHED
- Last fully published postcode: 41702
- Supabase target: ID 9569; country_code CZ; postal_code 41702; status placeholder; data_version 1.
- Neon exact pre-check: no row found for postcode 41702.
- Sequence: previous 41701; current 41702; next 41703 (verified in sequence.json).
- RÚIAN reference row: 745 address points; municipality Dubí; parts Bystřice, Běhánky, Drahůnky, Dubí; source feed updated 2026-12-01 and downloaded 2026-12-03.
- Official postal outlet 41702: Lípová 38/1, Běhánky, Dubí; county Teplice; Ústecký kraj. Postal office and address independently confirmed by Česká pošta and ČSÚ RSO.
- Existing content: 4 facts; fact_003 Rudolfova huť has location null and must be repaired. Candidate omission Stalag IV-C verified on official Dubí tourism site at GPS 50.6682883, 13.8053647.
- Rework PASS: 5 facts; 7 language sets complete; schema/self-check PASS; one null location found in fact_003 and repaired; 0 incomplete locations remain.
- Supabase targeted read-back: PASS for exact row ID 9569; status validated; 5 facts; 7 language sets; 0 location issues.
- User authorization: explicit instruction to continue automatically to Neon for exact postcode 41702 if all checks PASS.
- Neon Production: one exact V5 INSERT PASS; targeted read-back PASS; JSONB source-to-target equality PASS; source_record_id 9569; workflow_status published; content_version 5; source timestamps preserved exactly.

- 41704: exactly one V5 INSERT; targeted Neon read-back PASS; source_record_id 9571; workflow_status published; content_version 5; 8 facts; 7 languages; 8 complete locations; source timestamps preserved; exact full JSONB equality Supabase→Neon PASS. Checkpoint PUBLISHED. 2026-12-10.
