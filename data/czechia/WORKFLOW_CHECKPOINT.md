# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41145
- Phase: SUPABASE_VALIDATED
- Last fully published postcode: 41142
- Target Supabase row: ID 9544; country_code CZ; postal_code 41145; status validated; data_version 1.
- Sequence: previous 41142; current 41145; next 41146.
- Supabase targeted read-back: PASS; exact content equality PASS; recursive schema validation PASS; 30 facts; all 7 language sets 30/30; 0 null/missing/incomplete locations; 0 unlinked fact/location sources; 0 duplicate root sources; CS/master match PASS.
- Rework additions: 19 new facts plus revisions to Ptačí domky, Levín pottery chronology, and the Lovečkovice railway/Coal Trail. Added Uštěk castle/Pikartská tower, Jewish cemetery, St Peter and Paul church, Chmelař, Encovany castle, Hrušovany church, Sedlo, Stráně, Skalky, Hradec/Schroll mausoleum, Mukařov tower, Levín church and castle tower, Chotiněves chapel, Hořidla lookout, Starý Týn village reserve, Bílý Kostelec church, Habřina Evangelical church, and Rašovice village zone.
- Geographic audit: 41145 RÚIAN 2026-12-01; 8 municipalities / 51 parts. Liběšice centre (41146) and Polepy centre (different postcode) excluded; only RÚIAN-assigned parts retained.
- Exact next step: check Neon collision for 41145; if no row exists, V5 publication for 41145 only, followed by targeted read-back and JSONB equality.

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
