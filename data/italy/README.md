# Italy — data workspace

This directory is the active production workspace for Italian CAP records in the TRAVEL / EuropeExplorer project.

## Current status and storage authority

**GitHub is the canonical production workspace and record store for Italy.** Every CAP is stored as one complete JSON file in:

`data/italy/records/<CAP>.json`

Use a five-digit filename and preserve leading zeroes, for example `records/00191.json`. The JSON file is the editable source of truth for creation, rework, audit and version history. Do not save production records only in Neon or in local-only files.

**Neon remains the runtime mirror for EuropeExplorer.** The application continues to read published V5 records from Neon project **Europe Explorer**, database **neondb**, table `public.italy_cap_records`. The application read path, connection and loading logic must not be changed as part of this production-workflow migration. Only explicitly published records are synchronized from GitHub to Neon. GitHub is not a runtime data source for EuropeExplorer.

## Repository files

- `records/` — one canonical production JSON file per Italian CAP.
- `sequence.json` — authoritative CAP inventory and processing order.
- `schema.json` — required JSON structure, field types and controlled values.
- `COUNTRY_PROFILE.md` — Italian geographic and administrative meaning.
- `CONTENT_STANDARD.md` — mandatory research, evidence, editorial and translation quality.
- `prompt_create.md` — creation of new CAP JSON records and saving them to GitHub.
- `prompt_rework.md` — rework of existing records in GitHub.
- `prompt_audit.md` — final audit, safe corrections and publication workflow.
- `audits/` — audit registers and scope-specific audit notes.

The current sequence contains **4,735 unique CAP codes**, beginning at `00010`. It is an inventory-based processing order; its source note records that the inventory is provisional and is not an official Poste Italiane certification.

## Production workflow

1. Follow `sequence.json` for the CAP processing order.
2. Create or load the exact file `records/<CAP>.json`. Never create duplicate files or silently change a CAP identifier.
3. Produce and maintain the complete JSON according to `schema.json`, `COUNTRY_PROFILE.md` and `CONTENT_STANDARD.md`.
4. Save every completed creation, rework or authorised audit correction directly to the corresponding GitHub file. After each write, read the file back and verify the complete JSON, CAP identity, lifecycle status and unchanged unrelated content.
5. Use `placeholder` for a new record awaiting rework, `validated` for completed V1 rework awaiting final audit, and `published` only after a successful final audit and the user's explicit publication instruction.
6. A successful audit does not itself publish a record. Do not change a record to V5 / `published` without explicit authorisation.
7. After explicit publication, synchronize the exact GitHub V5 JSON to the corresponding existing Neon row. Verify the Neon read-back, including the full JSONB record and matching `workflow_status`. Do not create a second or divergent record in Neon.
8. Never modify EuropeExplorer's Neon read path, application code, database connection or runtime loading behaviour during ordinary CAP production.

## Geographic and editorial rules

- One Italian CAP is one production unit / JSON record.
- Use verified Italian administrative and geographic sources; do not mechanically copy Czech or German administrative meanings.
- Keep administrative hierarchy distinct from postal geography. CAP-to-Comune relationships must be researched and represented accurately, including many-to-many cases.
- Represent Regione, Provincia / Città Metropolitana, Comune and CAP consistently so application search and filters can navigate the hierarchy.
- Validate every complete JSON against `schema.json` and `CONTENT_STANDARD.md` before advancing its workflow status.
- Do not invent CAPs, skip sequence entries or silently change the processing order.

## Inventory source and limitations

The current inventory is based on **Italian Cities v2.0.0 — GeoNames Postal Codes IT (snapshot 2026-07-30) + ISTAT municipalities (2026-02-21)**, with source and attribution recorded in `sequence.json`.

GeoNames is not Poste Italiane and does not certify official postal assignments. Treat the sequence as the working CAP inventory; verify missing, ambiguous or conflicting CAP-to-locality relationships during the relevant provincial audits. The sequence deduplicates CAP values nationally, while province groups may preserve the same CAP in more than one locality group.

## Maintenance rule

Keep this README synchronized with the actual repository workflow. GitHub records are canonical for production; Neon is a published runtime mirror only. Never imply that EuropeExplorer reads records from GitHub.
