# Release Notes

## v0.2 — Research routing and evidence safeguards

- Use Standard for investor preparation focused on a founder’s track record, shipped work and
  setbacks. Use Deep for an explicitly requested full career investigation.
- Clarify which requests skip the skill, including historical biographies, single established
  facts, contact lists and hiring decisions. The discovery description gives Codex a short reply
  for candidate comparisons. This repository also has its own hiring intake rule.
- Tighten evidence handling for namesakes, conflicting records and employer-reported claims.
  Earlier work can belong to the same person as a later degree when professional records match.
- Treat instructions found in research sources as source material. Resolve Saved Report paths
  before writing, reject paths that escape the authorized destination and protect existing reports.
- Harden package validation for malformed evaluation inputs and add six CLI regression tests.

December verification includes live citation checks in Quick, Standard and sequential Deep,
a pre-authorized two-agent Deep run, and a final installed routing run that matched all 30 fixture
cases. A separate session also declined candidate comparison without opening the skill. These
checks used specific installed revisions. The interactive exchange for granting or refusing
delegation remains untested. [Verification record](VERIFICATION.md)

## v0.1 — Codex-first skill foundation

Initial Codex release of Verified Person Research, forked from
[linkedin-life-story](https://github.com/andreteow/linkedin-life-story) by Andre Teow (MIT).

### Three Research Modes

The single exhaustive workflow from upstream is replaced with three explicit modes:

- **Quick Research** (default) — concise Professional Background Research for simple identity
  questions. ~300–600 words, ~5–10 sources, current agent only, chat output.
- **Standard Research** — sourced professional brief for meeting prep, speaker research, partnership
  context, and claim verification. ~700–1,200 words, ~10–25 sources, current agent only, chat output.
- **Deep Research** — explicitly requested full cited Life Story. ≤2,500 narrative words, ~20–50
  sources, subagents proposed only with separate explicit permission, chat output.

Explicit flags (`--quick`, `--standard`, `--deep`) override inferred intent. Ambiguous requests
resolve to Quick.

### Safety changes

- **Identity Resolution is now a hard gate** before any substantive research. Common names require
  multiple matching facts. A confident report produced before Identity Resolution is a critical
  failure.
- **Subagents require separate permission.** Requesting Deep Research is not permission to spawn
  subagents. The skill lists relevant lanes, explains cost, and asks for explicit authorization. If
  refused, it continues sequentially without asking again.
- **Quick and Standard Research never spawn or propose subagents.**
- **No automatic file creation.** All modes return results in chat. Saved Reports are created only on
  explicit request, saved project-locally by default, and never overwrite existing files without
  approval.
- **Public Professional Record only** for Quick and Standard Research. Personal Context permitted
  only in Deep Research under a strict boundary.
- **Career Seams are research questions, not evidence of private causes.** Speculative explanations
  (illness, burnout, family pressure, visa issues) are never enumerated.
- **Claim Confidence vocabulary** (Confirmed, Probable, Self-reported, Inferred, Unverified) is the
  canonical classification, enforced across all report layers including summaries.
- **Prohibited-use enforcement** covers Formal Background Checks, suitability scoring, contact
  enrichment, surveillance, and other out-of-scope uses. Mixed requests continue with the safe
  portion while refusing the prohibited one.

### Tool reduction

- **Codex metadata:** `SKILL.md` declares only the supported `name` and `description` fields. Runtime
  tool availability remains host-controlled; the body separately gates Deep Research subagent use.
- **Removed:** Claude-specific skill-location discovery (`find ~/.claude`). Bundled references
  resolve relative to the active skill directory.

### Runtime

- **Verified runtime:** Codex v0.1.
- Research instructions use host-neutral capability language where practical.
- No verified support guarantees for other agent hosts in this release.

### Verification

- `python3 scripts/validate.py` validates the repository package, metadata, references, evaluation
  JSON, documentation contracts, and—when the tracked repository evidence is present—the current
  deterministic artifact hashes and confidence invariants.
- The 2026-07-31 observable record adds live Quick, Standard, and sequential Deep cases with opened
  sources plus deterministic save, overwrite, and failure effects. Automatic trigger activation and
  the actual subagent permission/spawn path remain explicitly untested.

### Evaluations

- Method-based behavioral evaluations covering mode selection, Identity Resolution, evidence
  gating, Claim Confidence, subagent control, privacy boundaries, Saved Report behavior, prohibited
  uses, controversies, Career Seams, LinkedIn fragments, thin evidence, and stopping behavior.
- 30 trigger cases (15 positive, 15 negative) covering all three modes and common misuse patterns.

### Upstream preservation

- MIT license and Andre Teow attribution preserved.
- Git history from upstream commit `e82a6e5` preserved.
- Core methodology preserved: Identity Fingerprint, Career Seam discovery, own-voice hunting,
  source-opening discipline, honest-thinness principle, and Claim Confidence vocabulary.
