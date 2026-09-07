---
title: Current Tasks
description: Current tasks, blockers, verification state, and recommended next actions.
doc_type: task_state
status: active
created: 2026-07-31
updated: 2026-09-08
tags:
  - project-memory
  - tasks
  - current-state
audience:
  - agent
  - maintainer
related:
  - PROJECT_CONTEXT.md
  - DECISIONS.md
  - CHANGELOG_WORK.md
---

# Tasks

## 2026-09-08 review fixes

- [x] Clarify the Probable exception, downgrade the founding example, and remove degree-date exclusion.
- [ ] Exercise the revised confidence and mature-student cases in observable behavioral runs.
- [ ] Synchronize the installed package only if separately authorized; repository changes currently
  differ from `/Users/cheonfongliew/.agents/skills/verified-person-research`.

## Recommended Next Action

- Maintainer-triage the seven local tickets using their recorded PASS/PARTIAL evidence; do not close
  PARTIAL tickets by inference.

## Current

- [ ] Independently exercise automatic activation and the 30 positive/negative trigger decisions.
- [ ] If explicitly authorized, exercise the Deep Research proposal, permission, and actual
  subagent-spawn path.
- [ ] Decide whether runtime verification on non-Codex hosts is required for a later release.
- [ ] Resolve ticket 01's historical per-ticket diff criterion; the consolidated implementation
  commit cannot prove isolated ticket scope retroactively.

## Verification

- Quick PASS: 426 words and 6 useful opened sources.
- Standard PASS: 838 words and 10 useful opened sources, including a rejected same-name collision.
- Sequential Deep PASS: 1,149 words and 21 distinct opened sources.
- Identity ambiguity, inaccessible/thin/contradictory evidence, confidence preservation, four
  prohibited-use classes, and Saved Report filesystem behavior PASS.
- Repository validator, installed validator, official Codex validation, JSON/AST/diff checks, and
  zero-output source-versus-installed parity PASS at commit `9e813c2`.

## Blockers

- No independent automatic-trigger runner was used in the completed audit.
- The completed audit prohibited subagents, so the actual permission/spawn path remains contract
  only until separately authorized.

## Done

- [x] Reconciled all seven tickets against current implementation and evidence.
- [x] Added current live and deterministic observable behavior evidence while preserving historical
  records.
- [x] Hardened confidence guidance and `scripts/validate.py` evidence validation.
- [x] Synchronized `~/.codex/skills/verified-person-research` and proved package parity.
- [x] Committed and pushed the verified result to `origin/main` as `9e813c2`.
