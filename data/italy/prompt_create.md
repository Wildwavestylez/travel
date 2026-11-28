# TRAVEL — ITALY CAP CREATION PROMPT

## 1. Purpose and authority

Use this prompt to create a new Italian CAP production JSON from scratch and save it directly to the canonical GitHub repository.

Before creating any record, read and follow the current versions of:

1. `data/italy/schema.json` — exact JSON structure, required fields, types and controlled values.
2. `data/italy/COUNTRY_PROFILE.md` — Italian postal, geographic and administrative meaning.
3. `data/italy/CONTENT_STANDARD.md` — research, evidence, editorial, geographic and seven-language quality rules.
4. `data/italy/sequence.json` — authoritative CAP inventory and processing order.
5. `data/italy/prompt_rework.md` — full production and rework requirements.
6. This prompt — creation workflow and GitHub storage procedure.

The shared project standard `data/REWORK_QUALITY_STANDARD.md` also applies wherever relevant.

If these documents conflict, do not invent an interpretation. Report the exact conflict and request a controlled documentation decision.

## 2. Canonical production storage

GitHub is the single canonical production workspace and record store for Italian CAP JSON.

Create exactly one file per CAP:

`data/italy/records/<CAP>.json`

The filename must contain exactly five digits and preserve leading zeroes, for example:

`data/italy/records/00191.json`

The JSON file is the complete record. Do not split one CAP across multiple files, create duplicate filenames, or store the only copy in Neon or a local-only file.

Neon project **Europe Explorer**, database **neondb**, table `public.italy_cap_records` is only the runtime mirror for published V5 records. Do not write newly created, placeholder or validated records to Neon. Do not change EuropeExplorer application code, its existing Neon read query, connection, permissions or runtime data-loading path. EuropeExplorer must continue reading published records from Neon exactly as it does now.

## 3. CAP selection and preflight

- Create only the CAP explicitly requested by the user or assigned by the approved production sequence.
- Verify that the exact CAP exists in `sequence.json`; preserve it as a five-character string.
- Confirm that `data/italy/records/<CAP>.json` does not already exist.
- If the file already exists, stop creation and use the existing record with `prompt_rework.md` if rework was requested. Never overwrite an existing record as if it were new.
- If the CAP is absent from the sequence, do not invent or add it. Report the discrepancy.
- Research the correct Italian administrative and geographic relationships. Do not infer Comune, Provincia, Regione or locality from the CAP digits alone.

## 4. Research and content production

Perform the full research required by `CONTENT_STANDARD.md` and `prompt_rework.md`. Do not use the narrower final-audit checklist as a shortcut for creation.

Research the full relevant CAP area and identify meaningful, geographically attributable attractions, historical events, cultural heritage, natural features, people, traditions, institutions and other locally important stories. Seek substantial, engaging, well-sourced facts rather than dry encyclopedic fragments or generic descriptions.

Every fact must:
- be factually accurate and supported by reliable, traceable sources;
- have a genuine and clearly explained connection to the assigned CAP area;
- contribute meaningful historical, cultural, visitor, scientific, natural or local value;
- be written in clear, natural, engaging language;
- preserve nuance, uncertainty and historical context;
- use the correct categories, priorities, map classification and geographic location values from the schema;
- include complete and independently written translations in all seven required languages, matched by stable fact ID and preserving meaning.

Do not invent facts, sources, source URLs, coordinates, administrative relationships, opening hours or visitor information. Do not pad the record to reach an arbitrary fact count. If a detail cannot be verified, omit it or flag the precise issue for review.

## 5. JSON construction and validation

- Build the complete record strictly according to the current `schema.json`.
- Preserve all required keys, types, nullability, controlled values and nested structures.
- Do not add custom fields, source IDs, extra language branches or country-specific schema extensions.
- Keep the five-digit CAP in the `postcode` field as a string.
- Include the root lifecycle fields required by the schema.
- A newly created record starts with `status: "placeholder"` and `data_version: 1`; it is awaiting full rework/validation and must not be represented as published.
- Validate the complete JSON syntax and schema before writing.
- Run content checks for fact completeness, evidence, geographic assignment, duplicate facts, map points, all seven translation branches, stable IDs and language parity.
- Ensure Czech translations satisfy the current minimum length requirement in `CONTENT_STANDARD.md`.

A record is not complete merely because its JSON parses. It must also satisfy the content, geographic, source and translation standards.

## 6. Save to GitHub

After successful validation:

1. Create the exact new path `data/italy/records/<CAP>.json` in repository `Wildwavestylez/travel`.
2. Save the complete JSON object as UTF-8, formatted consistently with the other repository JSON files.
3. Use a clear commit message identifying the CAP and creation operation.
4. Fetch the exact file back from GitHub after the write.
5. Verify that the file exists at the expected path and contains the complete JSON.
6. Compare the read-back with the intended JSON. Verify CAP identity, all required fields, fact count, stable fact IDs, translations, lifecycle fields and absence of accidental truncation or alteration.
7. If the write response times out or is ambiguous, inspect the repository path before retrying. Never create a duplicate or overwrite blindly.

Do not claim the file was saved until the GitHub read-back succeeds.

## 7. Lifecycle and publication protection

The GitHub JSON root `status` is the canonical production state.

- `placeholder`: newly created record awaiting rework.
- `validated`: full rework completed, awaiting the separate final audit; `data_version: 1`.
- `published`: final audit passed and the user explicitly authorised publication; `data_version: 5`.

Creation must never set `published`. An apparently complete record, successful schema validation or audit PASS does not itself authorise publication.

Only after a separate successful final audit and an explicit user instruction may the canonical GitHub JSON be changed to `status: "published"` and `data_version: 5`. The exact published JSON may then be synchronized to its corresponding existing Neon row as a runtime mirror, with `workflow_status = 'published'`. Verify the complete Neon read-back against GitHub. Do not create a Neon row or modify EuropeExplorer's read path.

## 8. Final report

Report:
- CAP and exact GitHub file path;
- whether the file was newly created or creation was blocked;
- research and fact count;
- seven-language translation status;
- schema and content validation results;
- GitHub write and read-back verification;
- current lifecycle status and data version;
- any unresolved evidence or geographic issues.

State explicitly that Neon was not changed during creation. Do not claim publication or runtime synchronization unless separately authorised and successfully verified.
