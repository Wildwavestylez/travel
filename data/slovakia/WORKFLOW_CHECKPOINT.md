# SLOVAKIA — WORKFLOW CHECKPOINT

> Rolling cross-session coordination checkpoint for the single active Slovak postcode workflow. Detailed audit findings remain in the exact audit-scope ledger under `data/slovakia/audits/`. This file must never contain record JSON, facts, translations, source lists, credentials or research notes.

## Current state

- Phase: IDLE
- Active postcode: none recorded
- Active audit scope: none recorded
- Last confirmed rework: not initialized in this checkpoint
- Last confirmed audit: not initialized in this checkpoint
- Last confirmed Neon publication: not initialized in this checkpoint
- Dropbox backup: not requested / not started
- Next action: before starting work, read the current `data/slovakia/sequence.json`, inspect record statuses in canonical sequence order, read any relevant audit-scope ledger, and follow `data/slovakia/prompt_rework.md` or `data/slovakia/prompt_audit.md` as applicable. Do not infer a current postcode or next item from this initial checkpoint.

## Allowed phases

- IDLE
- REWORK_IN_PROGRESS
- REWORK_COMPLETE
- AUDIT_IN_PROGRESS
- AUDIT_COMPLETE_WAITING_FOR_USER
- PUBLICATION_IN_PROGRESS
- PUBLISHED
- BACKUP_PENDING_USER_AUTHORIZATION
- BACKUP_IN_PROGRESS
- COMPLETE
- BLOCKED

These coordination phases do not replace record `status` values (`placeholder`, `validated`, `published`), Neon `workflow_status`, or audit-ledger results.

## Update rules

- Maintain this one rolling checkpoint; do not create one checkpoint per postcode.
- Update it only at safe, confirmed milestones: work start, completed rework, audit completion, explicit publication authorization, confirmed Neon publication, and separately authorized backup completion.
- Record exact five-digit postcode(s) or exact scope, phase, last confirmed result, and one concrete next action. Keep it short.
- Determine processing order only from the current `data/slovakia/sequence.json` single `sequence` array. Never import Czech `groups` logic, sort independently, skip entries or invent a position.
- Rework completion means GitHub record save and required `database_index.json` synchronization are confirmed, with record status `validated`. It does not mean audit or publication.
- Audit completion means the exact audit scope passed and the audit ledger is saved. It does not authorize V5, `published`, Neon writes or Dropbox backup.
- Publication may begin only after the user's explicit V5 + published authorization for the exact audited scope. Muse cannot grant this authorization.
- Mark PUBLISHED only after the targeted Neon batch read-back confirms the exact scope, `workflow_status = published`, JSON `record.status = published` and expected V5 payload.
- Dropbox backup is a separate final operation and requires explicit user authorization. Mark complete only after Dropbox read-back verification.
- On any unresolved issue, mark BLOCKED and record the precise blocker and safe next action.
- Never mark a phase complete based only on chat text, timeout, spinner or attempted write. If a write may have succeeded before interruption, verify the exact affected state before retrying.
- Do not modify schema, Content Standard, Country Profile, sequence, database schema, RLS, indexes or production records as part of checkpoint maintenance.
