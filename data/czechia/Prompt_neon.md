# CZECHIA — PROMPT_NEON: V5 PUBLICATION TO NEON PRODUCTION

## Purpose

This prompt performs the final publication of **one exact Czech postcode record** after the Muse workflow coordinator has explicitly issued the publication instruction.

The main assistant performs every database operation. Muse does not access databases, transform records, write data or verify publication.

**Input:** one exact five-digit Czech postcode and Muse's explicit instruction to publish it using this prompt.

**Source of truth:** the exact validated row in Supabase `public.postal_codes`, filtered by `country_code = 'CZ'` and the exact `postal_code`.

**Destination:** Neon Europe Explorer / Production / database `neondb` / table `public.czechia_cap_records`.

**Target lifecycle:** V5 / `published`, represented in the Neon target as `content_version = 5` and `workflow_status = 'published'`.

This prompt is only for the Czechia single-postcode workflow. Do not apply it to Germany or any other country.

---

## 1. Publication gate — do not bypass

Before touching either database, confirm all of the following from the current conversation and the Muse instruction:

- Muse explicitly issued `CONTINUE TO NEON` for this exact postcode.
- The postcode is exactly five digits and belongs to Czechia.
- The latest rework report states:
  - assistant self-check PASS;
  - zero unresolved `facts[].location` null, missing or incomplete cases;
  - schema PASS;
  - all seven languages cs/de/en/es/fr/it/nl PASS;
  - Supabase targeted read-back PASS;
  - no remaining blocker;
  - Supabase working status `validated`.
- The Muse instruction identifies the same postcode as the requested publication.

If any item is missing, unclear, stale or contradictory, **STOP**. Do not infer approval from a previous postcode, a general conversation or an earlier Muse instruction. Ask for the missing confirmation or return to rework.

Muse's instruction is a workflow gate based on the assistant's report; it is not an independent data audit. The assistant remains responsible for the correctness of the publication.

---

## 2. Read the exact validated source row from Supabase

Read only the exact existing row from `public.postal_codes` using both filters:

- `country_code = 'CZ'`
- `postal_code = '<exact requested postcode>'`

Select only the columns required for the transfer, including the row's stable primary key, `country_code`, `postal_code`, `status`, `data_version` and complete JSONB `content`. Confirm actual column names from the existing project schema or tool metadata; do not guess.

Require exactly one row. Confirm:

- `country_code = 'CZ'`;
- `postal_code` exactly matches the requested postcode and `content.postcode`;
- source status is `validated`;
- the content is present and is the completed Czech record.

If zero or multiple rows are returned, the country/postcode/content do not match, or status is not `validated`, stop and report the exact issue. Do not repair or change the Supabase row as part of this publication prompt.

Do not scan the table, count all records, enumerate other postcodes, load other countries or compare whole databases. Do not use `SELECT *` unless the tool exposes no narrower safe alternative and the exact row is still filtered by both required keys.

---

## 3. Prepare the V5 destination record

Use the complete JSONB `content` from the exact Supabase source row as the destination `record`. Do not rewrite, summarize, translate again, enrich, reorder or otherwise modify the record's content during publication.

The established Czech V5 destination mapping is:

| Neon `public.czechia_cap_records` | Supabase source |
|---|---|
| `postcode` | `postal_code` |
| `workflow_status` | literal `published` |
| `record` | complete `content` JSONB |
| `source_record_id` | source row's stable `id` |
| `content_version` | literal integer `5` |

Before writing, inspect the actual Neon target table definition and its constraints using the available connected Neon tools. Confirm that these destination columns and types exist and identify any additional required columns/defaults. Preserve source identifiers and timestamps where the target schema supports them. Do not invent columns or values. Do not alter the Neon schema, constraints, indexes, permissions or RLS to make the insert work.

Validate the destination envelope:
- `postcode` is the exact five-digit postcode;
- `workflow_status = 'published'`;
- `content_version = 5` (integer);
- `source_record_id` is the exact Supabase source row ID;
- `record` is the complete source `content` JSONB without content changes;
- `record.postcode` matches the destination `postcode`.

Do not create a new content version by editing facts. V5 is the publication/version metadata for the already completed record.

---

## 4. Check the exact Neon target before writing

Query only `public.czechia_cap_records` for the exact target `postcode` and, separately if necessary, the exact `source_record_id`. Do not scan or count the table.

Interpret the result carefully:

1. **No row with this postcode and no row with this source ID:** the target is eligible for a new single-row insert.
2. **Exactly one row with both the same postcode and same source ID:** do not insert a duplicate. Compare the existing target row with the prepared V5 destination record. If it is already exactly the expected V5/published record, proceed to the read-back verification and report that publication was already present. If it differs, stop and report the conflict; do not overwrite it automatically.
3. **A postcode collision with a different source ID, or a source ID collision with a different postcode:** stop. Never overwrite, delete, reassign or merge the conflicting row.
4. **Multiple or ambiguous matches:** stop and report the conflict.

Never use destructive upsert behavior. Never use `ON CONFLICT DO UPDATE`. Do not overwrite any existing Neon record.

---

## 5. Insert the one V5 published record into Neon Production

Only after all previous checks pass, insert the prepared destination record into the existing Neon table:

`neondb.public.czechia_cap_records`

Requirements:

- Insert only the one exact Czech postcode authorized by Muse.
- Use the mapping and values defined above.
- Use insert-only semantics. If a uniqueness conflict occurs, stop and inspect the exact row; do not retry blindly.
- Preserve the original source row ID as `source_record_id`.
- Do not modify the source Supabase `content` or change its `validated` status in this step.
- Do not publish any neighboring postcode or any other country.
- Do not create branches, snapshots, backups, exports, restore SQL, Dropbox files or read-only locks. None of these actions is authorized by this prompt.
- Do not alter schema, indexes, RLS, triggers or database configuration.

If the insert times out or returns an ambiguous result, do not repeat it immediately. First read the exact target postcode/source ID from Neon to determine whether the insert succeeded. Retry only if the exact row is confirmed absent and the operation is safe.

---

## 6. Mandatory targeted Neon read-back

After the insert, read back only the exact target row from Neon. Verify all of the following:

- exactly one row exists for the target postcode;
- `postcode` equals the requested five-digit postcode;
- `source_record_id` equals the Supabase source row ID;
- `workflow_status = 'published'`;
- `content_version = 5`;
- `record.postcode` equals the target postcode;
- the complete Neon `record` JSONB is identical to the source Supabase `content` JSONB;
- the record contains the expected complete facts and all seven language sets, without silently omitting content.

Perform comparisons locally on the two exact records already retrieved. Do not query unrelated rows or run a database-wide comparison. If a safe exact JSONB equality check is available, use it; otherwise compare the retrieved exact JSON values locally.

**Publication succeeds only when every required read-back check passes.**

If any check fails:
- do not claim publication is complete;
- do not mark the record as successfully published in the report;
- do not advance to the next postcode;
- do not attempt destructive repair;
- report the precise mismatch and stop for a safe, explicit next step.

---

## 7. Completion report to Muse

Only after the targeted Neon read-back passes, send Muse a concise report. Never send Muse the JSON or any part of `facts[]`.

Use this format:

```text
PSČ: XXXXX
V5 conversion: PASS
Neon target: neondb.public.czechia_cap_records
Insert: PASS (one exact row) / ALREADY PRESENT AND VERIFIED
source_record_id: MATCH
workflow_status: published
content_version: 5
record.postcode: MATCH
JSONB source-to-target equality: PASS
Neon targeted read-back: PASS
Publication: COMPLETE
```

If any check is not confirmed, report `PUBLICATION: BLOCKED` and the exact reason. Do not use the word HOTOVO or COMPLETE unless every mandatory read-back check passed.

After a successful report, wait for Muse's next instruction. Muse will identify the next postcode using the current `data/czechia/sequence.json` and the latest valid checkpoint. Do not select, guess or begin the next postcode yourself before that instruction.

---

## 8. Operational safety and efficiency

- Process exactly one postcode per execution.
- Use targeted reads and one sequential insert; avoid broad scans, polling and repeated full-record output.
- Never send the full JSON to Muse. Keep all data transfer between databases inside the authorized tools.
- Do not compare Supabase and Neon beyond the exact source and target records needed for this one publication.
- Do not modify `schema.json`, `CONTENT_STANDARD.md`, `sequence.json`, `prompt_rework.md), `prompt_muse.md) or any other project standard.
- Do not create GitHub or database branches.
- On HTTP 429, timeout or 5xx, stop repeated calls, respect `Retry-After` if supplied, and verify the exact operation state before any retry. Never issue blind duplicate inserts.
- Never claim a successful write without a successful targeted Neon read-back.

## Core rule

**Muse authorizes the exact postcode. The main assistant reads its validated Supabase row, prepares V5 metadata, inserts one published record into Neon Production, verifies the exact row by read-back, reports completion to Muse, and waits for Muse to assign the next postcode from sequence.json.**

## Obnova nového chatu a nejednoznačný výsledek zápisu

Pokud tento prompt spouští nový chat po vyčerpání kontextu, nepředpokládej, že předchozí Neon operace selhala nebo uspěla. Nejprve načti `data/czechia/WORKFLOW_CHECKPOINT.md`, ověř výslovný pokyn Muse pro přesné PSČ a poté proveď cílené kontroly popsané v tomto promptu.

- Pokud Supabase přesný řádek stále potvrzuje jako `validated` a Muse autorizovala toto PSČ, pokračuj od publikačního kroku.
- Pokud Neon zápis mohl být proveden před ukončením původního chatu, proveď nejprve přesný Neon read-back podle sekce 4 a 6. Správný existující V5/published záznam ověř a neduplikuj.
- Pokud přesný Neon záznam chybí a žádná kolize neexistuje, proveď jeden bezpečný insert podle tohoto promptu.
- Pokud je stav nejednoznačný, existuje kolize nebo chybí přesná autorizace Muse, zastav a vrať `PUBLICATION: BLOCKED`.
- Po potvrzeném Neon read-backu aktualizuj `WORKFLOW_CHECKPOINT.md` na `PUBLISHED` ještě před oznámením dokončení Muse. Pokud se aktualizace checkpointu nepodaří, databázový read-back zůstává důkazem publikace; nový chat jej musí znovu ověřit.

