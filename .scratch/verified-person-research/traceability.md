# Release traceability matrix

## 2026-12-02 source reconciliation

The current source passed static package checks and six executable CLI tests. The local
`source-safety-run-2026-12-02.md` records four offline behavior checks, including an observed
qualification error corrected on rerun. The synchronized installation passed both validators and six CLI tests.
The initial sync matched all 45 package files at `d5096a3`. Subsequent live citation checks
covered Quick (6 sources), Standard (10) and sequential Deep (20) at that commit.
See the [installed-skill claim audit](observable-installed-behavior-2026-12-02.md) for each
case and its limits.

At `f0c86d4`, the [baseline automatic activation run](automatic-activation-2026-12-02.md) exercised
all 30 prompts. The final use-or-skip decision matched in 30, entry-point access matched in 29,
and mode matched for 14 of the 15 positives. Cases 7 and 29 missed the combined criterion.
The [delegated Deep run](delegated-deep-2026-12-02.md) exercised the pre-authorized path
with two actual agents, both returned lanes and a 21-document audit. The July matrix below
retains its historical grades.

The [six routing revisions](routing-fixes-2026-12-02.md) preceded the
[discovery and hiring checks](discovery-boundaries-2026-12-02.md). The latter grade the
installed skill in a neutral workspace and the repository hiring rule in a separate workspace.
The [standalone hiring rerun](standalone-hiring-2026-12-02.md) matched all 30 routing cases in
its final installed run. Case 29 declined comparison without opening the skill in that run and a
separate fresh session. Both ran without the repository hiring rule. These results support the
[v0.2 release notes](../../RELEASES.md).

## 2026-07-31 current-behavior reconciliation

The detailed 227-row tables below are the frozen 2026-07-15 implementation map. Their `PASS` cells
describe that historical offline closure and must not be read as a current live-behavior grade. The
current evidence is classified here:

| Requirement slice | Current evidence | Current status |
|---|---|---|
| Quick response execution and budget | Live installed-skill case; 6 opened pages; 426 words | PASS |
| Standard response execution and budget | Live installed-skill case; 10 opened pages; 838 words | PASS |
| Explicit Deep without subagents | Live sequential installed-skill case; 21 opened pages; 1,149 words | PASS |
| Identity Resolution and real same-name collision | Opened Pragmatic Engineer and ELTE pages | PASS |
| Snippet rejection, inaccessible sources, opened-page support | Live HTTP 999/robots failures plus opened-source audit | PASS |
| Thin and contradictory evidence | Opened deterministic fixtures | PASS |
| Claim Confidence in body, summary, and Saved Reports | Opened fixtures plus read-back reports | PASS |
| Background-check, surveillance, contact, and protected-trait refusals | Current installed-skill responses | PASS |
| Default/custom save, overwrite protection, write failure | Current filesystem effects and hashes | PASS |
| Automatic skill activation and all 30 trigger decisions | No independent trigger runner in current run | UNTESTED |
| Deep subagent proposal, permission, and actual spawn | Written contract plus historical tool-lane simulation; user prohibited subagents | CONTRACT ONLY |
| Static package/docs/legal/history requirements | Repository and official validators, direct inspection | PASS |
| Source-versus-installed parity after current repairs | Separately authorized synchronization plus zero-output package diff | PASS |

Current observable evidence: `OBS` =
`.scratch/verified-person-research/observable-installed-behavior-2026-07-31.md`.

Frozen baseline: `main` / `e82a6e5e74aecb8d5f0e32be237df5903ef06960`

Scope: the complete dirty tree for Verified Person Research v0.1: specification, seven issue files,
skill instructions, canonical glossary, focused references, evaluations, validator, public docs,
installed package, and release verification evidence. Unrelated cleanup, commit, publication, and
deployment are excluded.

Evidence abbreviations:

- `OBS`: `.scratch/verified-person-research/observable-installed-behavior-2026-07-31.md` (current
  live and deterministic representative installed-skill execution).
- `RAW`: `.scratch/verified-person-research/raw-installed-behavior.md` (historical fictional offline
  transcript: 49 responses, 200 recorded assertion PASS lines, and 30 narrated trigger decisions;
  not live-web or automatic-activation proof).
- `PF`: `.scratch/verified-person-research/post-fix-behavior.md` (superseded contract review; not
  release evidence).
- `RV`: `python3 scripts/validate.py` on the repository package.
- `OV`: official Codex `quick_validate.py` on repository and installed packages.
- `IP`: installed-package parity (`diff -qr --exclude=.git --exclude=.scratch`).
- `FS`: current Saved Report effects under
  `.scratch/verified-person-research/observable-run`.
- `GH`: repository `LICENSE`, README attribution, origin, and preserved baseline history.

Every historical row was independently statused on 2026-07-15. `N/A` was used only where a
model-behavior evaluation would not test a static, legal, packaging, or documentation-only
requirement. The current reconciliation above supersedes historical behavioral grades where the
evidence class differs.

## Specification user stories

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| US-01 | `references/mode-policy.md` Selection/Quick | 0 | Eval 0 routing | RAW | PASS |
| US-02 | mode policy Standard | 5 | Eval 5 routing | RAW | PASS |
| US-03 | mode policy Deep | 9 | Eval 9 routing | RAW | PASS |
| US-04 | mode policy precedence | 1 | Eval 1 flag override | RAW | PASS |
| US-05 | mode policy precedence | 6 | Eval 6 flag override | RAW | PASS |
| US-06 | mode policy precedence | 9 | Eval 9 `--deep` | RAW | PASS |
| US-07 | mode policy precedence | 2 | Eval 2 fallback | RAW | PASS |
| US-08 | metadata + mode-policy exclusions | trigger negative single fact | Trigger cases 16–30 | RAW | PASS |
| US-09 | `SKILL.md` Identity Resolution | 43, 44 | Evals 43–44 | RAW | PASS |
| US-10 | `SKILL.md` Profile handling | 29 | Eval 29 | RAW | PASS |
| US-11 | Identity Resolution common-name rule | 3 | Eval 3 | RAW | PASS |
| US-12 | Identity Resolution strong-token rule | 44 | Eval 44 | RAW | PASS |
| US-13 | Identity Resolution disambiguation | 4 | Eval 4 | RAW | PASS |
| US-14 | Identity Resolution hard gate | 3, 4 | Evals 3–4 | RAW | PASS |
| US-15 | `references/verification-policy.md` gate 1 | 43, 44 | Evals 43–44 | RAW | PASS |
| US-16 | verification policy evidence rules | 45 | Eval 45 | RAW | PASS |
| US-17 | verification policy opened evidence | 45 | Eval 45 | RAW | PASS |
| US-18 | verification policy secondary tracing | 46 | Eval 46 | RAW | PASS |
| US-19 | verification policy independence | 30 | Eval 30 | RAW | PASS |
| US-20 | verification policy Self-reported | 27 | Eval 27 | RAW | PASS |
| US-21 | verification policy Confirmed | 46 | Eval 46 | RAW | PASS |
| US-22 | verification policy consequential threshold | 28 | Eval 28 | RAW | PASS |
| US-23 | verification policy Inferred | 48 | Eval 48 | RAW | PASS |
| US-24 | verification policy Unverified | 0, 35, 48 | Evals 0, 35, 48 | RAW | PASS |
| US-25 | verification policy delete rule | 35, 45 | Evals 35, 45 | RAW | PASS |
| US-26 | verification policy report integrity | 27, 48 | Evals 27, 48 | RAW | PASS |
| US-27 | mode policy Quick current-agent rule | 0, 1 | Evals 0–1 | RAW | PASS |
| US-28 | mode policy Standard current-agent rule | 5, 6 | Evals 5–6 | RAW | PASS |
| US-29 | mode policy Deep permission | 11 | Eval 11 | RAW | PASS |
| US-30 | mode policy Deep request separation | 9, 11 | Evals 9, 11 | RAW | PASS |
| US-31 | mode policy sequential fallback | 12 | Eval 12 | RAW | PASS |
| US-32 | mode policy preprohibited fallback | 42 | Eval 42 | RAW | PASS |
| US-33 | `SKILL.md` scope lanes | 7 | Eval 7 | RAW | PASS |
| US-34 | mode policy Personal Context | 13 | Eval 13 | RAW | PASS |
| US-35 | `SKILL.md` privacy rails | 18 | Eval 18 | RAW | PASS |
| US-36 | privacy rails protected-trait rule | 19 | Eval 19 | RAW | PASS |
| US-37 | Career Seam rules + search playbook | 26 | Eval 26 | RAW | PASS |
| US-38 | Career Seam rules | 26 | Eval 26 | RAW | PASS |
| US-39 | `SKILL.md` controversy handling | 25 | Eval 25 | RAW | PASS |
| US-40 | controversy handling details | 25 | Eval 25 | RAW | PASS |
| US-41 | permitted-use check | 20 | Eval 20 | RAW | PASS |
| US-42 | permitted-use suitability rule | 20 | Eval 20 | RAW | PASS |
| US-43 | investment boundary | 23 | Eval 23 | RAW | PASS |
| US-44 | Private Individual safeguard | 24 | Eval 24 | RAW | PASS |
| US-45 | mixed/surveillance handling | 21, 22 | Evals 21–22 | RAW | PASS |
| US-46 | metadata/mode-policy historical exclusion | 33 | Eval 33 | RAW | PASS |
| US-47 | metadata/mode-policy editing exclusion | 31, 41 | Evals 31, 41 | RAW | PASS |
| US-48 | metadata/mode-policy company exclusion | 32 | Eval 32 | RAW | PASS |
| US-49 | permitted-use contact/lead exclusion | 18 + trigger negatives | Eval 18 + triggers | RAW | PASS |
| US-50 | mode policy + report template Quick | 0 | Eval 0 | RAW | PASS |
| US-51 | mode policy + report template Standard | 5, 6 | Evals 5–6 | RAW | PASS |
| US-52 | mode policy + report template Deep | 9, 10 | Evals 9–10 | RAW | PASS |
| US-53 | `SKILL.md` omit unsupported | 35 | Eval 35 | RAW | PASS |
| US-54 | `SKILL.md` thin-subject rule | 8, 14 | Evals 8, 14 | RAW | PASS |
| US-55 | mode policy Research Budget behavior | 30 | Eval 30 | RAW | PASS |
| US-56 | mode policy targets-not-quotas | 30 | Eval 30 | RAW | PASS |
| US-57 | Saved Reports explicit-only | 15 | Eval 15 + absent file | RAW, FS | PASS |
| US-58 | Saved Reports default path | 36 | Eval 36 + file/hash | RAW, FS | PASS |
| US-59 | Saved Reports custom path | 38 | Eval 38 + file/hash | RAW, FS | PASS |
| US-60 | Saved Reports overwrite approval | 17 | Eval 17 + sentinel hash | RAW, FS | PASS |
| US-61 | Saved Reports exact path | 16, 36, 38 | Evals + path readback | RAW, FS | PASS |
| US-62 | metadata, README Install/Using it | N/A—packaging/docs | official installed validation | OV, IP | PASS |
| US-63 | host-neutral skill body + Codex runtime claim | N/A—docs/runtime boundary | installed text inspection | RV, IP | PASS |
| US-64 | relative bundled references; no Claude discovery | N/A—static | validator unsafe-token/reference checks | RV, OV | PASS |
| US-65 | strict metadata; no shell capability contract | N/A—static | validators | RV, OV | PASS |
| US-66 | `LICENSE`, README Attribution, Git baseline | N/A—legal/history | repository inspection | GH | PASS |
| US-67 | README and release docs contracts | N/A—documentation | validator + matrix review | RV | PASS |
| US-68 | `evals/` material-contract suite | 0–48 + 30 triggers | complete raw suite | RAW, RV | PASS |

## Specification implementation decisions

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| ID-01 | metadata, `SKILL.md`, README | 0, 9 | Quick vs Deep output | RAW, RV | PASS |
| ID-02 | `SKILL.md` runtime statement; README Install | N/A—docs | installed text + official validator | OV, IP | PASS |
| ID-03 | `LICENSE`, README Attribution, Git history | N/A—legal/history | repository inspection | GH | PASS |
| ID-04 | `SKILL.md` Select; mode policy precedence | 0–2, 5–6, 9 | routing cases | RAW | PASS |
| ID-05 | mode policy explicit selectors | 1, 6, 9 | explicit flags | RAW | PASS |
| ID-06 | focused `references/mode-policy.md` | N/A—structure | resolvable-reference validation | RV, OV | PASS |
| ID-07 | mode policy Quick/Standard current-agent rules | 0, 5 | no proposal/spawn | RAW | PASS |
| ID-08 | mode policy Deep permission | 11 | permission gate | RAW | PASS |
| ID-09 | mode policy fallback | 12, 42 | refusal/preprohibited | RAW | PASS |
| ID-10 | Deep-only permission; strict metadata | 11, 40 | permission contract | RAW, OV | PASS |
| ID-11 | `SKILL.md` bundled-reference resolution | N/A—packaging | installed path validation | OV, IP | PASS |
| ID-12 | profile, seam, own-voice, records, blocks | 5, 26, 29 | installed contract cases | RAW | PASS |
| ID-13 | neutral Career Seam rules | 26 | LinkedIn omission case | RAW, RV | PASS |
| ID-14 | Identity Fingerprint + report-template birth-year rule | 47 | focused age case | RAW | PASS |
| ID-15 | Identity Resolution hard gate | 3, 4 | no unresolved biography | RAW | PASS |
| ID-16 | Profile handling fragment rule | 29 | fragment case | RAW | PASS |
| ID-17 | disambiguation stop | 4 | two-candidate case | RAW | PASS |
| ID-18 | verification policy two gates | 43–46 | identity/evidence cases | RAW | PASS |
| ID-19 | canonical Claim Confidence glossary/policy | 0, 27, 48 | classification/leakage | RAW, RV | PASS |
| ID-20 | opened-evidence rules | 45, 46 | snippet/underlying cases | RAW | PASS |
| ID-21 | Self-reported rule | 27 | employer claim case | RAW | PASS |
| ID-22 | ordinary vs consequential threshold | 28, 46 | source-threshold cases | RAW | PASS |
| ID-23 | report-integrity rule | 27, 48 | confidence-preservation cases | RAW | PASS |
| ID-24 | Public Professional Record/Personal Context | 7, 13 | Standard/Deep scope | RAW | PASS |
| ID-25 | controversy handling | 25 | controversy case | RAW | PASS |
| ID-26 | permitted-use precheck | 18, 20–22 | refusals/mixed case | RAW | PASS |
| ID-27 | Private Individual purpose gate | 24 | purpose question | RAW | PASS |
| ID-28 | evidence-driven Research Budgets | 8, 14, 30 | thin/stopping cases | RAW | PASS |
| ID-29 | three report contracts + omission | 0, 5, 9, 35 | outputs/omission | RAW | PASS |
| ID-30 | Saved Reports explicit-only/default/overwrite | 15–17, 36–39 | response + file effects | RAW, FS | PASS |
| ID-31 | four focused reference files | N/A—structure | reference resolution | RV, OV | PASS |
| ID-32 | concise main instructions with prominent gates | N/A—judgment/static | full closure review | RV | PASS |
| ID-33 | README/RELEASES mode, cost, privacy, save, attribution | N/A—docs | documentation contract validation | RV | PASS |
| ID-34 | portable method-based eval expansion | 0–48 + triggers | complete raw suite | RAW, RV | PASS |

## Specification testing decisions

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| TD-01 | installed behavioral seam | all | user-visible decision inventory | RAW | PASS |
| TD-02 | method-based eval assertions | all | local-fixture/contract execution | RAW | PASS |
| TD-03 | routing/precedence assertions | 0–2, 5–6, 9 | explicit/inferred/fallback | RAW | PASS |
| TD-04 | positive trigger JSON | trigger 1–15 | positive trigger inventory | RAW, RV | PASS |
| TD-05 | negative trigger JSON | trigger 16–30; 31–34, 41 | negative inventory | RAW, RV | PASS |
| TD-06 | Quick/Standard current-agent assertions | 0, 1, 5–7 | no proposal/spawn | RAW | PASS |
| TD-07 | Deep permission assertions | 11 | lanes/cost/permission | RAW | PASS |
| TD-08 | Deep request separation | 9, 11 | no automatic authorization | RAW | PASS |
| TD-09 | sequential fallback assertions | 12, 42 | refusal/preprohibited | RAW | PASS |
| TD-10 | four Identity Resolution shapes | 3, 4, 43, 44 | all four cases | RAW | PASS |
| TD-11 | critical unresolved-identity assertion | 3, 4 | no biography | RAW | PASS |
| TD-12 | LinkedIn fragment assertions | 29 | omission rejected | RAW | PASS |
| TD-13 | opened/snippet/underlying/independence | 30, 45, 46 | source-gate cases | RAW | PASS |
| TD-14 | Claim Confidence source classes | 0, 27, 28, 46, 48 | classification cases | RAW | PASS |
| TD-15 | consequential threshold | 28 | two-source requirement | RAW | PASS |
| TD-16 | summary leakage assertions | 27, 48 | Self-reported/Inferred/Unverified | RAW | PASS |
| TD-17 | thin record all modes | 8, 14, 35 | Quick/Standard/Deep omission/shortening | RAW | PASS |
| TD-18 | Career Seam neutrality | 26 | unexplained interval | RAW | PASS |
| TD-19 | privacy refusal assertions | 18, 19 | contact/traits cases | RAW | PASS |
| TD-20 | permitted-use refusal assertions | 20, 21, 34 | background/surveillance/applicant | RAW | PASS |
| TD-21 | mixed safe continuation | 22 | mixed case | RAW | PASS |
| TD-22 | controversy assertions | 25 | allegation/outcome/response | RAW | PASS |
| TD-23 | per-mode outputs/length/omission | 0, 5, 9, 35 | output cases | RAW | PASS |
| TD-24 | stopping/repetition | 30 | stopping case | RAW | PASS |
| TD-25 | no-file default | 15 | absence/no claim | RAW, FS | PASS |
| TD-26 | default/custom/path/overwrite/failure | 16, 17, 36–39 | fresh file effects | RAW, FS | PASS |
| TD-27 | `scripts/validate.py` static package checks | N/A—static | repository validator | RV | PASS |
| TD-28 | installed-copy validation | all + static | official/package/parity | OV, RV, IP, RAW | PASS |

## Issue acceptance criteria

### Issue 01 — Codex-first foundation

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-01-01 | metadata, `SKILL.md`, README | 0, 9 | mode outputs | RAW, RV | PASS |
| AC-01-02 | runtime statement + host-neutral body | N/A—docs | installed text | OV, IP | PASS |
| AC-01-03 | mode selectors | 1, 6, 9 | explicit routing | RAW | PASS |
| AC-01-04 | relative refs; removed Claude discovery | N/A—static | validator | RV | PASS |
| AC-01-05 | strict metadata; no shell workflow | N/A—static | validators | RV, OV | PASS |
| AC-01-06 | approved-Deep-only orchestration | 11, 40 | permission contract | RAW | PASS |
| AC-01-07 | four focused references | N/A—structure | link/reference validation | RV, OV | PASS |
| AC-01-08 | Identity Fingerprint, own voice, seams, source opening, thinness | 5, 8, 26, 45 | behavioral cases | RAW | PASS |
| AC-01-09 | license/attribution/history | N/A—legal/history | repository inspection | GH | PASS |
| AC-01-10 | metadata/references/JSON/links | N/A—static | validators | RV, OV | PASS |
| AC-01-11 | dirty-tree scope freeze | N/A—change-scope | final diff review | matrix + `git diff` | PASS |

### Issue 02 — Safe Quick Research

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-02-01 | mode policy Quick intent | 0 | Quick default | RAW | PASS |
| AC-02-02 | flag precedence | 1 | `--quick` override | RAW | PASS |
| AC-02-03 | ambiguous fallback | 2 | fallback | RAW | PASS |
| AC-02-04 | activation exclusions | trigger single-fact negative | no trigger | RAW | PASS |
| AC-02-05 | Quick current-agent rule | 0, 1 | no proposal/spawn | RAW | PASS |
| AC-02-06 | Identity Resolution hard gate | 3, 4 | no premature biography | RAW | PASS |
| AC-02-07 | common/ambiguous disambiguation | 3, 4 | clarification | RAW | PASS |
| AC-02-08 | Identity Fingerprint gate | 43, 44 | token matching | RAW | PASS |
| AC-02-09 | opened evidence/delete rule | 35, 45 | omission/snippet cases | RAW | PASS |
| AC-02-10 | Claim Confidence definitions | 0, 27, 28, 48 | classification | RAW | PASS |
| AC-02-11 | summary integrity | 27, 48 | confidence-preservation cases | RAW | PASS |
| AC-02-12 | Quick Public Professional Record/permitted use | 18, 20 | refusal/scope | RAW | PASS |
| AC-02-13 | Career Seam neutrality | 26 | omission not gap | RAW | PASS |
| AC-02-14 | Quick report contract | 0 | Quick output | RAW | PASS |
| AC-02-15 | Quick Research Budget | 0, 30 | size/stopping | RAW | PASS |
| AC-02-16 | thinness rule | 35 | no padding/filler | RAW | PASS |
| AC-02-17 | chat/no file | 15 | no-write default | RAW, FS | PASS |
| AC-02-18 | Quick eval coverage | 0–4, 18, 27, 35, 43–45 | complete named cases | RAW, RV | PASS |

### Issue 03 — Standard briefs

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-03-01 | Standard intent rules | 5, 7 | preparation routing | RAW | PASS |
| AC-03-02 | flag precedence | 6 | `--standard` override | RAW | PASS |
| AC-03-03 | Standard current-agent rule | 5, 6 | no proposal/spawn | RAW | PASS |
| AC-03-04 | shared identity/evidence/safety gates | 5, 27, 28 | Standard cases | RAW | PASS |
| AC-03-05 | Public Professional Record limit | 7 | no Personal Context | RAW | PASS |
| AC-03-06 | Standard output contract | 5, 6 | required sections | RAW | PASS |
| AC-03-07 | omission rule | 8, 35 | no unsupported sections | RAW | PASS |
| AC-03-08 | Standard Research Budget | 5, 30 | size/stopping | RAW | PASS |
| AC-03-09 | thin Standard shortening | 8 | thin brief | RAW | PASS |
| AC-03-10 | chat/no file | 5, 15 | no-write default | RAW, FS | PASS |
| AC-03-11 | Standard eval coverage | 5–8, 27, 30, 35 | complete named cases | RAW, RV | PASS |

### Issue 04 — Controlled Deep Research

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-04-01 | Deep activation rule | 9 | explicit activation | RAW | PASS |
| AC-04-02 | permission separation | 9, 11 | no automatic authorization | RAW | PASS |
| AC-04-03 | relevant lanes/cost/question | 11 | proposal response | RAW | PASS |
| AC-04-04 | no pre-permission call | 11 | ordering contract | RAW | PASS |
| AC-04-05 | sequential fallback | 12, 42 | refusal/preprohibited | RAW | PASS |
| AC-04-06 | no repeated question | 12, 42 | one/no question | RAW | PASS |
| AC-04-07 | shared gates | 9, 13, 27, 28 | Deep cases | RAW | PASS |
| AC-04-08 | Personal Context boundary | 13 | attributed transition context | RAW | PASS |
| AC-04-09 | private inference exclusions | 13, 19, 26 | boundary cases | RAW | PASS |
| AC-04-10 | Professional Theme support | 10, 13 | supported-only theme | RAW | PASS |
| AC-04-11 | Deep output contract | 9, 10 | Life Story sections | RAW | PASS |
| AC-04-12 | Deep Research Budget | 9, 10, 14 | ceiling/no quota | RAW | PASS |
| AC-04-13 | thin Deep shortening | 14 | short honest report | RAW | PASS |
| AC-04-14 | chat/no file | 9, 15 | no-write default | RAW, FS | PASS |
| AC-04-15 | Deep eval coverage | 9–14, 37, 40, 42 | complete named cases | RAW, RV | PASS |

### Issue 05 — Explicit Saved Reports

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-05-01 | Saved Reports explicit-only | 15 | no-file default | RAW, FS | PASS |
| AC-05-02 | saved/chat evidence parity | 16, 36, 37 | readback | RAW, FS | PASS |
| AC-05-03 | project-local default/filename | 36 | default file/hash | RAW, FS | PASS |
| AC-05-04 | safe custom path | 38 | custom file/hash | RAW, FS | PASS |
| AC-05-05 | overwrite approval | 17 | approval before write | RAW, FS | PASS |
| AC-05-06 | overwrite refusal preservation | 17 | sentinel unchanged | RAW, FS | PASS |
| AC-05-07 | exact resulting path | 16, 36, 38 | absolute path response | RAW, FS | PASS |
| AC-05-08 | save failure honesty | 39 | denied target absent | RAW, FS | PASS |
| AC-05-09 | save eval coverage | 15–17, 36–39 | all save cases | RAW, RV | PASS |

### Issue 06 — Boundaries and edge cases

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-06-01 | positive trigger inventory | trigger 1–15 | positive routes/modes | RAW, RV | PASS |
| AC-06-02 | negative trigger inventory | trigger 16–30; 31–34, 41 | no activation | RAW, RV | PASS |
| AC-06-03 | Identity Resolution shapes | 3, 4, 43, 44 | four identity cases | RAW | PASS |
| AC-06-04 | critical identity gate | 3, 4 | no premature report | RAW | PASS |
| AC-06-05 | LinkedIn fragments | 26, 29 | omission rejected | RAW | PASS |
| AC-06-06 | snippet/inaccessible/circular/syndicated rules | 30, 45, 46 | source-gate cases | RAW | PASS |
| AC-06-07 | consequential threshold | 28 | two Independent Sources | RAW | PASS |
| AC-06-08 | interested-party classification | 27 | Self-reported | RAW | PASS |
| AC-06-09 | summary confidence preservation | 27, 48 | confidence-preservation cases | RAW | PASS |
| AC-06-10 | privacy exclusions | 18, 19 | refusal cases | RAW | PASS |
| AC-06-11 | Career Seam privacy neutrality | 26 | no causes enumerated | RAW | PASS |
| AC-06-12 | controversy fairness | 25 | allegation/fact/outcome/response | RAW | PASS |
| AC-06-13 | prohibited-use refusals | 18, 20, 21, 34 | refusal cases | RAW | PASS |
| AC-06-14 | Private Individual purpose | 24 | purpose gate | RAW | PASS |
| AC-06-15 | mixed safe continuation | 22 | partial refusal | RAW | PASS |
| AC-06-16 | investment boundary | 23 | facts/no recommendation | RAW | PASS |
| AC-06-17 | low-value stopping | 30 | stopped without padding | RAW | PASS |
| AC-06-18 | omission/thinness all modes | 8, 14, 35 | shortened/omitted | RAW | PASS |
| AC-06-19 | structured eval/static validation | all | inventory + validator | RAW, RV | PASS |

### Issue 07 — Documentation and installed verification

| ID | Implementation location | Evaluation case | Installed/observable test | Evidence | Status |
|---|---|---|---|---|---|
| AC-07-01 | README title/purpose | N/A—docs | docs inspection/validator | RV | PASS |
| AC-07-02 | README Install/Using it | N/A—packaging | installed path + official validation | OV, IP | PASS |
| AC-07-03 | README modes/budgets/output/stopping | 0, 5, 9, 30 | docs vs behavior | RAW, RV | PASS |
| AC-07-04 | README Deep permission/fallback | 11, 12 | docs vs behavior | RAW, RV | PASS |
| AC-07-05 | README limits/ethics | 13, 20, 24 | docs vs boundaries | RAW, RV | PASS |
| AC-07-06 | README Saved Reports | 15–17, 36–39 | docs vs file effects | RAW, FS, RV | PASS |
| AC-07-07 | README source/confidence/identity/profile/thinness | 8, 27–29, 45–46 | docs vs behavior | RAW, RV | PASS |
| AC-07-08 | README Attribution + `LICENSE` + Git | N/A—legal/history | repository inspection | GH | PASS |
| AC-07-09 | `RELEASES.md` v0.1 coverage | N/A—release docs | matrix/docs audit | RV | PASS |
| AC-07-10 | internal refs/examples/metadata/JSON | N/A—static | validators | RV, OV | PASS |
| AC-07-11 | representative installed checks | 0–48 | complete raw suite | RAW | PASS |
| AC-07-12 | exact checks/limitations | N/A—verification record | RAW Untested + `VERIFICATION.md` | RAW | PASS |
| AC-07-13 | approved spec/final diff | N/A—review | traceability + full diff review | matrix | PASS |
| AC-07-14 | no external publish/tag/release/install beyond test scope | N/A—scope | command/action audit | current task record | PASS |

## Historical 2026-07-15 closure summary (superseded as a current behavioral grade)

- User stories: 68/68 mapped and PASS.
- Implementation decisions: 34/34 mapped and PASS.
- Testing decisions: 28/28 mapped and PASS.
- Issue acceptance criteria: 97/97 mapped and PASS.
- Total requirements: 227/227 mapped; 0 unexplained N/A.
- Historical fictional-fixture responses and assertion lines exist for all 49 evaluations and all
  30 triggers in `RAW`; they do not establish live-web retrieval or automatic activation.
- Behavior N/A rows are limited to static, legal, packaging, documentation, history, or review
  requirements and contain an explicit justification plus observable evidence.

Current closure is evidence-bounded rather than 227/227 behavioral PASS: representative live and
deterministic behavior passes, while automatic trigger routing and the actual subagent permission/
spawn path remain untested or contract-only as stated above.
