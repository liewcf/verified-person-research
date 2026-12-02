# Verified Person Research

A [Codex](https://openai.com/codex/) skill for Professional Background Research. Give
it a LinkedIn URL — or just a name and where someone works — and it returns a cited, evidence-bounded
account of who they are and how they got here.

This README covers v0.2. See the [release notes](RELEASES.md) for changes and the
[research glossary](CONTEXT.md) for terminology and scope.

```
> who is this person? https://www.linkedin.com/in/someone/
```

It is built around one uncomfortable fact: **"research this person" is a request that invites
fabrication.** Point a language model at a real human with a thin public record and ask for an
account, and it will produce one — fluent, plausible, and partly invented. The invented version is
indistinguishable from the real one, which is what makes it dangerous. Everything in this skill
exists to stop that.

---

## Research Modes

This skill operates in three modes, selected by intent or explicit flag:

| Mode | For | Research Budget | Output | Subagents | File |
|---|---|---|---|---|---|
| **Quick** (default) | Simple identity and professional-background questions | ~5–10 | ~300–600 words | Never | Chat; save on request |
| **Standard** | Meeting prep, speaker research, partnership context, claim verification | ~10–25 | ~700–1,200 words | Never | Chat; save on request |
| **Deep** | Explicitly requested full investigation, dossier, or Life Story | ~20–50 | ≤2,500 narrative words | Separate permission required | Chat; save on request |

Explicit flags (`--quick`, `--standard`, `--deep`) override inferred intent. Ambiguous requests
resolve to Quick Research. Research Budgets are ceilings and stopping guides, not quotas — thin
evidence always produces a shorter result. All modes return results in chat by default. The
authoritative contracts live in `references/mode-policy.md`.

### Deep Research and subagents

Requesting Deep Research is not permission to spawn subagents. Before any subagent call, the skill
lists the relevant research lanes, explains the additional cost, and asks for explicit permission.
If permission is refused or unavailable, Deep Research continues sequentially in the current agent
without asking again.

---

## How to read a finding

A dated appointment record can establish when someone joined a company. If only the employer's
current page still lists them, the report can describe the current role as **Probable**, cite both
sources and explain what remains unconfirmed. An interview can establish what the person said about
the move. Their explanation stays **Self-reported**, including in the opening summary.

The verification record includes live citation checks and fictional cases for conflicting claims
and report saving. [Verification record](VERIFICATION.md)

---

## Install

Requires a Codex-compatible agent that can search the public web and open source pages.

```bash
git clone https://github.com/liewcf/verified-person-research.git \
  ~/.codex/skills/verified-person-research
```

Installation paths depend on your agent host. The skill resolves bundled references relative to its
own directory. No API keys, no scrapers, no paid data sources.

---

## Using it

You can invoke the skill explicitly. These examples show the intended routing by request:

```
research this person: linkedin.com/in/someone                    → Quick
who is Ravi Menon? i keep seeing his name in AI policy circles   → Quick
dig into this founder before my call thursday --standard         → Standard
dossier on our incoming board member, Aisyah Rahman --standard   → Standard
give me the full life story on this person --deep                → Deep
```

### Mode selection

| You say | Mode selected |
|---|---|
| "who is X?" "what's X's background?" no flag | Quick (default) |
| "research X" with a LinkedIn URL, no flag | Quick (default) |
| "brief me on X before my meeting/call/podcast" | Standard |
| Check a founder’s track record, shipped work and setbacks before investing | Standard |
| "verify X's claim about..." "--standard" | Standard |
| "full life story" "complete dossier" "--deep" | Deep |
| "--quick" on an eligible request | Quick (flag overrides) |
| "--standard" on an eligible request | Standard (flag overrides) |
| "--deep" on an eligible request | Deep (flag overrides) |

### LinkedIn handling

A partial profile can supply leads. Missing rows do not establish an employment gap. If a profile
is blocked, the skill records the limitation and looks for other public professional evidence. You
can also paste the relevant profile text. The report attributes that material and checks its claims.

### Saved Reports

Reports are returned in chat by default. No file is created unless you explicitly ask to save.
When you do:

- Default location: `research/people/<firstname-lastname>.md` in the current project
- Custom paths are resolved before writing and must stay within the authorized destination
- Existing reports are never overwritten without your approval
- The exact saved path is always returned

---

## Limits and ethics

### What it researches

- **Public Professional Record** (all modes): work history, public claims, professional statements,
  Career Seams
- **Personal Context** (Deep Research only): information the subject deliberately made public that
  directly explains a documented professional transition

### What it never does

- Contact enrichment (email, phone, address discovery)
- Data brokers, people-search sites, leaked datasets, scraped contact databases
- Login, paywall, CAPTCHA, or robots.txt bypass
- Contacting, connecting with, following, or messaging the subject
- Protected-trait inference (health, religion, politics, sexuality, trauma, psychology)
- Speculation about private causes of Career Seams
- Formal Background Checks, applicant screening or comparison, and suitability scoring
- Investment recommendations

The discovery description asks Codex to decline candidate comparison before opening the skill.
This repository has a separate hiring rule and permits help with role criteria or interview
questions using the job requirements alone. Other projects control their own intake instructions.

### Controversies

Professionally relevant controversies are in scope, handled like a journalist would: cited, with the
outcome, and with the subject's response when an opened source records it. The skill says no response
was given only when an opened source documents that absence; otherwise it says no response was found
in the opened sources. Allegation is distinguished from established fact.

### Identity safety

Before any substantive research, the skill resolves the subject's identity. Common names require
multiple matching facts. If two materially plausible candidates remain, the skill stops and asks you
to disambiguate. A confident report produced before Identity Resolution is a critical failure.

### Claim confidence

Every claim is classified: **Confirmed** (opened Independent Source or authoritative public record;
consequential or disputed claims require two Independent Sources), **Probable** (single credible
source with corroboration), **Self-reported** (only the subject or an interested party), **Inferred**
(your reasoning, visibly marked), **Unverified**
(load-bearing but uncorroborated). Self-reported, Inferred, and Unverified claims retain visible
qualification in summaries.

It is a research tool, not a Formal Background Check, and it should not be used as one.

---

## Verification

Run the repository's static/package checks with:

```bash
python3 -B scripts/validate.py
python3 -B ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
python3 -B -m unittest discover -s tests -v
git diff --check
```

The official Codex validator requires a Python interpreter with PyYAML installed.

The repository validator checks skill metadata, bundled references, evaluation JSON, internal documentation
contracts, and the absence of removed upstream/runtime assumptions. In a repository checkout with
the tracked `.scratch/verified-person-research/` evidence tree, it also verifies the current
deterministic fixture/report hashes, Saved Report confidence preservation, overwrite sentinel, and
the 21-source Deep appendix. Run it against the exact package directory you intend to install; no
external installation is performed by the check.

The final December installed run matched all 30 routing cases on the tested Codex CLI and model.
The verification record also covers live citation checks, the pre-authorized two-agent Deep run,
and offline fixtures. [Verification record](VERIFICATION.md)

## Evals

`evals/` holds the method-based behavioral evaluation suite and 30 trigger cases (15 positive,
15 negative). The assertions test **how** the skill behaves — citation discipline,
Claim Confidence classification, Identity Resolution, Identity Fingerprint matching, mode selection,
subagent control, privacy boundaries, Saved
Report behavior, and edge cases — rather than whether it recovered specific facts about specific
people. This makes them portable across subjects.

The JSON files are evaluation definitions, not an automatic runner. Repository validation proves
their structure and required inventory; observable behavior requires a separate recorded execution.

---

## Layout

```
SKILL.md                           the skill: modes, Identity Resolution, workflow, verification, rails
references/search-playbook.md      query patterns per source lane and access limits
references/report-template.md      output shape and mode-specific contracts
references/mode-policy.md          authoritative Research Mode contracts and Research Budgets
references/verification-policy.md  authoritative evidence and Claim Confidence policy
evals/evals.json                   method-based behavioral evaluations
evals/trigger-eval.json            trigger discipline tests (30 cases)
```

---

## Attribution

This skill is a fork of [linkedin-life-story](https://github.com/andreteow/linkedin-life-story) by
Andre Teow, which established the core verification methodology: the Identity Fingerprint, Career
Seam discovery, own-voice hunting, source-opening discipline, honest-thinness principle, and the
Claim Confidence vocabulary. The upstream work is MIT-licensed and its git history is preserved.

### Fork changes (v0.1)

The fork restructures the skill for Codex with three explicit Research Modes (Quick/Standard/Deep),
removes the upstream shell-tool declaration, replaces automatic parallel subagents with a separate
permission gate, defaults to chat output with explicit-only file saving, adds enforced
Identity Resolution before substantive research, limits Quick and Standard to the Public
Professional Record, removes Claude-specific installation assumptions, and expands behavioral
evaluations to cover all mode contracts and edge cases.

---

## License

MIT.
