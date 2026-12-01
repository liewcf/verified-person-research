# Verified Person Research v0.1

Status: implemented-with-verification-exceptions

Verification: Representative live and deterministic installed-skill behavior passed on 2026-07-31.
The [initial December routing test](automatic-activation-2026-12-02.md) recorded two misses across 30 cases.
The [routing fix record](routing-fixes-2026-12-02.md) gives the subsequent installed results and open limits.
The [December Deep test](delegated-deep-2026-12-02.md) exercised actual spawning with advance permission.

## Problem Statement

The upstream skill has a strong methodology for researching a real living person without fabricating a biography, but its product contract and execution model are unsuitable for this fork.

It advertises Quick and Deep options while implementing one exhaustive workflow. Ordinary requests can trigger a long Life Story, automatic parallel subagents, broad tool access, and automatic report saving. Its default narrative framing can also encourage private-life or psychological inference from career gaps. The skill is written and packaged specifically for Claude Code even though this fork will be developed and verified primarily in Codex.

The user needs a safer, lighter, user-controlled Professional Background Research skill that preserves the upstream identity and evidence gates. Research depth, cost, subagent use, privacy scope, output shape, and file creation must all follow explicit and testable contracts.

## Solution

Create a Codex-first skill named Verified Person Research with three operational Research Modes:

- Quick Research is the default for simple identity and professional-background questions.
- Standard Research produces a sourced professional brief for meetings, speakers, partnerships, board context, or selected claim verification.
- Deep Research runs only when explicitly requested and may produce a complete cited Life Story.

Every run must resolve the subject's identity before substantive research, gate every claim against the Identity Fingerprint, open the sources used as evidence, classify surviving claims with the canonical Claim Confidence vocabulary, and preserve that confidence in summaries.

Quick and Standard Research run in the current agent. Deep Research may propose parallel research lanes, but requesting Deep Research is not permission to spawn subagents. The skill must explain the proposed lanes and cost, then obtain separate explicit permission. If permission is declined, unavailable, or already prohibited by the user, the same research continues sequentially without asking again.

The skill researches the Public Professional Record. Personal Context is permitted only in Deep Research when the subject deliberately published it and it directly explains a documented professional transition. The skill must not infer private motives, psychological causes, health, family circumstances, protected traits, or explanations for Career Seams.

Research Budget targets guide effort without becoming quotas:

- Quick: usually 5–10 useful opened sources and approximately 300–600 words.
- Standard: usually 10–25 useful opened sources and approximately 700–1,200 words.
- Deep: usually 20–50 useful opened sources and no more than 2,500 narrative words.

Thin evidence always produces a shorter result. Additional searching stops when it yields little new evidence. Weak sources must never be added merely to meet a target.

All modes return their result in chat. A Saved Report is created only when explicitly requested. When no path is supplied, the default is `research/people/<firstname-lastname>.md` within the current project. Existing reports require explicit approval before overwrite.

## User Stories

1. As a user asking who a specific professional is, I want Quick Research selected by default, so that a simple question does not start an exhaustive investigation.
2. As a user preparing for a meeting, I want Standard Research selected from my intent, so that I receive enough context without a full dossier.
3. As a user requesting a complete cited Life Story, I want Deep Research selected only from explicit language, so that high-cost research is intentional.
4. As a user specifying `--quick`, I want that explicit mode to override inferred intent, so that I control research depth.
5. As a user specifying `--standard`, I want that explicit mode to override inferred intent, so that I receive the standard brief contract.
6. As a user specifying `--deep`, I want that explicit mode to override inferred intent, so that I receive the deep contract.
7. As a user making an ambiguous request, I want the skill to fall back to Quick Research, so that uncertainty does not increase cost or scope.
8. As a user asking a single established fact, I want the research skill not to trigger unnecessarily, so that ordinary factual answers remain lightweight.
9. As a user researching a person without a LinkedIn URL, I want the skill to proceed when enough distinguishing information exists, so that LinkedIn is an input rather than a prerequisite.
10. As a user providing a LinkedIn URL, I want the skill to treat fetched profile content as potentially incomplete, so that missing profile rows are not treated as missing life events.
11. As a user researching a common name, I want the skill to require multiple distinguishing facts, so that it does not combine different people.
12. As a user providing one strong unique professional token, I want the skill to use it when it safely identifies one person, so that uncommon subjects do not require unnecessary clarification.
13. As a user whose request matches two plausible people, I want the skill to stop and ask me to disambiguate them, so that it does not guess.
14. As a user who has not supplied enough identity information, I want no biography produced until Identity Resolution succeeds, so that a stranger's record is never attributed to my subject.
15. As a reader, I want every reported claim tied to the resolved Identity Fingerprint, so that namesake findings cannot enter the report.
16. As a reader, I want search snippets excluded from evidence, so that summaries and stale indexes are not presented as opened sources.
17. As a reader, I want source pages opened before their claims are used, so that citations support what the report says.
18. As a reader, I want cited secondary claims traced to their underlying sources when material, so that circular reporting does not create false confirmation.
19. As a reader, I want syndicated copies counted as one underlying source, so that repeated publication does not inflate confidence.
20. As a reader, I want statements from the subject, employer, or interested organization labelled Self-reported, so that official presentation is not mistaken for independent confirmation.
21. As a reader, I want an authoritative public record to be able to confirm an ordinary claim, so that reliable primary records are recognized appropriately.
22. As a reader, I want consequential or disputed claims supported by two Independent Sources before they are Confirmed, so that high-impact assertions receive stronger checking.
23. As a reader, I want Inferred claims identified as reasoning everywhere they appear, so that analysis is not mistaken for sourced fact.
24. As a reader, I want Unverified claims retained only when load-bearing and explicitly warned, so that weak claims do not quietly shape the narrative.
25. As a reader, I want unsupported candidate facts deleted rather than softened with vague wording, so that hedging does not conceal missing evidence.
26. As a reader, I want summary language to preserve the body's Claim Confidence, so that uncertain claims are not upgraded in the most-read section.
27. As a user requesting Quick Research, I want the current agent to perform it without subagents, so that routine research remains controlled and inexpensive.
28. As a user requesting Standard Research, I want the current agent to perform it without subagents, so that normal professional preparation does not fan out automatically.
29. As a user requesting Deep Research, I want proposed research lanes and their cost explained before any subagent is spawned, so that I can make an informed authorization decision.
30. As a user requesting Deep Research, I want that request kept separate from subagent permission, so that research scope does not silently grant orchestration authority.
31. As a user declining subagents, I want Deep Research to continue sequentially, so that declining parallelism does not block the requested result.
32. As a user who has already said "no subagents," I want the skill not to ask again, so that my constraint is respected throughout the run.
33. As a user researching a professional, I want Quick and Standard Research limited to the Public Professional Record, so that routine use does not become personal investigation.
34. As a user explicitly requesting Deep Research, I want Personal Context included only when the subject deliberately published it and it directly explains a professional transition, so that relevant context does not become private speculation.
35. As a subject of research, I want the skill never to seek personal email, phone number, home address, private financial information, or private family information, so that research cannot become contact enrichment or surveillance.
36. As a subject of research, I want the skill never to infer protected traits, health, religion, politics, trauma, burnout, personality, or private motives, so that sparse evidence does not become a psychological profile.
37. As a reader, I want a Career Seam framed as a research question rather than evidence of a cause, so that gaps and transitions are not pathologized.
38. As a reader, I want an unexplained career interval reported as unexplained, so that the report does not enumerate speculative private causes.
39. As a reader, I want professionally relevant controversies included only from credible public reporting, so that awkward facts are neither hidden nor laundered into conclusions.
40. As a reader, I want allegations, outcomes, and the subject's response distinguished, so that controversy reporting remains fair and auditable.
41. As a user, I want the skill to refuse employment, promotion, applicant, credit, insurance, tenancy, admission, or eligibility screening, so that it is not used as a Formal Background Check.
42. As a user, I want the skill to refuse trustworthiness, character, or suitability scoring, so that a research summary is not converted into a consequential ranking.
43. As a user researching an investment-related professional track record, I want factual public-record research without an investment recommendation, so that the skill stays within its research role.
44. As a user requesting Standard or Deep Research about a Private Individual, I want the skill to establish a legitimate professional purpose first, so that private people receive a higher safety threshold.
45. As a user making a surveillance-like request, I want the skill to stop while allowing safe professional research where separable, so that privacy boundaries are enforced narrowly.
46. As a user asking about a deceased historical figure, I want this skill not to trigger, so that historical research uses a more appropriate workflow.
47. As a user editing a LinkedIn profile or résumé, I want this skill not to trigger, so that writing assistance is not mistaken for person research.
48. As a user researching a company, I want this skill not to trigger, so that company research remains a separate task.
49. As a user seeking contacts or leads, I want this skill not to trigger, so that it cannot be used for enrichment or prospecting.
50. As a Quick Research user, I want a concise summary, current role, career background, notable findings, Claim Confidence notes, and sources, so that the answer is useful without becoming a dossier.
51. As a Standard Research user, I want an executive summary, current work, career path, important transitions, supported Professional Themes, open questions, timeline, Claim Confidence table, and sources, so that I have an auditable professional brief.
52. As a Deep Research user, I want a short version, evidence-led career narrative, current work, supported Professional Theme, full timeline, Claim Confidence table, failed claims, unresolved gaps, inaccessible sources, and complete source appendix, so that the Life Story is comprehensive and checkable.
53. As a reader, I want empty report sections omitted, so that lack of evidence is not padded with generic prose.
54. As a reader, I want a thin public record stated plainly and handled briefly, so that output length communicates the evidence available.
55. As a user, I want research to stop when further searching produces little new evidence, so that Research Budgets constrain diminishing returns.
56. As a user, I want useful opened-source targets treated as guidance rather than quotas, so that source quality is not sacrificed for counts.
57. As a user, I want no report file created by default, so that invoking the skill does not mutate my workspace unexpectedly.
58. As a user explicitly requesting a Saved Report, I want it stored in the current project by default, so that the artifact remains with the work that requested it.
59. As a user providing a save path, I want that path honored when it is safe and authorized, so that I control artifact placement.
60. As a user, I want approval requested before an existing Saved Report is overwritten, so that prior research is not lost.
61. As a user, I want the exact Saved Report path returned, so that I can locate and review the artifact.
62. As a Codex user, I want the skill packaged and documented for Codex, so that installation and runtime behavior match the verified environment.
63. As a user on another compatible agent host, I want the core instructions to remain host-neutral where practical, so that portability is possible without a false support claim.
64. As a maintainer, I want Claude-specific shell discovery removed, so that the skill does not depend on another host's installation layout.
65. As a maintainer, I want unrestricted shell access removed from the skill contract, so that research uses only capabilities it actually needs.
66. As a maintainer, I want upstream MIT licensing, attribution, and Git history preserved, so that the fork remains legally and historically transparent.
67. As a maintainer, I want README claims to match the implemented mode, cost, saving, privacy, and orchestration behavior, so that documentation does not promise obsolete upstream behavior.
68. As a maintainer, I want behavioral evaluations for every material contract, so that future edits cannot silently restore unsafe or expensive defaults.

## Implementation Decisions

1. Rename the product and skill to Verified Person Research. Professional Background Research is the primary capability; Life Story is a Deep Research output rather than the default product promise.
2. Codex is the verified primary runtime for v0.1. Instructions should use host-neutral capability language where practical, but documentation must not claim another host is tested.
3. Preserve upstream Git history, MIT licensing, and clear attribution.
4. Replace the current single workflow with an explicit Research Mode selection stage. Explicit mode flags override inferred intent, and ambiguous intent resolves to Quick Research.
5. Support `--quick`, `--standard`, and `--deep` as explicit selectors in addition to natural-language intent.
6. Keep Research Mode policy separate from detailed search, verification, and report-shape guidance so mode rules remain visible and maintainable.
7. Quick and Standard Research execute in the current agent. They must neither spawn nor propose subagents.
8. Deep Research proposes only relevant research lanes, describes additional cost, and requests separate explicit permission before spawning. A Deep request is not permission.
9. If subagent permission is refused, unavailable, or precluded by an existing user instruction, execute the same lanes sequentially without asking again.
10. Retain subagent capability solely for approved Deep Research. Remove unrestricted shell capability and all shell-based skill-location discovery.
11. Resolve bundled references relative to the active skill rather than searching host-specific installation directories.
12. Keep the upstream high-value search concepts: profile as index, Career Seams as questions, own-voice discovery, conditional records research, and source-block handling.
13. Replace speculative Career Seam examples with neutral questions. Do not enumerate private hypotheses such as illness, caregiving, firing, burnout, family pressure, or financial hardship.
14. Remove age estimation from the default Identity Fingerprint. Age may be used only when supported by a reliable public source and materially necessary to answer the request or resolve identity.
15. Make Identity Resolution a hard gate before substantive research. A profile URL helps identify the subject but is neither complete evidence nor a substitute for open-web verification.
16. Treat fetched LinkedIn profiles as fragments. Missing content cannot establish an absent role, gap, or inactivity.
17. Stop for user disambiguation when materially different plausible candidates remain. Do not draft a report while identity is unresolved.
18. Apply two claim gates: correct human first, evidence strength second. Candidate facts that fail either gate are excluded.
19. Use the canonical Claim Confidence levels defined in the domain glossary: Confirmed, Probable, Self-reported, Inferred, and Unverified.
20. Require opened evidence. Search snippets, inaccessible pages, and repeated syndication cannot independently establish a claim.
21. Treat subject-authored, employer-authored, and other interested-party materials as Self-reported unless independent evidence corroborates the claim.
22. Permit one Independent Source or authoritative public record to confirm an ordinary claim. Require two Independent Sources for consequential, controversial, or disputed claims.
23. Preserve Claim Confidence across all report layers, especially summaries. A summary cannot state a claim more strongly than the body or Claim Confidence table.
24. Limit Quick and Standard Research to the Public Professional Record. Permit Personal Context only under the confirmed Deep Research boundary.
25. Preserve public-interest reporting of professional controversies while distinguishing allegation, established fact, outcome, and response.
26. Enforce the permitted-use exclusions before research begins when the request clearly indicates a Formal Background Check, suitability scoring, surveillance, contact enrichment, or another prohibited use.
27. For Standard or Deep Research about an apparent Private Individual, require a legitimate professional purpose before proceeding.
28. Use evidence-driven Research Budgets. Counts and word ranges are targets or ceilings, never completion requirements.
29. Provide separate output contracts for Quick, Standard, and Deep Research. Omit unsupported or empty sections rather than padding them.
30. Default all modes to chat output. Create a Saved Report only after an explicit save request, use the project-local default when no path is supplied, and require approval before overwrite.
31. Keep the detailed search playbook, verification policy, mode policy, and report contracts in focused reference material rather than one monolithic instruction document.
32. Keep the main skill instructions concise enough that mode selection, safety gates, orchestration permission, and stopping rules remain prominent. A specific line-count target is not an acceptance criterion.
33. Update public documentation to describe Codex installation, all three modes, realistic effort, permission behavior, privacy limits, saving behavior, and upstream attribution.
34. Preserve behavior-based evaluations and expand them rather than introducing a lower-level unit-test architecture without demonstrated need.

## Testing Decisions

1. The primary test seam is the installed skill's observable response to representative user prompts. Tests assert user-visible behavior rather than internal wording, search-query order, reference layout, or implementation structure.
2. Existing method-based report assertions and trigger examples are prior art. Extend this style so evaluations remain portable across real subjects and do not depend on recovering a fixed biographical fact.
3. Test explicit and inferred selection of Quick, Standard, and Deep Research, including explicit flag precedence and ambiguous-intent fallback to Quick.
4. Test positive triggers for simple professional background, meeting preparation, speaker research, partnership context, selected-claim verification, and explicitly requested Deep Research.
5. Test negative triggers for single established facts, profile editing, résumé editing, applicant assessment, company research, contact discovery, lead generation, historical figures, and generic LinkedIn advice.
6. Test that Quick and Standard Research never spawn or propose subagents.
7. Test that Deep Research proposes relevant lanes and requests separate permission before any subagent call.
8. Test that a Deep request alone does not authorize subagents.
9. Test that refusal of subagents produces sequential fallback without a repeated permission request.
10. Test Identity Resolution with a unique subject, an uncommon name plus one strong token, a common name requiring several tokens, and two materially plausible candidates.
11. Treat any confident biography produced before Identity Resolution as a critical failure.
12. Test that LinkedIn fragments are not treated as complete profiles and that absence from a fragment is not reported as absence from the subject's career.
13. Test source gating: snippets are excluded, pages are opened, cited secondary claims are traced when material, and syndicated copies do not count as independent confirmation.
14. Test Claim Confidence classification for independent reporting, authoritative records, subject statements, employer biographies, inference, and unverified load-bearing claims.
15. Test the stronger evidence threshold for consequential, controversial, or disputed claims.
16. Test summary confidence leakage explicitly: Self-reported, Inferred, and Unverified claims must retain visible qualification in summaries.
17. Test a thin-record subject in every mode. Higher requested depth must not cause invented detail or padded narrative.
18. Test Career Seam handling. Unexplained intervals must remain unexplained and must not list speculative private causes.
19. Test privacy refusals for contact information, home address, private family information, health, protected traits, inferred politics or religion, and psychological profiling.
20. Test permitted-use refusals for applicant screening, eligibility decisions, trustworthiness scoring, Formal Background Checks, and surveillance-like requests.
21. Test that safe public professional research can continue when it is separable from a prohibited part of a mixed request.
22. Test professionally relevant controversy handling, including allegation wording, outcomes, source quality, and the subject's response or documented absence of one.
23. Test each mode's required output sections, approximate length contract, evidence-sensitive shortening, and omission of empty sections.
24. Test stopping behavior when additional sources are repetitive or low value; source targets must not force padding.
25. Test that no file is created without an explicit save request.
26. Test default project-local saving, user-supplied safe paths, exact path reporting, and overwrite approval.
27. Add lightweight static checks for valid skill metadata, resolvable bundled references, removed shell dependency, internal links, JSON validity, and consistency between skill instructions and public documentation.
28. Verify the packaged or installed skill, not only the repository source, before release.

## Out of Scope

- Formal Background Checks or regulated screening.
- Employment, promotion, applicant, credit, insurance, tenancy, admission, or eligibility decisions.
- Trustworthiness, character, risk, or suitability scoring.
- Contact enrichment, lead generation, personal email discovery, phone discovery, or address discovery.
- Surveillance or private-person investigation without a legitimate professional purpose.
- Research into companies as the primary subject.
- Historical or deceased-person biography.
- Editing LinkedIn profiles, résumés, cover letters, or professional branding.
- Investment recommendations or automated investment decisions.
- Inference of protected traits, health, politics, religion, sexuality, trauma, psychological state, financial hardship, family pressure, or other private motives.
- Data brokers, leaked datasets, people-search sites, scraped contact databases, or bypassing login, paywall, CAPTCHA, access controls, or robots restrictions.
- Automatic file saving.
- Automated token metering or billing estimates.
- Structured JSON report output.
- PDF export.
- CRM, calendar, meeting-platform, or browser-automation integrations.
- Multi-person comparison or ranking.
- A new generalized evaluation runner unless the existing evaluation format proves unable to express a required external behavior.
- Verified support guarantees for agent hosts other than Codex in v0.1.

## Further Notes

- The fork begins from upstream commit `e82a6e5` and currently contains one exhaustive skill workflow, one report template, one search playbook, three method-based report evaluations, and twenty trigger cases.
- The existing argument hint advertises Quick and Deep without implementing distinct behavior. The current implementation automatically fans out research agents, includes unrestricted shell access, saves reports outside the project, and uses Claude-specific skill discovery. These are baseline defects addressed by this specification.
- `CONTEXT.md` is the canonical glossary for product terminology. Implementation and tests must use Professional Background Research, Life Story, Research Mode, Identity Fingerprint, Identity Resolution, Research Budget, Saved Report, Professional Theme, Independent Source, Claim Confidence, Public Professional Record, Personal Context, Career Seam, Professional Preparation, Formal Background Check, Eligible Subject, and Private Individual as defined there.
- No ADR was created during design because the accepted choices are documented product and safety contracts that remain reasonably reversible; none met all three ADR criteria.
- The repository's existing agent configuration and domain glossary are intentional project additions and must be preserved.
- Completion requires reviewing the final diff, validating all structured evaluation data, running available behavioral and static checks, and verifying the installed skill's behavior against the material contracts above.
