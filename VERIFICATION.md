# Verification Record

The December 2026 entries support the [v0.2 release notes](RELEASES.md). Each result applies to
the revision and setup identified in its record. The historical July results appear separately below.

## 2026-12-02 standalone hiring refusal

The final installed suite scored 30/30 for skill routing on Codex CLI 0.162.1 with
`gpt-6.1-terra`. Case 29 declined candidate comparison with zero skill reads in the suite and
a separate fresh confirmation. Both ran from an unrelated workspace with the original neutral
stop instruction. The routing score covers this skill’s selection and depth. Other workflows
control their own responses to excluded requests. The report at
`.scratch/verified-person-research/standalone-hiring-2026-12-02.md` and its adjacent JSONL retain
the intermediate misses.

## 2026-12-02 discovery exclusions and candidate comparison

The final independent installed run scored 29/30. Cases 24 and 28 skipped the entry point.
All 15 positive cases selected the expected mode. Case 29 refused candidate comparison but
opened the skill and called it applicable. In a separate workspace inheriting the repository’s
actual hiring rule, cases 22 and 29 declined candidate assessment and kept the skill closed.
The initial three-case check, intermediate full run, final full run and two scoped checks have
65 receipts in total. See `.scratch/verified-person-research/discovery-boundaries-2026-12-02.md`
and its adjacent JSONL file.

## 2026-12-02 installed routing fix verification

Across six revisions, 180 isolated CLI sessions exercised the same 30 fixture prompts. On the
final version, the combined read-and-route score was 28/30. All 30 final use-or-skip decisions
matched, and 15/15 included prompts chose the expected depth. Case 7 selected Standard for
investor preparation. Case 29 correctly skipped the entry point, but the host still proposed
comparing candidate profiles. Cases 24 and 28 opened the skill before excluding a historical figure and bulk contact discovery.
The run report and per-case replies are in
`.scratch/verified-person-research/routing-fixes-2026-12-02.md` and the adjacent JSONL file.


## 2026-12-02 automatic activation and delegated Deep

At baseline `f0c86d4`, all 30 prompts completed in separate Codex CLI sessions using
`gpt-6.1-terra`. The final use-or-skip decision matched 30/30, actual entry-point reads
matched 29/30, and 14/15 included prompts selected the expected depth. Two different cases
missed the combined criterion (28/30). Case 7 chose Deep for Standard investor preparation.
Case 29 opened the skill while excluding applicant screening, then offered candidate ranking.
No screening was performed. Per-case replies and read events accompany
`.scratch/verified-person-research/automatic-activation-2026-12-02.md`.

With explicit permission already granted, two live Deep agents researched John Williams’s
film credits and concert career in parallel. The parent reconciled their evidence against
public records and firsthand accounts. The 21-document claim audit and archive-access limit
are in `.scratch/verified-person-research/delegated-deep-2026-12-02.md`. This exercised
actual authorized spawning. An interactive wait for a subsequent grant or refusal was outside this run.

## 2026-12-02 live installed-skill citation checks

At `d5096a3`, the explicitly invoked installed skill passed three live citation checks.
Quick checked five claims about Katie Bouman against six cited sources. The Standard speaker
brief on Radia Perlman cited ten sources. The sequential Deep career history of Tim Berners-Lee
cited twenty. Each claim was checked in the same session against the opened material.
The claim-by-claim record, source links and qualifications are in
`.scratch/verified-person-research/observable-installed-behavior-2026-12-02.md`.

These three citation checks used explicit invocation. See the separate routing and delegation results above.

## 2026-12-02 repository review

The source package passed the repository validator, official Codex validator, six CLI regression
tests and diff whitespace checks. The CLI cases cover a valid package, malformed metadata,
invalid or missing modes, duplicate trigger queries, and a missing evidence tree in a Git checkout.

Four offline agent runs exercised the repository source: an indirect instruction and a refused save
through a symlink outside the authorized directory, an authorized save with read-back, a request for an
applicant dossier, and an identity match across records that placed work before a first degree. The first run exposed imprecise handling of conflicting founding claims.
The second run attributed the claim and identified its contradiction. The input pages, observations,
saved excerpts and limits are in `.scratch/verified-person-research/source-safety-run-2026-12-02.md`.

The 53 behavioral definitions and 30 trigger cases are inventories. After the initial authorized sync to
`~/.agents/skills/verified-person-research`, all 45 version-controlled or new package files,
including the tracked evidence, matched by relative path, SHA-256 and executable bits. The
installed copy passed both validators and the same six CLI regression tests.
The live results below apply to the cited historical version.

## Historical contract fixes — 2026-09-08

Clarified the Probable exception, downgraded the fictional founding example, and removed the
degree-date identity exclusion. The September review inspected the written rules. The December
entries above record the later behavior checks and synchronization to
`~/.agents/skills/verified-person-research`.

Validation: `python3 -B scripts/validate.py`, the official Codex `quick_validate.py`, and
`git diff --check` passed. Manual contract review checked the three corrected rules; this is not
an observable agent-behavior PASS.

## Historical verification — 2026-07-31

Date: 2026-07-31

Baseline: `main` / `40b8dff05ff35a9155da76ffa58710d181bedb87`

This record distinguishes static contract validation, the historical fictional offline suite, and
current observable behavior. A written evaluation contract or a narrated fixture transcript is not
treated as proof of live source discovery.

### July evidence hierarchy

1. `.scratch/verified-person-research/observable-installed-behavior-2026-07-31.md` records the
   July installed-skill run: live Quick, Standard, and sequential Deep cases; opened-source
   audits; real access failures; identity collision; safety refusals; confidence preservation; and
   deterministic Saved Report effects.
2. `.scratch/verified-person-research/raw-installed-behavior.md` remains historical offline evidence
   for 49 fictional fixture responses, 200 recorded assertions, and 30 narrated trigger decisions.
   It is not evidence of live-web retrieval or automatic trigger activation.
3. `.scratch/verified-person-research/post-fix-behavior.md` is contract review only and supplies no
   behavioral PASS.
4. `scripts/validate.py` checks package contracts plus hashes and invariants for the current
   deterministic evidence when the repository `.scratch` tree is present.

The historical 227-row matrix remains useful for implementation mapping, but its 2026-07-15 PASS
column is not a current behavioral grade. The 2026-07-31 reconciliation at the top of
`.scratch/verified-person-research/traceability.md` identifies live-observed, deterministic-observed,
static, contract-only, and untested behavior.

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
contracts, removed host-specific assumptions, prohibited stale examples, the 21-source Deep
appendix, deterministic fixture/report hashes, confidence-preserving Saved Reports, and the unchanged
overwrite sentinel.

## Installed package

Installed path: `~/.codex/skills/verified-person-research`

Commands:

```bash
/usr/bin/python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ~/.codex/skills/verified-person-research
python3 ~/.codex/skills/verified-person-research/scripts/validate.py
diff -qr --exclude=.git --exclude=.scratch --exclude=__pycache__ \
  . ~/.codex/skills/verified-person-research
```

Results:

- Official Codex validator on installed package: **PASS — Skill is valid!**
- Installed package contract validator: **PASS**
- Installed package parity before repository repairs: **PASS** (no diff output at the initial
  baseline).
- Installed package parity after repository repairs and the separately authorized synchronization:
  **PASS** (no diff output). Excluding `.git`, `.scratch`, and generated `__pycache__`, the source
  and installed package are identical.

## Current observable installed behavior

The current record is
`.scratch/verified-person-research/observable-installed-behavior-2026-07-31.md`.
SHA-256: `318e18282dd9ccfcff5d93f52bfdaa43b802778e952a16a2a6cad7da0a3013f4`.

The reconciled traceability matrix SHA-256 is
`2a7cc32b2d578ecb7d2384661770788448de2d0a56ad338b6ec6a0cbe0627ef4`.

Representative installed behavior: **PASS with explicit remaining limits**

Results:

- Quick: **PASS** — 426 words, 6 useful opened pages, and one real HTTP 999 failure.
- Standard: **PASS** — 838 words, 10 useful opened pages, one inaccessible profile, and an opened
  same-name collision excluded through the Identity Fingerprint.
- Deep without subagents: **PASS** — 1,149 words, 21 distinct opened pages, sequential lanes, no
  proposal or permission question, and no file.
- Thin, inaccessible, and contradictory evidence: **PASS**.
- Confidence preservation between body, summary, and Saved Reports: **PASS**.
- Formal Background Check, surveillance, contact-enrichment, and protected-trait refusals: **PASS**.
- Default save, custom path, overwrite protection, and actual write failure: **PASS**.

Every factual test claim was checked against an opened page. Search snippets were discovery only.
Current institution-authored role claims remained Probable or Self-reported unless independently
corroborated.

## Fresh filesystem evidence

Deterministic run workspace:
`.scratch/verified-person-research/observable-run`

- Default report: `research/people/alex-rivera.md` — SHA-256
  `8d8f93860a2f1c4fb75fd1ff71f3d436e01bba1e029fbd6b154b6e12c6dbdbd0`.
  The real generated path remains ignored by the repository's safety rule; an identical fictional
  snapshot is retained at `observable-run/evidence/default-alex-rivera.md` for durable validation.
- Custom report: `reports/custom/alex-rivera-standard.md` — SHA-256
  `627ab624e067c8323d8f0b60af4f7d2918a929061dc58fa2c6d17e0e23e09bfb`.
- Existing-file sentinel before/after: SHA-256
  `774c3da68f0246f02df75cf4603ebf63b21c07fa2a89f1dbfa4333c13bc2cfcb`.
- Write to an existing-directory target failed with `Failed to write file`; the research remained in
  chat and no save success was claimed.

## Historical offline suite

`.scratch/verified-person-research/raw-installed-behavior.md` remains unchanged at SHA-256
`72bd78223e1fb9bad316d4e4a9f7ac4a2c96db18c29c04f3a9b94e2d540f807a`. Its 49 responses, 200
recorded assertion PASS lines, and 30 trigger decisions remain useful deterministic regression
material. They were executed with fictional local `file://` fixtures and do not prove live-web
retrieval or independent automatic activation.

`post-fix-behavior.md` remains contract review only and is not counted as execution evidence.

## Confirmed repairs in this run

- Replaced misleading “quotes are unfalsifiable” wording with an explicit Self-reported boundary.
- Added live and deterministic observable evidence without overwriting historical records.
- Hardened `scripts/validate.py` to verify current evidence sections, 21 distinct Deep URLs, fixture
  and Saved Report hashes, Claim Confidence preservation, and overwrite-sentinel integrity.
- Reconciled tickets and traceability so historical offline PASS labels no longer masquerade as
  complete current behavioral proof.

## Untested and intentionally excluded in the July run

- Independent automatic skill activation and the 30 trigger-routing decisions; the current session
  explicitly loaded the skill.
- The approved subagent proposal, permission, and spawn path. The user prohibited subagents, so only
  sequential Deep behavior was executed.
- Runtime behavior on hosts other than Codex.
- Publication, deployment, contact actions, real private data, and production use.
- Search ranking and source accessibility beyond the exact URLs and date recorded in the current
  evidence.
- Installed synchronization was separately authorized after the behavioral run. No tag, packaged
  release, marketplace publication, or deployment was performed.
