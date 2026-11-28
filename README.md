# travel

Germany-first postcode road-trip simulator and a multi-country geographic content project.

## Project scope

- The original road-trip simulator is Germany-first, beginning at **01067 Dresden**.
- Country datasets have country-specific schemas, content standards, research rules and storage authorities. Never assume that one country's database or workflow applies to another.
- German postcode data lives under `data/germany/`; Czech postcode data lives under `data/czechia/`; Italian CAP documentation and sequence live under `data/italy/`.
- Follow the country-specific prompts and standards before creating, reworking, auditing or publishing records.

## Shared editorial production standard

All country rework workflows must also follow [`data/REWORK_QUALITY_STANDARD.md`](data/REWORK_QUALITY_STANDARD.md). This common layer sets the project-wide expectation for substantial, story-led facts; targeted but complete research; claim-level evidence; meaningful geographic assignment; equivalent seven-language localization; autonomous completion of each record; and strict respect for user-defined batch boundaries. Country-specific schemas, Content Standards, Country Profiles, storage rules and lifecycle instructions remain authoritative for their own country and are never replaced by the shared layer.

## Canonical production data stores

- **Germany:** use the German storage and publication rules documented in the Germany-specific project files.
- **Czechia:** Supabase is the single source of truth for Czech postcode records. Do not use it for another country.
- **Italy:** GitHub is the canonical production workspace and record store. Each CAP JSON is stored as `data/italy/records/<CAP>.json` (five-digit filename, preserving leading zeroes). The Neon project **Europe Explorer**, database **neondb**, table **public.italy_cap_records** remains the runtime data source for EuropeExplorer and receives only the explicitly published V5 records as a synchronized mirror. Do not change the application's Neon read path or use GitHub as a runtime data source.

Italy uses three content lifecycle states: `placeholder` (record created / awaiting rework), `validated` (completed V1 rework, awaiting final audit), and `published` (audited V5 content). The JSON file's root `status` is the canonical workflow state. Rework completion sets `status = 'validated'` and `data_version = 1`. Final audit PASS does not publish a record. Publication requires an explicit user instruction; update the GitHub JSON to `status = 'published'`, `data_version = 5`, then synchronize that exact approved record to Neon with `workflow_status = 'published'`, `record.status = 'published'` and `record.data_version = 5`. EuropeExplorer continues to read only published V5 records from Neon using its existing read-only path. GitHub remains the editable production source; Neon remains the unchanged runtime mirror. See `data/italy/README.md`, `COUNTRY_PROFILE.md`, `prompt_create.md`, `prompt_rework.md` and `prompt_audit.md` for the binding rules.

## Core simulator rules

- Start at **01067 Dresden**.
- Visit every real geographic German postcode in ascending order.
- Never skip, reorder, or optimize the postcode sequence.
- Use a representative point for each postcode and a separate legally routable access point when needed.
- Calculate road routes using a routing engine and cache reusable route data.
- Simulation speed is fixed at **80 km/h**; live traffic, congestion, lights, and incidents do not affect simulated travel time.
- Persist the local simulation state in the browser for the first version.
- Future/community features are intentionally outside the first version.

## Repository layout

- `app/` — application code
- `data/germany/` — German postcode/location data
- `data/czechia/` — Czech postcode data and country-specific rules
- `data/italy/` — Italian CAP sequence, schema, standards, prompts, country profile and production JSON records in `records/`
- `routes/` — cached route data
- `assets/` — static assets
