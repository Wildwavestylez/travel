# Austria — TRAVEL data

This directory contains the approved country-specific specification and the production data area for Austrian geographic PLZ records.

## Current project status

**STATUS: PRODUCTION INPUT COMPLETE**

- **Country methodology and technical foundation:** complete and approved.
- **Geographic PLZ sequence:** populated and in production.
- **Sequence size:** 2,234 entries, from `1010` to `9992`.
- **Sequence structure check:** 2,234 unique four-digit strings in strictly ascending numeric order; the `count` field matches the actual array length. This is a structural check, not a substitute for claim-specific postal or geographic verification during record work.
- **Record production:** handled separately, one PLZ record at a time through the lifecycle below. Completion of the sequence does not mean that every record has already been reworked, audited or published.

The sequence was populated after the initial project setup. Any older statement describing it as empty, a scaffold, pending population or a future preparation task is obsolete and must not be used as the current project status.

## Core files

- `schema.json` — approved shared TRAVEL record structure. It matches the Czech technical schema, with the Austrian four-digit PLZ pattern and country-specific descriptions.
- `location_types.json` — country-local copy of the shared 130-entry controlled fact-location type dictionary. Its identifiers and order match the Czech dictionary and the schema enum.
- `COUNTRY_PROFILE.md` — approved Austrian postal, geographic, administrative and source-authority specification.
- `CONTENT_STANDARD.md` — approved TRAVEL editorial, research, evidence, geographic, translation and production-lifecycle standard adapted to Austria. PLZ is the content layer; administrative divisions are supporting search metadata.
- `prompt_rework.md` — approved operational instructions for full research and rework, including mandatory Austrian authority routing.
- `prompt_audit.md` — approved, separate final-audit instructions and publication gates.
- `sequence.json` — populated canonical Austrian geographic PLZ inventory and authoritative production work order (2,234 entries).
- `records/{postcode}.json` — one flat JSON file per sequence item, following the approved record lifecycle.
- `../../scripts/austria_postcode_sequence.py` — read-only source comparison for the existing sequence. It must not reset production metadata or rewrite the canonical inventory.

## Production unit and inclusion rule

One Austrian four-digit geographic PLZ is one project indexing/content unit. Preserve the complete four-digit code as a string. Do not split it into records for individual streets, buildings, house numbers or other tiny postal subdivisions. Research the full defensible geographic scope of the selected PLZ and include relevant discoveries within that scope. Where a code covers several localities, represent that coverage without creating duplicate micro-records.

**Geographic PLZ only:** include a code only when reliable evidence establishes that it identifies a real geographic delivery area or territory that can be researched as a place. Exclude PO-box/Postfach-only codes, company-specific or institution-specific codes without their own geographic territory, post-office/branch codes, sorting and distribution-centre codes, and other purely operational or non-geographic codes. A company located inside an ordinary geographic PLZ does not make that PLZ a company-specific code.

Do not assume that a PLZ has a precise polygon. If official sources establish only associated municipalities, localities or address points, record only that supported relationship. Never invent boundaries or assign every place in a municipality to a PLZ without evidence.

## Source access policy — online first

Use authoritative public online sources as the default research method. Do not create a bulk-download pipeline or maintain local copies of national datasets merely for convenience. Consult official online registers and search interfaces directly; use an official downloadable file only when a required fact cannot be reliably established online or when a reproducible comparison genuinely requires it. Record the exact source, relevant page/dataset and verification date.

## Approved data workflow

`Populated sequence → record file (placeholder, where applicable) → full rework → schema validation (validated) → separate final audit → V5 preparation → explicit approval → published on GitHub → copy published record to Neon`

GitHub is the authoritative working and publication source. Rework and audit are performed against GitHub working records. Failed records return to rework. Only records that pass the final audit and V5 preparation may be marked `published`. Neon receives the published GitHub copy and is not used as an alternative editing source.

### Record status meanings

| Status | Meaning |
|---|---|
| `placeholder` | A working file exists but has not yet received full content rework. |
| `validated` | Full rework is complete and the record passes technical/schema validation; it is ready for the separate final audit. |
| `published` | Final audit, V5 preparation and explicit approval are complete; the GitHub record is approved for copying to Neon. |

A record's status describes that individual record only. It does not describe the completion of the sequence, country methodology or another record. Do not mark a record `validated` or `published` merely because its file exists.

## Using the production sequence

The populated `sequence.json` is the canonical inventory and work order. Select the requested or next assigned PLZ from this file and work on its corresponding record using `schema.json`, `CONTENT_STANDARD.md` and `prompt_rework.md`. The separate audit, V5 preparation, approval and publication steps follow the established record lifecycle above.

Ordinary record production does not require rebuilding, repopulating or changing the sequence. A sequence change is a separate inventory-maintenance operation: identify the exact discrepancy, verify it against the competent postal and geographic sources, and make a reviewed update only when the evidence supports it.

## Documentation scope

This README records stable project decisions, the approved production architecture and the verified state of durable project inputs. It is not a live task tracker and must not be used to report temporary work-in-progress, the next record being processed, or short-lived task states.

Record lifecycle values (`placeholder`, `validated`, `published`) belong to the individual JSON records and describe their actual data state. They must not be used as labels for the country project, the sequence or the documentation.

Do not add transient progress labels such as “in progress”, “pending”, “not yet done” or “to be completed” to this country-level documentation. A short production task may be completed in the same session; its temporary state does not belong in a durable project specification. Update this README only when a lasting project decision, production rule or durable input changes. Never preserve an obsolete setup note after the underlying setup work has been completed.
