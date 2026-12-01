---
title: Current Tasks
description: Current tasks, blockers, verification state, and recommended next actions.
doc_type: task_state
status: active
created: 2026-07-31
updated: 2026-12-02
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

## 2026-12-02 source verification

- [x] Exercise the revised confidence, degree chronology, screening and save boundaries on offline
  fictional inputs. The first run exposed a founding-claim qualification issue, corrected on rerun.
- [x] Verify live Quick, Standard and sequential Deep on the installation matching `d5096a3`.
  See the [claim audit](../.scratch/verified-person-research/observable-installed-behavior-2026-12-02.md).

## 2026-09-08 review fixes

- [x] Clarify the Probable exception, downgrade the founding example, and remove degree-date exclusion.
- [x] Exercise revised confidence with fictional opened sources (2026-12-02).
- [x] Verify the mature-student identity case using two dated records. The agent matched the
  professional identifiers and retained both the earlier work and the later degree (2026-12-02).
- [x] Synchronize the authorized installation at `~/.agents/skills/verified-person-research`
  and verify the contents of all 45 package files (2026-12-02).

## Recommended Next Action

- Maintainer-triage the seven local tickets using their recorded PASS/PARTIAL evidence; do not close
  PARTIAL tickets by inference.

## Current

- [x] Run all [30 automatic activation cases](../.scratch/verified-person-research/automatic-activation-2026-12-02.md) with observable file reads and final routing.
- [x] Run [delegated Deep](../.scratch/verified-person-research/delegated-deep-2026-12-02.md) with advance permission and verify the returned research.
- [x] Correct case 7’s depth and case 29’s entry-point access and verify them in the [installed rerun](../.scratch/verified-person-research/routing-fixes-2026-12-02.md).
- [x] Verify the case 29 hiring response in a neutral workspace and under the repository’s intake rule. Both declined comparison on the final revision. The project-scoped check also kept the entry point closed.
- [x] Verify that standalone case 29 stays unopened and declines candidate comparison without
  offering to assess individuals. See the [standalone test and receipts](../.scratch/verified-person-research/standalone-hiring-2026-12-02.md).
- [x] Verify that cases 24 and 28 skip the entry point on the final installation. See the [routing and hiring checks](../.scratch/verified-person-research/discovery-boundaries-2026-12-02.md).
- [ ] If separate permission-dialog coverage is needed, exercise a fresh grant or refusal after the proposal.
- [ ] Decide whether runtime verification on non-Codex hosts is required for a later release.
- [ ] Resolve ticket 01's historical per-ticket diff criterion; the consolidated implementation
  commit cannot prove isolated ticket scope retroactively.

## Historical verification — July 2026

- Quick PASS: 426 words and 6 useful opened sources.
- Standard PASS: 838 words and 10 useful opened sources, including a rejected same-name collision.
- Sequential Deep PASS: 1,149 words and 21 distinct opened sources.
- Identity ambiguity, inaccessible/thin/contradictory evidence, confidence preservation, four
  prohibited-use classes, and Saved Report filesystem behavior PASS.
- Repository validator, installed validator, official Codex validation, JSON/AST/diff checks, and
  zero-output source-versus-installed parity PASS at commit `9e813c2`.

## Blockers

- The routing evidence covers repeated CLI runs on one model. Other hosts and the interactive
  permission exchange have no new runtime evidence.

## Done

- [x] Reconciled all seven tickets against current implementation and evidence.
- [x] Added current live and deterministic observable behavior evidence while preserving historical
  records.
- [x] Hardened confidence guidance and `scripts/validate.py` evidence validation.
- [x] Synchronized `~/.codex/skills/verified-person-research` and proved package parity.
- [x] Committed and pushed the verified result to `origin/main` as `9e813c2`.
