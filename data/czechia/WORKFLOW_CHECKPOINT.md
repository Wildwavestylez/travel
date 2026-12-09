# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or research notes here.

## Current state

- Current postcode: 41121
- Phase: NEON_PUBLICATION_PENDING
- Last fully published postcode: 41120
- Target Supabase row: ID 9537; country_code CZ; postal_code 41120; status validated; data_version 1
- Supabase 41120 exact-row read-back: PASS (one row, ID 9537, CZ/41120, status validated, data_version 1, 13 unique facts, seven language sets 13/13 with matching IDs/order, schema-driven structural checks PASS, 0 null/incomplete locations, 0 missing fact/location source links, 0 CS master mismatches, 0 duplicate root sources). Rework completed 2026-12-09; separately verified coverage includes the wayside shrine above St Giles, chapel on the road to Loucká, Antonín Hudeček memorial, and Loucká's Malý dvůr/Toman estate history. Neon Production: exactly one existing row verified by targeted read-back; postcode 41120, source_record_id 9537, workflow_status published, content_version 5, record.postcode 41120; source Supabase ID 9537/status validated. Complete source-to-target JSONB text equality PASS. Publication COMPLETE. Neon connector authentication recovered; no second INSERT performed.
- Supabase 41119 exact-row read-back: PASS (one row, ID 9536, CZ/41119, status validated, data_version 1, 23 unique facts, seven language sets 23/23, full schema PASS, 0 null/incomplete locations, 0 unresolved fact/location source links). Rework completed 2026-12-09; added verified coverage for František Bayer, the unfinished St John of Nepomuk church, Mšené's chapels and public monuments, spa railway/stone-quarry heritage, Brníkov and Vrbice village landmarks, Ječovice school/Pleva/steam mill, Martiněves Hostinský memorial and mills, Radešín and Pohořice war memorials, Míšeňská apples, and Charvatce's silk factory and painter Zázvorka. Corrected Otakar Hostinský's birth year to 1847. Postal access point verified; Neon publication not authorized or run.
- Sequence: Ústecký kraj – řada 41xxx; previous 41120; current 41121; next 41131. Explicit Muse authorization received 2026-12-09; rework started. Supabase row ID 9538, country CZ, postcode 41121, status validated, data_version 1; administrative city Vrbičany, district null, county Litoměřice, state Ústecký kraj. Rework completed 2026-12-09: 12 unique facts; seven language sets 12/12 with matching IDs/order; schema PASS; 0 null/missing/incomplete fact locations; all fact sources present; RÚIAN 120 address points all assigned to Vrbičany; Czech Post Pošta Partner/Balíkovna at Vrbičany č.p. 35. Exact Supabase read-back PASS and canonical content equality PASS. Assistant self-check PASS. Explicit workflow instruction CONTINUE TO NEON issued for exact postcode 41121 on 2026-12-09. Neon schema/constraints inspected; exact target collision check returned zero rows. Source created_at/updated_at available and will be preserved.
- 41120: V5 published to Neon Production; exact targeted read-back PASS; source_record_id 9537; workflow_status published; content_version 5; record.postcode MATCH; complete JSONB source-to-target equality PASS.
- 41121: rework completed 2026-12-09; Supabase ID 9538; 12 facts; seven languages 12/12; schema PASS; 0 null/missing/incomplete locations; targeted Supabase read-back PASS; status validated. Awaiting V5 publication.
- Sequence: Ústecký kraj – řada 41xxx; previous 41117; current 41118; next 41119. Process only the postcode explicitly assigned by Muse.
- Rework for 41116 started 2026-12-09 after Muse instruction WORKFLOW: PUBLISHED for 41115. Sequence confirms 41116 immediately follows 41115; the RÚIAN inventory lists 232 address points in the municipality of Klapý.
- Last fully published postcode 41115: Neon V5/published and exact targeted read-back PASS; source_record_id 9532.
- Supabase 41116 exact-row read-back: PASS (one row, ID 9533, country CZ, postcode 41116, status validated, data_version 1, 8 facts, seven language sets 8/8, full schema PASS, 0 null/missing/incomplete locations, 0 unresolved location-source links). Rework completed 2026-12-09; three verified additions: archaeological remains of the fortified Podhradí settlement beneath Házmburk; the local Klepý naming legend, clearly marked as folklore; and Klapý-born scholar Jan Horák. Neon V5 publication: COMPLETE on 2026-12-09; exact targeted read-back PASS; source_record_id 9533; workflow_status published; content_version 5; JSONB equality PASS; source timestamps preserved. Muse authorization: CONTINUE TO NEON for exact postcode 41116.
- Supabase 41117 exact-row read-back: PASS (one row, ID 9534, country CZ, postcode 41117, status validated, data_version 1, 14 facts, seven language sets 14/14, full schema PASS, 0 null/missing/incomplete locations). Rework completed 2026-12-09; five verified additions: Mariánský sloup; the unusual 1761 statue of St John Nepomuk by Bartoloměj Eder; the Baroque cemetery church of St Lawrence; the 1921 First World War memorial and Jan Hus statue in the town park; and the St Wenceslas statue with its recovered 1880 time capsule. Existing Jewish heritage fact expanded to cover the former quarter, synagogue and cemetery. Neon V5 publication: COMPLETE on 2026-12-09; one exact insert; source_record_id 9534; workflow_status published; content_version 5; record.postcode MATCH; complete JSONB source-to-target equality PASS; targeted Neon read-back PASS; original source created_at/updated_at preserved.

- Supabase 41118 exact-row read-back: PASS (one row, ID 9535, country CZ, postcode 41118, status validated, data_version 1, 14 unique facts, seven language sets 14/14 with matching IDs/order, schema structural validation PASS, 0 null/incomplete locations). Rework completed 2026-12-09. Added and individually sourced: Baroque hospital; cemetery Church of Our Lady of the Snows and ossuary; Bartoloměj Eder’s sculpture groups; 1521 wayside shrine (the Templar interpretation is explicitly labelled as local tradition); Great/Panský Mill (1515–1535); Small Mill (1692–1694); and the 1677 Děkanská 6 house with its granary. Expanded the royal-town history with Princess Griffina of Galicia raising the future Queen Eliška Rejčka at Budyně. Neon V5 publication: COMPLETE on 2026-12-09; one exact insert; source_record_id 9535; workflow_status published; content_version 5; record.postcode MATCH; complete JSONB source-to-target equality PASS; targeted Neon read-back PASS; original source created_at/updated_at preserved.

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

- 41112: last fully published postcode before the 41113 workflow.
- 41113: rework completed, Supabase validated, V5 published to Neon Production, and exact Neon read-back passed on 2026-12-09.
\n- 41115: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9532.
- 41118: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9535; JSONB equality and source timestamp preservation PASS.
- 41117: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9534; JSONB equality and source timestamp preservation PASS.
- 41116: V5 published to Neon Production; exact targeted read-back PASS on 2026-12-09; source_record_id 9533; JSONB equality and source timestamp preservation PASS.
