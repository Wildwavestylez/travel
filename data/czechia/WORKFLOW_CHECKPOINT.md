# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41201
- Phase: REWORK_IN_PROGRESS
- Last fully published postcode: 41187
- Target Supabase row: pending exact targeted read.
- Sequence: previous 41187; current 41201; next 41301.
- RÚIAN inventory: exact 41201 row found; 41201,7363,Bohušovice nad Ohří; Brňany; Býčkovice; Chudoslavice; Hlinná; Hrobce; Kamýk; Křešice; Libochovany; Libotenice; Liběšice; Litoměřice; Lovečkovice; Malíč; Michalovice; Miřejovice; Mlékojedy; Oleško; Ploskovice; Polepy; Staňkovice; Terezín; Travčice; Trnovany; Třebušín; Velké Žernoseky; Žitenice,Brňany; Býčkovice; Chudoslavice; Dolní Nezly; Dolní Týnec; Hlinná; Horní Nezly; Horní Týnec; Hrdly; Jeleč; Kamýk; Kotelice; Kundratice; Lbín; Lhotsko; Libotenice; Litoměřice-Město; Malíč; Maškovice; Michalovice; Miřejovice; Mlékojedy; Myštice; Nová Vesnička; Nové Kopisty; Nučničky; Náčkovice; Okna; Oleško; Podviní; Pokratice; Počaply; Předměstí; Rohatce; Sedlec; Skalice; Starý Mlýnec; Staňkovice; Terezín; Tlučeň; Travčice; Trnovany; Těchobuzice; Třeboutice; Třebušín; Velké Žernoseky; Velký Újezd; Vinné; Za nemocnicí; České Kopisty; Řepnice; Řepčice,,.
- Neon pre-check: pending exact postcode/source ID check.
- Rework started: next sequence item confirmed as Bohušovice nad Ohří, Brňany, Býčkovice, Chudoslavice, Hlinná, Hrobce, Kamýk, Křešice, Libochovany, Libotenice, Liběšice, Litoměřice, Lovečkovice, Malíč, Michalovice, Miřejovice, Mlékojedy, Oleško, Ploskovice, Polepy, Staňkovice, Terezín, Travčice, Trnovany, Třebušín, Velké Žernoseky, Žitenice; source row and content discovery pending.
- Exact next step: read exact Supabase row and research/rework 41201.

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

## Publication review notes

- 41181: sources differ on the first written mention of Brozany (1216 in a municipal newsletter; 1276 on the municipal history page). Published record left unchanged; user decision required before any correction.

- 41172: existing V5/published row confirmed in Neon Production; source_record_id 9553; exact targeted read-back PASS; JSONB equality PASS; source timestamps preserved; 10 facts; 7 languages; 0 location issues; 2026-12-09. Previous checkpoint phase was stale; no INSERT or UPDATE performed.

- 41184: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9559; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 10 facts; 7 languages; 2026-12-09.

- 41184: Supabase rework validated (11 facts, 7 languages, all locations complete), but existing Neon V5/published row has 10 facts and JSONB mismatch; HOLD, no write; awaiting user decision.

- 41185: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9560; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 8 facts; 7 languages; 2026-12-09.

- 41186: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9561; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 7 facts; 7 languages; 2026-12-09.

- 41187: V5 published to Neon Production; one INSERT; exact targeted read-back PASS; source_record_id 9562; workflow_status published; content_version 5; full JSONB equality PASS; source timestamps preserved exactly; 11 facts; 7 languages; 2026-12-09.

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
