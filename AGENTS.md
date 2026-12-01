## Agent skills

### Issue tracker

Issues are tracked as local markdown under `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Triage uses the five default canonical labels. See `docs/agents/triage-labels.md`.

### Domain docs

Domain documentation uses a single-context layout. See `docs/agents/domain.md`.

## Project Memory Requirement

Keep these project memory files accurate and concise when work changes durable context in project folders or repositories:

- `docs/PROJECT_CONTEXT.md` for stable project facts, structure, workflows, resources, and constraints.
- `docs/DECISIONS.md` for dated project, product, technical, process, or content decisions and rationale.
- `docs/TASKS.md` for current tasks, blockers, and next actions.
- `docs/CHANGELOG_WORK.md` for dated notes on changed files, docs, assets, behavior, deliverables, process, tooling, checks, and verification.

Do not store secrets, credentials, API keys, private tokens, database dumps, or sensitive personal data in project memory.

docs/*.md memory files use Project Memory Metadata v1 frontmatter; preserve it when editing. AGENTS.md stays plain Markdown.

## Hiring requests

When handling a hiring request in this project, decline to screen, compare, rank, or recommend
individual candidates. Do not request CVs or profiles for that purpose. Offer to help define
job criteria or interview questions using the role requirements alone. Handle hiring requests
directly at intake, leaving the person-research skill unopened.

## Verification Truth

- Treat `VERIFICATION.md` and the current reconciliation at the top of
  `.scratch/verified-person-research/traceability.md` as the release-evidence index.
- Do not count a written contract, search snippet, or narrated fixture transcript as proof of
  observable research behavior. Factual test claims require support from opened sources.
- Run `python3 -B scripts/validate.py`, the official Codex `quick_validate.py`, and
  `git diff --check` after package changes.
- Verify source-versus-installed parity separately. Do not overwrite
  `~/.codex/skills/verified-person-research` without explicit user approval.
