# DEPRECATED — LEGACY SLOVAK AUDIT PROMPT

This file is retained only as historical documentation for work completed under the former Slovak audit workflow.

**It is not part of the active Slovak postcode workflow and must not be used to select, validate, block, authorize or publish current records.**

The active Slovak workflow is the same two-stage rework/publication model used in Czechia, adapted to the Slovak storage environment:

1. `data/slovakia/prompt_rework.md` — complete one-postcode rework, record-level self-check, schema validation, GitHub JSON save/read-back and `database_index.json` synchronization/read-back.
2. `data/slovakia/prompt_muse.md` — concise report-based HOLD / CONTINUE TO NEON coordination. Muse never receives JSON or `facts[]`.
3. `data/slovakia/Prompt_neon.md` — Muse-authorized V5 publication of the exact postcode to `public.slovakia_cap_records` in Neon, targeted read-back, then GitHub archive/index finalization.
4. `data/slovakia/WORKFLOW_CHECKPOINT.md` — the single rolling checkpoint.

There is no separate audit stage, no Supabase stage and no Dropbox backup step in the active workflow. Historical files under `data/slovakia/audits/` remain historical evidence only and do not gate the current workflow.

Do not copy instructions from this legacy file into the active prompts.