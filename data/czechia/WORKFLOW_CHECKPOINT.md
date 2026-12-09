# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41703
- Phase: PUBLISHED
- Last fully published postcode: 41702.
- Supabase target: ID 9570; country_code CZ; postal_code 41703; status validated; data_version 1.
- Sequence: previous 41702; current 41703; next 41704 (verified in sequence.json; sequence SHA bdb5b335597fdc22ff1cc1e5362e6c6c19733f2c).
- RÚIAN reference: 817 address points; municipality Dubí; parts Bystřice, Mstišov and Pozorka; feed updated 2026-12-01 and downloaded 2026-12-03.
- Serving partner post office 41703: Mírová 122/16, Pozorka, Dubí; county Teplice; Ústecký kraj; verified with Česká pošta and ČSÚ RSO.
- Rework PASS: 6 facts; all 7 language sets complete and ID/order aligned; schema/self-check PASS; all 6 fact locations complete; 0 null/missing/incomplete locations.
- New verified coverage: Pozorka memorial to victims of both world wars; Bystřice industrial history including Inwald glassworks and Jaroslav mine. Existing four facts retained and reviewed.
- Supabase targeted read-back: PASS for exact row ID 9570; status validated; 6 facts; 7 language sets; 0 location issues; duplicate root sources removed.
- User authorization: explicit instruction to continue automatically to Neon for exact postcode 41703 if all checks PASS.
- Neon exact pre-check: no row found for postcode 41703; no collision detected.
- Neon schema and constraints inspected; required V5 columns and insert-only mapping confirmed.
- Exact Neon collision pre-check immediately before insert: 0 rows for postcode 41703 OR source_record_id 9570.
- Neon Production: exactly one V5 INSERT PASS for postcode 41703 and source_record_id 9570; workflow_status published; content_version 5.
- Neon targeted read-back: PASS; exactly one row; record.postcode MATCH; SQL and local JSONB equality PASS; 6 facts; all 7 language sets; 0 incomplete locations; source created_at and updated_at preserved exactly.
- Publication complete. Next expected postcode 41704; wait for user instruction and do not begin it automatically.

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