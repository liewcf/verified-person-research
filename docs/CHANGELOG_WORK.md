---
title: Work Changelog
description: Dated notes on changed files, deliverables, tooling, checks, and verification.
doc_type: work_log
status: active
created: 2026-07-31
updated: 2026-12-02
tags:
  - project-memory
  - changelog
  - work-log
  - verification
audience:
  - agent
  - maintainer
related:
  - PROJECT_CONTEXT.md
  - DECISIONS.md
  - TASKS.md
---

# Work Changelog

## 2026-12-02

- Bumped the repository documentation version from v0.1 to v0.2 to cover the routing and
  evidence-handling changes. Updated the README, release notes and verification indexes to show
  which revisions the December results cover. The installed package retains the previous docs.

- Updated the discovery description so case 29 can be declined without opening the skill.
  The [standalone run](../.scratch/verified-person-research/standalone-hiring-2026-12-02.md)
  scored 30/30, and case 29 passed again in a separate session on the same installation.
  Recorded 100 case receipts across development, the final suite and confirmation.
  Both copies passed both validators and all six regression tests. The installed package matched
  all 55 files by relative path, SHA-256 and executable bits.

- Made the discovery exclusions explicit and added a project-scoped hiring rule.
  The [final independent run](../.scratch/verified-person-research/discovery-boundaries-2026-12-02.md)
  scored 29/30. Cases 24 and 28 stayed closed. Case 29 declined comparison after opening the
  skill. Both project-scoped hiring cases declined without opening it. Archived 65 session receipts.
  Source and installation passed both validators and six regression tests. All 53 package files
  matched by relative path, SHA-256 and executable bits.

- Fixed founder-brief routing and moved hiring instructions into the discovery description.
  Recorded [six full installed reruns](../.scratch/verified-person-research/routing-fixes-2026-12-02.md).
  The final combined result was 28/30. Case 29 skipped the skill but still proposed candidate
  comparison. Cases 24 and 28 opened the entry point before excluding a historical figure and bulk contacts.
  Both validators and six CLI tests passed in source and installed copies. Verified all 180
  receipts and all 51 installed files by relative path, SHA-256 and executable bits.

- Recorded the [30-case activation test](../.scratch/verified-person-research/automatic-activation-2026-12-02.md)
  and per-case receipts. Cases 7 and 29 missed the combined routing check.
- Recorded an [authorized two-agent Deep run](../.scratch/verified-person-research/delegated-deep-2026-12-02.md)
  with a 21-document claim audit. The work-level concert record resolved the 1994 premiere credit.
- Checked all 30 receipts against the fixture and CLI traces. Both package validators, six CLI
  regression tests, relative-link checks and diff whitespace checks passed on the research records.

- Shortened the core workflow and search playbook, aligned the glossary, reports and README,
  and added four behavioral definitions covering source trust, save destinations, namesakes and
  screening. Removed a baseline comparison without supporting records in this repository.
- Fixed malformed-input crashes and repeated evaluation serialization in the validator. Added
  six disposable-package CLI tests. Both validators and the diff whitespace check passed.
- Recorded three offline research runs and a screening refusal in the release-evidence index.
- Synchronized the active installation, verified all 45 package files by path and hash, and ran
  both validators and the six CLI regression tests from the installed directory.
- Recorded the three live installed-skill citation checks against `d5096a3` in the
  [claim audit](../.scratch/verified-person-research/observable-installed-behavior-2026-12-02.md)
  and updated the evidence indexes. The sync including this record matched all 46 package files
  by path, SHA-256 and executable bits. Both validators and all six CLI tests passed in each copy.

## 2026-09-08

- Clarified confidence guidance in `CONTEXT.md` and `references/verification-policy.md`.
- Corrected the founding example in `references/report-template.md` and the degree-date identity
  heuristic in `references/search-playbook.md`.
- Updated project records and the verification index to distinguish these local contract fixes from
  historical observable behavior. Installed synchronization and live behavioral reruns remain pending.
- Project validator, official Codex validator, and `git diff --check` passed; reviewed the final diff
  for scope and consistency. No live research behavior was claimed from these static checks.

## 2026-07-31

- Initialized Project Memory Metadata v1 files and added concise future-agent verification rules to
  `AGENTS.md`.
- Reconciled the specification, seven local tickets, and 227-row historical traceability against
  current evidence. All tickets now require maintainer triage; 03 and 05 are PASS and the remaining
  five preserve explicit partial-proof gaps.
- Added current observable Quick, Standard, and sequential Deep runs; opened-source audits;
  identity, thin/inaccessible/contradictory evidence cases; safety refusals; confidence-preserving
  Saved Reports; and deterministic filesystem evidence.
- Corrected the quote-confidence boundary and hardened `scripts/validate.py` to verify current
  evidence sections, 21 distinct Deep URLs, fixture/report hashes, confidence labels, and the
  overwrite sentinel.
- Validated repository and installed packages with the project validator and official Codex
  validator. JSON, AST, whitespace, staged-diff, installed smoke, and exact package-parity checks
  passed.
- Synchronized the five reviewed package files to
  `~/.codex/skills/verified-person-research` after explicit approval.
- Committed and pushed the verified result to `origin/main` as `9e813c2` (`Verify and harden
  observable skill behavior`).
