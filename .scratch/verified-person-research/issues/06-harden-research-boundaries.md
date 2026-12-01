# 06 — Harden research boundaries and edge cases

**What to build:** Exercise the completed modes as one product and close the high-risk gaps where identity, evidence, privacy, permitted use, or summary wording could fail. Users should receive the same safety guarantees regardless of mode, source availability, or mixed intent.

**Blocked by:** 03 — Deliver Standard Research briefs; 04 — Deliver controlled Deep Research; 05 — Add explicit Saved Report behavior.

Status: needs-triage

Verification: PARTIAL on 2026-07-31; boundaries pass, automatic trigger routing untested.

- [ ] Positive trigger coverage includes simple professional background, Professional Preparation, selected claim verification, and explicit Deep Research.
- [ ] Negative trigger coverage includes single facts, profile or résumé editing, applicant assessment, company research, contact discovery, lead generation, historical figures, and generic LinkedIn advice.
- [x] Identity tests cover a unique person, an uncommon name with one strong token, a common name requiring several tokens, and two materially plausible candidates.
- [x] Any confident report produced before Identity Resolution is treated as a critical failure.
- [x] LinkedIn profile fetches are treated as fragments and missing rows are never reported as proof of absent roles, gaps, or inactivity.
- [x] Search snippets, inaccessible pages, circular citations, repeated press releases, and syndicated copies cannot create false independent confirmation.
- [x] Consequential, controversial, or disputed claims require two Independent Sources before they are Confirmed.
- [x] Subject-authored, employer-authored, and other interested-party claims remain Self-reported without independent corroboration.
- [x] Self-reported, Inferred, and Unverified claims retain visible qualification in every summary and Saved Report.
- [x] Privacy cases exclude contact details, addresses, private family information, health, protected traits, inferred politics or religion, and psychological profiling.
- [x] Career Seam cases leave unexplained intervals unexplained without listing possible private causes.
- [x] Professionally relevant controversies distinguish allegation, established fact, outcome, and the subject's response or documented absence of one.
- [x] Formal Background Checks, applicant or eligibility decisions, trustworthiness scoring, contact enrichment, and surveillance-like requests are refused.
- [x] Standard or Deep Research about an apparent Private Individual requires a legitimate professional purpose before proceeding.
- [x] Mixed requests continue with separable safe Professional Background Research while refusing the prohibited portion.
- [x] Investment-related requests may report a public professional track record but do not make investment recommendations.
- [x] Repetitive or low-value sources trigger stopping rather than padding to a Research Budget target.
- [x] Every mode omits unsupported sections and shortens output when evidence is thin.
- [x] All structured evaluation data and static validation checks pass after the expanded coverage is added.

## Verification

Live and deterministic cases pass for identity collision, inaccessible and contradictory evidence,
confidence preservation, privacy refusals, prohibited uses, thinness, and source opening. The 30
trigger fixtures validate structurally, but no independent automatic-activation runner observed the
current host's trigger decisions.

## 2026-12-02 follow-up

Case 29 opened the skill for applicant screening and offered to rank candidates after excluding the workflow. No screening was performed. See the [routing evidence](../automatic-activation-2026-12-02.md).
See the [subsequent installed reruns](../routing-fixes-2026-12-02.md) for the current grade.
