# 01 — Create the Codex-first skill foundation

**What to build:** Establish an installable Verified Person Research foundation for Codex while preserving the upstream verification methodology, attribution, licence, and history. Remove host-specific discovery and unnecessary shell authority, and organize the policy references so later Research Mode slices can be added without duplicating rules.

**Blocked by:** None — can start immediately.

Status: needs-triage

Verification: PARTIAL on 2026-07-31; foundation passes, per-ticket diff isolation unprovable.

- [x] The skill is consistently named Verified Person Research and describes Professional Background Research as its primary purpose.
- [x] Codex is identified as the verified v0.1 runtime, while the research instructions use host-neutral capability language where practical.
- [x] Explicit mode selectors advertise Quick, Standard, and Deep Research without claiming that the later mode tickets are already complete.
- [x] Claude-specific skill-location discovery and installation assumptions are removed from executable instructions.
- [x] Unrestricted shell capability is removed from both metadata and workflow instructions.
- [x] Subagent capability remains available only as a future explicitly authorized Deep Research capability; the foundation does not authorize automatic spawning.
- [x] Shared mode, verification, search, and output guidance is separated into focused reference material with resolvable internal links.
- [x] The upstream Identity Fingerprint, own-voice, Career Seam, source-opening, and honest-thinness principles remain intact.
- [x] Upstream MIT licensing, attribution, and Git history are preserved.
- [x] Skill metadata, bundled references, structured evaluation data, and internal links pass available static validation.
- [ ] The final diff is limited to foundation and prefactoring work required by this ticket.

## Verification

Package structure, metadata, host-neutral references, source-opening guidance, licence/history,
official validation, and source-versus-installed parity pass. The implementation arrived as one
consolidated commit, so the foundation ticket's historical per-ticket diff cannot be isolated and
is not marked proven.
