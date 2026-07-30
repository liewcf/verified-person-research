# 05 — Add explicit Saved Report behavior

**What to build:** Allow users to request a durable report from any Research Mode without making file creation the default. Saving must be project-local unless the user supplies another safe authorized path, must never overwrite existing work silently, and must return the exact artifact location.

**Blocked by:** 03 — Deliver Standard Research briefs; 04 — Deliver controlled Deep Research.

Status: needs-triage

Verification: PASS on 2026-07-31; implementation complete, maintainer closure pending.

- [x] Quick, Standard, and Deep Research continue to create no file when saving is not explicitly requested.
- [x] An explicit save request creates a Saved Report containing the same evidence and Claim Confidence contract as the chat result.
- [x] A save request without a path uses the agreed project-local people-research location and a stable subject-based filename.
- [x] A user-supplied safe path is honored when it is within the available authorization boundary.
- [x] The skill asks for explicit approval before overwriting an existing Saved Report.
- [x] Refusing overwrite preserves the existing file unchanged and returns a clear status.
- [x] A successful save returns the exact resulting path.
- [x] Saving failures do not cause the research result to be lost or misreported as saved.
- [x] Behavioral evaluations cover no-write defaults, all three modes, default location, custom location, overwrite approval, overwrite refusal, exact path reporting, and write failure handling.

## Verification

Default and custom reports were created at exact authorized paths and read back with confidence
intact. The existing sentinel remained byte-identical without approval. An existing-directory
target produced an actual write failure and no false save claim.
