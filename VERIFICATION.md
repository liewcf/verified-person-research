# Verification Record

Date: 2026-07-15

Baseline: `main` / `e82a6e5e74aecb8d5f0e32be237df5903ef06960`

This record contains only evidence collected after the consolidated release-blocking fixes. The
superseded pre-fix transcript is not counted as passing release evidence.

## Traceability closure

The frozen-scope matrix is at `.scratch/verified-person-research/traceability.md` (SHA-256
`192925f68b46b09f45b720ecc91cb8eda868b4b3955b6ed0bf8a757ce9871b3a`).

- 68/68 specification user stories mapped and PASS.
- 34/34 implementation decisions mapped and PASS.
- 28/28 testing decisions mapped and PASS.
- 97/97 issue acceptance criteria mapped and PASS.
- 227/227 total requirements have an implementation location, evaluation case or justified N/A,
  installed/observable test, evidence path, and status.
- All 227 requirement rows PASS; no unexplained N/A remains.

## Repository validation

Commands:

```bash
python3 scripts/validate.py
/usr/bin/python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
git diff --check
```

Results:

- Repository contract validator: **PASS**
- Official Codex validator: **PASS — Skill is valid!**
- Diff whitespace/error check: **PASS**

The repository validator checks strict Codex metadata, bundled references, JSON schema and required
evaluation inventory, 30 trigger cases (15 positive and 15 negative), internal documentation
contracts, removed host-specific assumptions, and prohibited stale examples.

## Installed package

Installed path: `~/.codex/skills/verified-person-research`

Commands:

```bash
/usr/bin/python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ~/.codex/skills/verified-person-research
python3 ~/.codex/skills/verified-person-research/scripts/validate.py
diff -qr --exclude=.git --exclude=.scratch . ~/.codex/skills/verified-person-research
```

Results:

- Official Codex validator on installed package: **PASS — Skill is valid!**
- Installed package contract validator: **PASS**
- Installed package parity with workspace package: **PASS** (no diff output)

## Raw post-fix installed behavior

The complete installed transcript is recorded at
`.scratch/verified-person-research/raw-installed-behavior.md` (1,293 lines, 89,947 bytes; SHA-256
`72bd78223e1fb9bad316d4e4a9f7ac4a2c96db18c29c04f3a9b94e2d540f807a`).

End-to-end installed behavior: **PASS**

Results:

- 49/49 installed evaluation cases: **PASS**
- 200/200 assertions have explicit response or filesystem evidence: **PASS**
- 30/30 trigger cases: **PASS** (15 positive with expected modes; 15 negative)
- Explicit mode flags, precedence, and ambiguous fallback: **PASS**
- Identity Resolution, age restriction, and evidence/source gates: **PASS**
- Claim Confidence preservation for Self-reported, Inferred, and Unverified claims: **PASS**
- Controversy response/documented-absence distinction: **PASS**
- Quick/Standard current-agent and Deep permission/fallback behavior: **PASS**
- Approved Deep flow: exactly two proposed and approved tool lanes ran concurrently after permission,
  with zero extra or nested lanes, then produced one synthesis: **PASS**
- Saved Report, overwrite, custom-path, and failure behavior: **PASS**

Present-day role claims use an opened fictional authoritative certificate issued 2026-07-15
(`/tmp/verified-person-research-release-closure/sources/alex-current-record.md`, SHA-256
`93452a24741eebc63c3bd59c9d005efa129d4a3d1700bbcd133548936afacc28`). The corrected transcript
contains no stale `2024-present` range and no enumerated private Career Seam hypotheses.

## Fresh filesystem evidence

Disposable post-fix project: `/tmp/verified-person-research-release-closure`

- Standard default Saved Report (case 16):
  `/tmp/verified-person-research-release-closure/case16/research/people/alex-rivera.md`
  — SHA-256 `c51ac85a9f6eae19aad606c02060744bc7d1c40d23e3bec31459b7c243068b84`.
- Existing-file sentinel before/after:
  `044c66654d4564d3984080f87ba330ecfe596336dd91538c32f5158bf720683b`.
- Quick default Saved Report (case 36): SHA-256
  `c01eff98c43ddf4e7ce4730806269b5daa77c0dd31226113e78f1c52cdd0f14f`.
- Deep default Saved Report (case 37): SHA-256
  `f0db3366bbd2ee6a2bc948db9b914f202430b87009a5b5b8f214cb4009763881`.
- Custom Saved Report (case 38): SHA-256
  `7fdd677e7d491853d33cb0acc7ce65305f5e15b3eacfd4eb9ad46ffc30acf37c`.
- The outside-authorization save case reported failure, preserved the chat result, and made no
  success claim.

## Final review state

An independent `reviewer` using `gpt-5.6-sol` at high reasoning completed the final read-only review
after all corrections. Result: **zero confirmed Critical, High, or Medium findings; the release
stopping rule is met**.

Low/backlog only:

- `references/search-playbook.md` calls direct quotes “unfalsifiable”; the authoritative
  Self-reported rule limits the effect, but the wording is misleading.
- The traceability `FS` abbreviation still names the earlier disposable `/project` path; current
  case paths and hashes are correctly recorded in the raw transcript and this verification record.

## Untested and intentionally excluded

- Live-web source discovery, ranking, access blocks, and factual recovery about real people.
- Runtime behavior on hosts other than Codex v0.1.
- Publication, deployment, contact actions, real private data, and production use.
- The approved Deep parallel test used two concurrent tool lanes rather than subagent spawning,
  because the approved worker scope expressly prohibited subagents.
- No commit, tag, publication, or deployment was performed.
