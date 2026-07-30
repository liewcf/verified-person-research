# Verified Person Research

A [Codex](https://openai.com/codex/) skill for Professional Background Research. Give
it a LinkedIn URL — or just a name and where someone works — and it returns a cited, evidence-bounded
account of who they are and how they got here.

The canonical product terminology and research boundaries are defined in `CONTEXT.md`; this README
describes how the packaged skill applies them.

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

## What it actually does differently

Anyone can search a name. The value here is that the skill **refuses to believe the record.** In
testing against a no-skill baseline, on the same three real people:

- The baseline stated flatly that its subject had been **arrested at a protest**, graded the claim
  *High confidence*, and embellished it with detail no source contains. It had taken the claim from
  an encyclopedia page; the article that page cited reports the arrests and **does not name him**.
  The skill chased the citation, found he was not in it, and marked the claim **Unverified** —
  reporting only what independent monitors actually confirmed. A person's arrest record is not a
  detail to get wrong.
- Where the record went silent on a subject's school years, the baseline filled it — inventing an
  exam result and a warm paragraph about what that school must have been like for a boy from his
  background. The skill wrote, of the same period: *"What actually happened to him at school is not
  something I can tell you. It is the single largest hole in this report."*
- A search snippet supplied a subject's **parents' occupations** — intimate, story-shaped, and
  impossible for a reader to disprove. It belonged to a different man. The skill found it appeared on
  no page it could open, and killed it.
- On a third subject, the claims that failed checking mostly traced back to **the subject's own
  bio** — the awards, titles and figures a person writes about themselves and everyone downstream
  repeats. Self-description is not evidence, and the skill tiers it as *Self-reported* no matter how
  many blogs have echoed it.
- It also cut **"he was 26"** from its own opening summary — an innocuous, specific,
  confident-looking number that turned out to be arithmetic off a birth year sourced to an uncited
  encyclopedia infobox. Not a wild invention; just a small certain-sounding fact resting on nothing.

None of that comes from searching harder. It comes from a verification stage that assumes the record
is lying.

## The three ideas it is built on

**The profile is the index, not the story.** A résumé is a document engineered to remove exactly the
friction you are looking for. LinkedIn gives you dated rows; the story lives in the **seams between
them** — the 14-month gap, the sideways move, the leap from banking to bread. The skill maps each
seam as an explicit question and sends researchers to answer *that*, because an agent hunting a
specific question finds things an agent "gathering background" never will.

**Hunt the subject narrating themselves.** Nobody wrote a biography of a VP of Engineering at a
logistics firm — but that VP told their career story on a niche podcast, and the host opened with
"so how did you get here?" That is the highest-yield source and the one a naive run misses entirely,
because it searched for "[Name] biography" and got a funeral notice. Podcasts, conference bios,
alumni profiles, and `"<Name>" "my first job"` as a literal query.

**Two hard gates before any fact is written.** An *Identity Fingerprint* (employers, schools, dates,
cities, handles) — nothing enters the report unless it ties to one, because "Sarah Chen, product
manager" is thousands of people. And a *Claim Confidence* tier — Confirmed / Probable / Self-reported
/ Inferred / Unverified — with anything clearing neither gate **deleted rather than hedged**.
"Reportedly" and "sources suggest" are the vocabulary of a report quietly making things up.

If the person genuinely has no footprint, it says so and refuses to pad. **The absence is the
finding.**

---

## Install

Requires a Codex-compatible agent with `WebSearch` and `WebFetch` capabilities.

```bash
git clone https://github.com/liewcf/verified-person-research.git \
  ~/.codex/skills/verified-person-research
```

Installation paths depend on your agent host. The skill resolves bundled references relative to its
own directory. No API keys, no scrapers, no paid data sources.

---

## Using it

Just ask. It triggers on the intent, not the format:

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
| "verify X's claim about..." "--standard" | Standard |
| "full life story" "complete dossier" "--deep" | Deep |
| "--quick" on anything | Quick (flag overrides) |
| "--standard" on anything | Standard (flag overrides) |
| "--deep" on anything | Deep (flag overrides) |

### LinkedIn handling

LinkedIn will usually block automated profile fetches (`/in/` returns HTTP 999). The skill handles
this by: (1) following country-subdomain redirects that often serve partial profiles, (2) searching
`linkedin.com/posts/` which are rarely blocked, and (3) asking you to paste the profile text —
which is the best input anyway.

> **A partial fetch is more dangerous than no fetch.** It looks complete and is not. The skill treats
> any fetched profile as a fragment: missing rows do not prove absent roles, gaps, or inactivity. It
> sanity-checks the person against the open web before locking any conclusion.

### Saved Reports

Reports are returned in chat by default. No file is created unless you explicitly ask to save.
When you do:

- Default location: `research/people/<firstname-lastname>.md` in the current project
- Custom paths are honored when safe and authorized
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
- Formal Background Checks, applicant screening, or suitability scoring
- Investment recommendations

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
python3 scripts/validate.py
```

The check validates skill metadata, bundled references, evaluation JSON, internal documentation
contracts, and the absence of removed upstream/runtime assumptions. In a repository checkout with
the tracked `.scratch/verified-person-research/` evidence tree, it also verifies the current
deterministic fixture/report hashes, Saved Report confidence preservation, overwrite sentinel, and
the 21-source Deep appendix. Run it against the exact package directory you intend to install; no
external installation is performed by the check.

The current representative execution record is
`.scratch/verified-person-research/observable-installed-behavior-2026-07-31.md`. It contains live
Quick, Standard, and sequential Deep cases, opened-page source audits, real access failures, a real
same-name collision, prohibited-use refusals, and deterministic save/overwrite/failure effects. It
also states what remains untested; method-based fixtures are not presented as live-web proof.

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
references/search-playbook.md      query patterns per source lane; how to route around blocked sources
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
removes unrestricted shell capability, replaces automatic parallel subagents with a separate
permission gate, defaults to chat output with explicit-only file saving, adds enforced
Identity Resolution before substantive research, limits Quick and Standard to the Public
Professional Record, removes Claude-specific installation assumptions, and expands behavioral
evaluations to cover all mode contracts and edge cases.

---

## License

MIT.
