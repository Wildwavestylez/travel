# AUSTRIA — PROMPT_NEON: V5 PUBLICATION TO NEON PRODUCTION

## Purpose and authority
This prompt publishes exactly one Austrian geographic PLZ after Muse explicitly issues `WORKFLOW: CONTINUE TO NEON — PLZ XXXX` for that exact code.

- Canonical working source: GitHub `Wildwavestylez/travel/data/austria/records/{postcode}.json`.
- Canonical sequence: `data/austria/sequence.json` (2,234 unique four-digit geographic PLZ, 1010–9992).
- Production database: Neon project `dry-rain-69965329`, database `neondb`.
- Proposed Austria destination table: `public.austria_cap_records`.
- Supabase is not used.
- GitHub is the canonical editorial archive; Neon is the production runtime.

**Important table gate:** the Austria table was not present in the last confirmed Neon inventory. The name and contract below are the intended Austria target, not a claim that the table already exists. Before the first publication, inspect the live Neon schema. If `public.austria_cap_records` is absent or differs from the contract, stop with `PUBLICATION: BLOCKED — AUSTRIA TABLE NOT READY`. Do not create/alter tables, constraints, indexes, permissions or RLS in this prompt. Table creation is a separate explicitly authorized database migration.

## 1. Exact publication gate
Before any Neon or GitHub publication-metadata write, confirm:
- Muse's explicit `WORKFLOW: CONTINUE TO NEON — PLZ XXXX` applies to this exact four-digit string.
- The exact code belongs to the committed Austria sequence.
- Latest rework report confirms complete research and self-check PASS, geographic PLZ eligibility PASS, full defensible area checked, 0 null/missing/incomplete fact locations, seven aligned languages cs/de/en/es/fr/it/nl, schema PASS, exact GitHub record read-back PASS, matching index read-back PASS, no blocker, GitHub status `validated`.
- The exact GitHub record exists at `data/austria/records/{postcode}.json`.

If any condition is missing, stale or contradictory, stop. Do not infer approval from another PLZ or a general instruction.

Update `data/austria/WORKFLOW_CHECKPOINT.md` to `NEON_PUBLICATION_PENDING` for this exact PLZ before touching Neon or publication metadata. If checkpoint update fails, stop.

## 2. Read the exact GitHub record
Read only the exact authorized record. Confirm:
- root `postcode` exactly equals the requested four-digit string;
- root `status = "validated"`;
- schema validity against `data/austria/schema.json`;
- full record has all seven language sets and identical fact IDs/order;
- every fact location is complete and non-null for this production workflow;
- source references and location references resolve;
- record contains no undeclared schema fields.

Do not use `database_index.json` as content source. Do not read unrelated records. If any check fails, stop; repair belongs in rework, not this publication prompt.

## 3. Prepare the V5 payload
Copy the complete GitHub JSON exactly. Change only:
- `data_version = 5` (integer);
- `status = "published"`.

Preserve every other field, fact ID/order, source, coordinate, translation and metadata exactly. Do not add columns or properties to the JSON. Do not rewrite or enrich content during publication.

## 4. Inspect the live Neon table contract
The intended table contract is:
- `postcode` — text, primary key, exactly four digits;
- `workflow_status` — text, allowed values `placeholder`, `validated`, `published`;
- `record` — JSONB;
- `created_at` — timestamptz;
- `updated_at` — timestamptz.

It must enforce `record.postcode = postcode`. It must not require `source_record_id` or `content_version`; those are not part of the shared Austria record model. If the live schema has additional required columns, different key semantics or incompatible constraints, stop. Do not guess or silently adapt.

## 5. Exact-row collision check and update policy
Query only `public.austria_cap_records` for the exact requested postcode. Never scan/count the table.

The postcode is the stable primary key for the Austrian four-digit geographic record:
1. No row exists: one exact insert is eligible.
2. Exactly one row already has `workflow_status=published` and the complete `record` JSONB exactly equals the prepared payload: no redundant write; perform mandatory read-back.
3. Exactly one row exists for the exact postcode but its status or payload differs, including an older published/V5 record: update that same row in place to the current prepared V5 payload. Preserve `created_at`; update `updated_at`. A prior `published` status is never an exemption from full rework.
4. Multiple/ambiguous results, or a row whose key/content identity is inconsistent: stop and report conflict.

Never use broad or unscoped upsert behavior. Any update must be constrained to the exact postcode primary key. Never touch another row.

## 6. Write exactly one row
Only after all checks:
- insert one row if absent with exact `postcode`, `workflow_status=published`, complete prepared `record`;
- do nothing if exact complete published payload already exists;
- otherwise update only the exact postcode row with `workflow_status=published` and the complete prepared JSONB. Preserve `created_at`, update `updated_at`.

No schema changes, DDL, RLS, indexes, triggers, permissions, backups, exports or other-country writes. On timeout/ambiguous result, inspect exact row before retrying; never blindly repeat a write.

## 7. Mandatory targeted Neon read-back
Read only the exact postcode row. Confirm exactly one row, matching postcode, `workflow_status=published`, `record.postcode` match, `record.status=published`, integer `record.data_version=5`, complete JSONB equality with the prepared GitHub payload, seven languages and complete fact locations.

Publication succeeds only after every check passes. On failure, do not mark GitHub published or advance the workflow.

## 8. Finalize GitHub archive and Database Viewer index
Only after Neon read-back PASS:
1. Update only the exact GitHub record's `data_version=5` and `status=published`.
2. Update only the matching `database_index.json` entry to `status=published` and its verified `city`.
3. Read back the exact record and index entry; confirm both.
4. If any write is ambiguous, inspect exact persisted state before retrying.

If Neon is published but GitHub finalization fails, set checkpoint BLOCKED. Do not claim workflow completion.

## 9. Report to Muse
Never send JSON or `facts[]`. Report only:
```
PLZ: XXXX
V5 payload/schema: PASS
Neon target: neondb.public.austria_cap_records
Insert/update: PASS / ALREADY PRESENT AND VERIFIED
workflow_status: published
record.status: published
record.data_version: 5
record.postcode: MATCH
JSONB source-to-target equality: PASS
Neon targeted read-back: PASS
GitHub record finalization: PASS
database_index city/status read-back: PASS
Publication: COMPLETE
```
If any item is unconfirmed: `PUBLICATION: BLOCKED` with exact reason. After success, wait for Muse's next instruction.

## 10. Efficiency and safety
- Exactly one PLZ per execution.
- Exact-row reads and one sequential write only; no table scans, bulk reads or repeated full-record output.
- Never use Supabase for Austria.
- Do not modify schema, Content Standard, Country Profile, sequence or other records in this prompt.
- Do not create the proposed Neon table or alter database configuration without separate explicit authorization.
- On 429, timeout or 5xx, stop repeated calls and inspect exact persisted state before retrying.
