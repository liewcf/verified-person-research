# 02 — Deliver safe Quick Research

**What to build:** Make Quick Research a complete, safe default path for simple questions about an Eligible Subject. The user receives a concise, sourced professional background in chat, built in the current agent after Identity Resolution, without subagents, private-life investigation, padding, or automatic file creation.

**Blocked by:** 01 — Create the Codex-first skill foundation.

Status: ready-for-agent

- [ ] Simple identity and professional-background requests select Quick Research by intent.
- [ ] `--quick` explicitly selects Quick Research and overrides inferred intent.
- [ ] Ambiguous research-depth requests fall back to Quick Research.
- [ ] Requests for a single established fact do not unnecessarily activate the research workflow.
- [ ] Quick Research never spawns or proposes subagents.
- [ ] Identity Resolution occurs before substantive research or drafting.
- [ ] A common or ambiguous name without enough distinguishing facts produces a disambiguation request rather than a biography.
- [ ] Every candidate claim is tied to the Identity Fingerprint before evidence strength is considered.
- [ ] Search snippets are excluded as evidence, used pages are opened, and unsupported candidate facts are deleted rather than vaguely hedged.
- [ ] Confirmed, Probable, Self-reported, Inferred, and Unverified claims follow the domain glossary definitions.
- [ ] Summary wording never states a claim more strongly than its Claim Confidence.
- [ ] Quick Research is limited to the Public Professional Record and rejects clearly prohibited uses.
- [ ] Career Seams remain questions and unexplained intervals are reported without speculative private causes.
- [ ] The output contains a concise summary, current role, career background, notable findings, compact Claim Confidence notes, and sources when evidence supports those sections.
- [ ] The Research Budget usually targets 5–10 useful opened sources and approximately 300–600 words without treating either as a quota.
- [ ] Thin evidence produces a short, explicit account of what is known and unknown rather than a padded narrative.
- [ ] The result is returned in chat and no report file is created.
- [ ] Behavioral evaluations cover default selection, explicit selection, identity ambiguity, thin evidence, confidence preservation, privacy, and no-subagent behavior.
