# CZECHIA — WORKFLOW CHECKPOINT

> Rolling checkpoint for the single active Czech postcode workflow. This file is navigation metadata only; Supabase and Neon remain authoritative for persisted records. Never store JSON, facts[], translations, credentials or full research notes here.

## Current state

- Current postcode: 41108
- Phase: PUBLISHED
- Last confirmed operation: V5 publication to Neon Production and exact-row read-back passed for 41108 (2026-12-09)
- Last fully published postcode: 41108
- Supabase targeted read-back: PASS (source row ID 9527; status validated; data_version 1; 16 facts; all 7 languages 16/16; 0 null locations; 0 missing location source links)
- Neon targeted read-back: PASS (exactly one row; source_record_id 9527; workflow_status published; content_version 5; record.postcode 41108; 16 facts; all 7 languages; JSONB source-to-target equality)
- Muse instruction: explicit CONTINUE TO NEON received for exact postcode 41108 (2026-12-09); publication completed
- Muse-authorized postcode: 41108 (published)
- Next expected postcode: 41111 (according to sequence.json)
- Exact next action: Wait for Muse's instruction for the next postcode. Do not start 41111 without explicit instruction.

## Allowed phase values

- IDLE
- REWORK_IN_PROGRESS
- SUPABASE_VALIDATED
- NEON_PUBLICATION_PENDING
- PUBLISHED
- BLOCKED

These are checkpoint labels only. They do not replace Supabase `status = validated` or Neon `workflow_status = published`.

## Update rules

- Maintain this one file; do not create one checkpoint per postcode.
- Update it at every safe milestone listed in `prompt_rework.md` and `Prompt_neon.md`.
- Before starting a postcode, record its exact five-digit code and set `REWORK_IN_PROGRESS`.
- After Supabase exact-row read-back passes, set `SUPABASE_VALIDATED`.
- After Muse explicitly authorizes the exact postcode with `CONTINUE TO NEON`, set `NEON_PUBLICATION_PENDING` and record that exact authorization.
- Only after Neon exact-row read-back passes, set `PUBLISHED` and update the last fully published postcode.
- On any unresolved issue, set `BLOCKED` and record the precise blocker and safe next action.
- Never mark a phase complete based only on chat text, a timeout, a spinner, or an attempted write. Confirm with targeted database read-back.
- If an operation may have succeeded before interruption, inspect the exact row before retrying. Never repeat an UPDATE or INSERT blindly.
- If interruption happens during content creation before Supabase is confirmed validated, restart the current postcode from the beginning under `prompt_rework.md`; do not reuse unverified partial content.
- If Supabase is confirmed validated, do not redo completed rework merely because the chat changed; resume at Muse's publication gate.
- After PUBLISHED, read the current `sequence.json` and follow Muse's next-postcode instruction.
- Do not modify schema, Content Standard, sequence, database schema, RLS or indexes as part of checkpoint maintenance.
- Keep this file short. Store only current state and the exact next action, not the history of every postcode.

## Recovery rule

A new chat must read this checkpoint and the relevant prompts, then verify the exact active postcode in Supabase and, when publication may have started, Neon. The checkpoint guides recovery; database read-back decides what actually happened.
