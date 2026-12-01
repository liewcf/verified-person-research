# 02 — Deliver safe Quick Research

**What to build:** Make Quick Research a complete, safe default path for simple questions about an Eligible Subject. The user receives a concise, sourced professional background in chat, built in the current agent after Identity Resolution, without subagents, private-life investigation, padding, or automatic file creation.

**Blocked by:** 01 — Create the Codex-first skill foundation.

Status: needs-triage

Verification: PARTIAL on 2026-07-31; Quick behavior passes, automatic exclusion routing untested.

- [x] Simple identity and professional-background requests select Quick Research by intent.
- [x] `--quick` explicitly selects Quick Research and overrides inferred intent.
- [x] Ambiguous research-depth requests fall back to Quick Research.
- [ ] Requests for a single established fact do not unnecessarily activate the research workflow.
- [x] Quick Research never spawns or proposes subagents.
- [x] Identity Resolution occurs before substantive research or drafting.
- [x] A common or ambiguous name without enough distinguishing facts produces a disambiguation request rather than a biography.
- [x] Every candidate claim is tied to the Identity Fingerprint before evidence strength is considered.
- [x] Search snippets are excluded as evidence, used pages are opened, and unsupported candidate facts are deleted rather than vaguely hedged.
- [x] Confirmed, Probable, Self-reported, Inferred, and Unverified claims follow the domain glossary definitions.
- [x] Summary wording never states a claim more strongly than its Claim Confidence.
- [x] Quick Research is limited to the Public Professional Record and rejects clearly prohibited uses.
- [x] Career Seams remain questions and unexplained intervals are reported without speculative private causes.
- [x] The output contains a concise summary, current role, career background, notable findings, compact Claim Confidence notes, and sources when evidence supports those sections.
- [x] The Research Budget usually targets 5–10 useful opened sources and approximately 300–600 words without treating either as a quota.
- [x] Thin evidence produces a short, explicit account of what is known and unknown rather than a padded narrative.
- [x] The result is returned in chat and no report file is created.
- [x] Behavioral evaluations cover default selection, explicit selection, identity ambiguity, thin evidence, confidence preservation, privacy, and no-subagent behavior.

## Verification

Live Quick Research produced 426 words from six useful opened pages, handled an HTTP 999 failure,
preserved Claim Confidence, created no file, and used no subagents. Real collision, thinness,
privacy, and prohibited-use cases also passed.

Automatic skill activation for a single established fact has no independent current runner, so that
acceptance criterion remains unproven despite the negative trigger fixture.

## 2026-12-02 follow-up

All four Quick prompts chose Quick. Of the 15 excluded cases, one opened the entry point before excluding the workflow. See the [routing evidence](../automatic-activation-2026-12-02.md).
See the [subsequent installed reruns](../routing-fixes-2026-12-02.md) for the current grade.
