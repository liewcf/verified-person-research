---
title: Project Context
description: Stable project facts, structure, workflows, resources, and constraints.
doc_type: context
status: stable
created: 2026-07-31
updated: 2026-12-02
tags:
  - project-memory
  - context
  - durable-knowledge
audience:
  - agent
  - maintainer
related:
  - DECISIONS.md
  - TASKS.md
  - CHANGELOG_WORK.md
---

# Project Context

## Overview

- Project purpose: A Codex skill for evidence-bounded Professional Background Research on real
  people, with explicit identity, confidence, privacy, and prohibited-use controls.
- Primary users: Codex users requesting Quick, Standard, or explicitly selected Deep Research.
- Repository version: v0.2 in the [release notes](../RELEASES.md). The Codex entry point declares
  `name` and `description`.
- December verification covers live Quick, Standard and sequential Deep citation checks at
  `d5096a3`, automatic routing and pre-authorized delegation at `f0c86d4`, and a final installed
  rerun that matched all 30 routing cases. The [verification record](../VERIFICATION.md) identifies
  the revisions, setup and behavior covered by each run.
  The discovery description gives Codex a hiring refusal it can use before reading the skill.
  In this checkout, `AGENTS.md` also directs Codex to decline candidate comparison.
  Other workspaces control their own replies to excluded requests.
  The active installation at `~/.agents/skills/verified-person-research` matched the package before
  the v0.2 documentation update. Its skill entry point remains byte-identical to the repo copy.

## Project Structure

- `SKILL.md`: executable skill workflow and safety gates.
- `CONTEXT.md`: canonical product terminology and research boundaries.
- `references/`: mode, verification, search, output, Deep Research, and Saved Report contracts.
- `evals/`: structured response and trigger evaluation inventories.
- `scripts/validate.py`: repository/package contract and durable evidence validator.
- `.scratch/verified-person-research/`: specification, seven local tickets, traceability, historical
  evidence, current observable evidence, and deterministic fictional fixtures.
- `VERIFICATION.md`: current release-evidence index and exact validation surface.

## Key Workflows

- Repository validation: `python3 -B scripts/validate.py`.
- Official validation: `/usr/bin/python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py .`.
- Validator regression tests: `python3 -B -m unittest discover -s tests -v`.
- Installed validation: run both validators against the active installation directory.
- Package parity: `diff -qr --exclude=.git --exclude=.scratch --exclude=__pycache__ . ~/.agents/skills/verified-person-research`.
- Review method: reconcile the specification, seven local tickets, traceability matrix, current
  observable evidence, historical evidence class, repository source, and installed copy.
- Acceptance criteria: observable behavior must be supported by opened sources rather than search
  snippets; contract review and narrated fixtures must remain labeled as such.

## Constraints

- Reports remain in chat unless saving is explicitly requested; existing files require overwrite
  approval, and the default project-local path is `research/people/<firstname-lastname>.md`.
- Requesting Deep Research is not permission to spawn subagents. Explicit permission is separate,
  and sequential Deep Research is the fallback.
- The skill prohibits contact enrichment, surveillance, protected-trait inference, Formal
  Background Checks, applicant screening, and private-data acquisition.
- Installed synchronization, tags, packaged releases, marketplace publication, and deployments are
  separate authorization boundaries.
- The project preserves upstream MIT attribution and history from
  `andreteow/linkedin-life-story` while publishing the Codex fork through `origin`.
