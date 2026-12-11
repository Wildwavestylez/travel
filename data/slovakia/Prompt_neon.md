# SLOVAKIA — PROMPT_NEON: V5 PUBLICATION TO NEON PRODUCTION

## Purpose

This prompt performs final publication of **one exact Slovak postcode record** after Muse has explicitly issued `WORKFLOW: CONTINUE TO NEON` for that postcode.

The main assistant performs every GitHub and Neon operation. Muse does not access files, transform records, write data or verify publication.

**Input:** one exact five-digit Slovak PSČ and Muse's explicit instruction to publish it using this prompt.

**Canonical source:** the exact validated JSON file in GitHub `data/slovakia/records/{postcode}.json`.

**Production destination:** Neon Europe Explorer / project `dry-rain-69965329` / database `neondb` / table `public.slovakia_cap_records`.

**Target lifecycle:** JSON `data_version = 5`, JSON `status = "published"`, Neon `workflow_status = "published"`.

Slovakia has no Supabase working-store stage. Do not use Supabase. This is the Slovak equivalent of the Czech `Prompt_neon.md`, adapted to the Slovak GitHub archive, schema and Neon table.

---

## 1. Publication gate — do not bypass

Before touching Neon or changing GitHub publication metadata, confirm all of the following from the current conversation and Muse instruction:

- Muse explicitly issued `WORKFLOW: CONTINUE TO NEON` for this exact postcode.
- The postcode is exactly five digits and belongs to the current Slovak `sequence.json`.
- The latest rework report states:
  - assistant self-check PASS;
  - zero unresolved `facts[].location` null, missing or incomplete cases;
  - Slovak schema PASS;
  - all seven languages cs/de/en/es/fr/it/nl PASS;
  - exact GitHub JSON save/read-back PASS;
  - matching `database_index.json` update/read-back PASS;
  - no remaining blocker;
  - GitHub working record status `validated`.
- The Muse instruction identifies the same postcode as the requested publication.
- The exact GitHub record exists at `data/slovakia/records/{postcode}.json`.

If any item is missing, unclear, stale or contradictory, **STOP**. Do not infer approval from a previous postcode, a general conversation or an earlier Muse instruction. Ask for the missing confirmation or return to rework.

After the gate passes and before any Neon or publication-metadata write, update `data/slovakia/WORKFLOW_CHECKPOINT.md` to `NEON_PUBLICATION_PENDING` for this exact postcode. Record the Muse authorization and exact next action. If this checkpoint update fails, stop before writing.

Muse's instruction is a workflow gate based on the assistant's report; it is not an independent verification of the data. The assistant remains responsible for the correctness of the publication.

## 2. Read and verify the exact GitHub source record

Read only `data/slovakia/records/{postcode}.json` for the exact authorized postcode.

Confirm:
- root `postcode` exactly matches the requested five-digit postcode;
- root `status = "validated"`;
- the record is complete and schema-valid against `data/slovakia/schema.json`;
- all seven language sets are aligned;
- every retained root `facts[]` item has a complete non-null location;
- all source and location references required by the schema resolve;
- `data_version` is preserved as found until the V5 publication payload is prepared.

Do not use `database_index.json` as the source of record content. It is only a derived lookup/display cache. Do not read unrelated postcode files.

If the exact record is missing, duplicated, malformed, not `validated`, or has any mismatch, stop and report the exact issue. Do not repair content inside this publication prompt.

## 3. Prepare the V5 published record

Create the publication payload by copying the complete exact GitHub record without rewriting, summarizing, translating, enriching, reordering or otherwise modifying its content.

Change only these root metadata fields in the publication payload:
- `data_version = 5` (integer);
- `status = "published"`.

Preserve every other field, fact ID, fact order, source URL, location, translation and metadata exactly. Do not add a `country_code`, `source_record_id`, `content_version` or any field not defined by the Slovak schema.

Target:
- Neon project: `Europe Explorer` (`dry-rain-69965329`);
## 4. Inspect the exact Neon target and table schema

Target:
- Neon project: `Europe Explorer` (`dry-rain-69965329`);
- database: `neondb`;
- table: `public.slovakia_cap_records`.

The confirmed table columns are:
- `postcode` — primary key, text/varchar;
- `workflow_status` — text;
- `record` — JSONB;
- `created_at` — timestamp with time zone;
- `updated_at` — timestamp with time zone.

The confirmed allowed `workflow_status` values are `placeholder`, `validated` and `published`. The table has a primary key on `postcode`, requires five numeric characters, and checks that `record.postcode` matches the row postcode. There is no `source_record_id` or `content_version` column in this Slovak table.

If the live table definition differs from this documented contract, stop and report the exact difference. Do not alter the database schema, constraints, indexes, permissions or RLS.

## Rework refresh rule — previously published records

This publication procedure also applies when the same postcode was already published in Neon, including an older V5 or pre-current-standard payload. The fact that the GitHub source or Neon row was previously marked `published` does not exempt it from complete rework. The source must first pass the full rework and arrive here as the exact Muse-authorized `validated` GitHub record. Compare the existing Neon row with the newly prepared V5 payload: if the row contains an older or otherwise different payload, update that exact postcode row in place with the complete current payload. Never preserve stale production content merely because its `workflow_status` is already `published`. If the complete row already equals the prepared published payload, no redundant write is needed; perform the mandatory targeted read-back instead.

## 5. Check the exact Neon row before writing

Query only `public.slovakia_cap_records` for the exact requested postcode. Do not scan or count the table.

The Slovak Neon table has a unique primary key on `postcode`. This exact five-digit postcode is the stable identity of the row; unlike Czechia, Slovakia has no `source_record_id` column.

Interpret the result:

1. **No row exists:** the exact postcode is eligible for one insert.
2. **Exactly one row already has `workflow_status = 'published'` and its complete `record` JSONB is identical to the prepared payload:** do not write again. Continue to targeted read-back and treat it as already present only if every check passes.
3. **Exactly one row exists for the exact requested postcode but is not already the identical published payload (including an older V5/published version):** this is the same postcode record because `postcode` is the Slovak table's unique primary key. Update that exact row in place to the prepared current V5 published payload, regardless of its previous `workflow_status` (`placeholder`, `validated` or `published`) or prior `data_version`. Preserve `created_at`; update `updated_at`. This supports normal publication and an explicitly reopened record.
4. **Multiple/ambiguous results, or a row whose key/content identity is inconsistent:** stop. Do not overwrite, delete, reassign or merge any other postcode.

Never use an unscoped or broad upsert. Any update must be constrained to the exact requested postcode primary key. Never touch another postcode.

## 6. Write the one exact V5 published record

Only after all previous checks pass:

- If no row exists, insert exactly one row into `neondb.public.slovakia_cap_records` with:
  - `postcode` = exact five-digit postcode;
  - `workflow_status` = `published`;
  - `record` = complete prepared V5 JSONB payload.
- If the exact expected published row already exists, do not write it again.
- Otherwise, update only the existing exact-postcode primary-key row to `workflow_status = 'published'` and the complete prepared JSONB payload. Preserve `created_at`; update `updated_at`.

Use a single exact-row write. Do not publish any neighboring postcode or any other country. Do not modify the source record content beyond the two publication metadata fields. Do not create branches, snapshots, backups, exports, restore SQL, Dropbox files or read-only locks. Do not alter schema, indexes, RLS, triggers or database configuration.

If the write times out or returns an ambiguous result, do not repeat it immediately. First read the exact target postcode from Neon to determine whether the write succeeded. Retry only if the exact row is confirmed absent or the exact same-postcode update is confirmed not to have persisted.

## 7. Mandatory targeted Neon read-back

After the write, read back only the exact target row. Verify:
- exactly one row exists for the target postcode;
- `postcode` equals the requested five-digit postcode;
- `workflow_status = 'published'`;
- JSON `record.postcode` equals the target postcode;
- JSON `record.status = 'published'`;
- JSON `record.data_version = 5` (integer);
- the complete Neon `record` JSONB is identical to the prepared V5 GitHub publication payload;
- the record contains all expected facts and all seven language sets;
- every retained fact location is complete and non-null.

Perform comparisons locally on the exact GitHub source and Neon target already retrieved. Do not query unrelated rows or run a database-wide comparison.

**Neon publication succeeds only when every required read-back check passes.**

If any check fails:
- do not claim publication is complete;
- do not update the GitHub record to `published`;
- do not advance to the next postcode;
- do not attempt destructive repair;
- report the precise mismatch and stop for a safe next step.

## 8. Finalize the GitHub archive and Database Viewer index

Only after the Neon targeted read-back passes:

1. Update the exact GitHub source file `data/slovakia/records/{postcode}.json` by changing only:
   - `data_version = 5`;
   - `status = "published"`.
   Preserve every other field and value exactly.
2. Fetch the current `data/slovakia/database_index.json` and its current blob SHA.
3. Update only the matching postcode entry's `status` to `published`. Set `city` from the verified canonical record. Preserve the sequence order and every other entry.
4. Read back the exact changed record and matching index entry. Confirm the GitHub record is `published`, `data_version = 5`, and the index has the correct `city` and `status`.
5. If either GitHub write is ambiguous or fails, inspect the exact current file/entry before retrying. Never repeat an update blindly.

Do not mark the workflow PUBLISHED until both Neon read-back and GitHub record/index confirmation pass. If Neon is published but GitHub finalization fails, set the checkpoint to `BLOCKED`, preserve the Neon result, and resume only the missing GitHub finalization after verifying the exact persisted state.

## 9. Completion report to Muse

Only after the Neon read-back and GitHub archive/index finalization both pass, send Muse a concise report. Never send Muse the JSON or any part of `facts[]`.

Use this format:

```text
PSČ: XXXXX
V5 payload/schema: PASS
Neon target: neondb.public.slovakia_cap_records
Neon insert/update: PASS (one exact row) / ALREADY PRESENT AND VERIFIED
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

- Do not modify `schema.json`, `CONTENT_STANDARD.md`, `COUNTRY_PROFILE.md`, `sequence.json`, `prompt_rework.md`, `prompt_muse.md` or any other project standard as part of publication.

After a successful report, wait for Muse's next instruction. Muse will identify the next postcode using the current `data/slovakia/sequence.json` and latest valid checkpoint. Do not select, guess or begin the next postcode yourself before that instruction.

## 10. Operational safety and efficiency

- Process exactly one postcode per execution.
- Use targeted reads and one sequential write; avoid broad scans, polling and repeated full-record output.
- Never send the full JSON to Muse. Keep all data handling inside the authorized tools.
- Do not use Supabase for Slovak records.
- Do not modify `schema.json`, `CONTENT_STANDARD.md`, `COUNTRY_PROFILE.md`, `sequence.json`, `prompt_rework.md`, `prompt_muse.md` or any other project standard as part of publication.
- Do not create GitHub or database branches.
- On HTTP 429, timeout or 5xx, stop repeated calls, respect `Retry-After` if supplied, and verify the exact operation state before any retry. Never issue blind duplicate inserts or updates.
- Never claim a successful write without a successful targeted Neon read-back and GitHub archive/index confirmation.

## Core rule

**Muse authorizes the exact postcode. The main assistant reads its validated GitHub record, prepares V5 metadata, publishes one exact row to Neon Production, verifies the exact row by read-back, finalizes the GitHub archive and Database Viewer index, reports completion to Muse, and waits for Muse to assign the next postcode from sequence.json.**

## Obnova nového chatu a nejednoznačný výsledek zápisu

Pokud tento prompt spouští nový chat po vyčerpání kontextu, nepředpokládej, že předchozí Neon nebo GitHub operace selhala nebo uspěla. Nejprve načti `data/slovakia/WORKFLOW_CHECKPOINT.md`, ověř výslovný pokyn Muse pro přesné PSČ a poté proveď cílené kontroly popsané v tomto promptu.

- Pokud přesný GitHub záznam stále potvrzuje `validated` a Muse autorizovala toto PSČ, pokračuj od publikačního kroku.
- Pokud Neon zápis mohl být proveden před ukončením původního chatu, proveď nejprve přesný Neon read-back. Správný existující V5/published záznam ověř a neduplikuj.
- Pokud Neon publikace prošla, ale GitHub finalizace mohla být přerušena, načti přesný GitHub record a matching index entry; dokonči pouze chybějící aktualizaci.
- Pokud přesný Neon záznam chybí a žádná kolize neexistuje, proveď jeden bezpečný insert podle tohoto promptu.
- Pokud je stav nejednoznačný, existuje kolize nebo chybí přesná autorizace Muse, zastav a vrať `PUBLICATION: BLOCKED`.
- Po potvrzeném Neon read-backu a GitHub record/index finalizaci aktualizuj `WORKFLOW_CHECKPOINT.md` na `PUBLISHED` ještě před oznámením dokončení Muse. Pokud se aktualizace checkpointu nepodaří, databázový read-back zůstává důkazem publikace; nový chat jej musí znovu ověřit.

