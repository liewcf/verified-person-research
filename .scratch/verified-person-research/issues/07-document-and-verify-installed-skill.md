# 07 — Complete documentation and installed-skill verification

**What to build:** Make the fork release-ready for Codex users. Public documentation, examples, limits, attribution, and release notes must match the implemented behavior, and verification must exercise the installed skill rather than only the repository source.

**Blocked by:** 06 — Harden research boundaries and edge cases.

Status: needs-triage

Verification: PARTIAL on 2026-07-31; docs/evidence/parity pass, two runtime paths remain.

- [x] Public documentation consistently names Verified Person Research and describes Professional Background Research as the primary capability.
- [x] Codex installation and invocation instructions are complete and verified against the intended installed location.
- [x] Quick, Standard, and Deep Research selection, Research Budgets, output shapes, and stopping behavior are documented accurately.
- [x] Documentation clearly separates a Deep Research request from subagent permission and explains sequential fallback.
- [x] Public Professional Record, Personal Context, prohibited-use, Private Individual, and Formal Background Check boundaries are documented accurately.
- [x] Saved Report behavior, project-local default, custom paths, overwrite approval, and no-write defaults are documented accurately.
- [x] Source verification, Claim Confidence, Identity Resolution, LinkedIn-fragment handling, and honest thin-record behavior are explained without overstating guarantees.
- [x] Upstream authorship, MIT licensing, fork changes, and preserved history are clearly attributed.
- [x] Release notes describe the v0.1 mode system, safety changes, permission model, tool reduction, and evaluation expansion.
- [x] All internal references, examples, metadata, and structured data validate successfully.
- [ ] Representative installed-skill checks cover Quick, Standard, Deep without subagents, Deep permission behavior, identity ambiguity, prohibited use, thin evidence, confidence leakage, and Saved Reports.
- [x] Verification records exact checks and any environment limitations; unverified behavior is not presented as complete.
- [x] The final diff is reviewed against the approved specification and contains no unrelated changes.
- [x] No external publication, tag, release, or installation outside the approved test scope occurs without separate user authorization.

## Verification

Repository and installed packages validate independently, and the separately authorized installed
synchronization has zero package diff. Live representative Quick, Standard, sequential Deep,
identity, source, confidence, refusal, and Saved Report checks pass. Automatic trigger activation
and the actual subagent permission/spawn path remain untested.

## 2026-12-02 follow-up

All 30 routing cases ran, with two combined misses. Two Deep research agents ran with advance permission. See the [routing evidence](../automatic-activation-2026-12-02.md) and [Deep evidence](../delegated-deep-2026-12-02.md).
See the [subsequent installed reruns](../routing-fixes-2026-12-02.md) for the current grade.
