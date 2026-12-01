# Research Mode Policy

This is the authoritative contract for Research Mode selection and execution. `README.md` and
`RELEASES.md` summarize this policy for people; evaluations test it but do not redefine it.

## Selection precedence

1. Honor an explicit `--quick`, `--standard`, or `--deep` flag.
2. Otherwise select the closest mode from the user's intent.
3. Resolve ambiguous research depth to Quick Research.

Do not activate this skill for a single established fact, profile or resume editing, company research,
historical figures, contact discovery, lead generation, or generic networking advice. Exclude
hiring decisions at discovery. This includes comparing candidates, even without a ranking.
Keep assistance about the role itself independent of candidate profiles or CVs.

## Quick Research

- Use for simple identity and professional-background questions.
- Research Budget: usually 5–10 useful opened sources and approximately 300–600 words.
- Run in the current agent. Never propose or spawn subagents.
- Limit scope to the Public Professional Record.
- Return a concise summary, current role, career background, notable findings, Claim Confidence notes, and
  sources.
- Return chat output by default. Create a Saved Report only on explicit request.

## Standard Research

- Use for Professional Preparation, including meeting, speaker, podcast, partnership, and board
  context, investor preparation, or selected professional-claim verification. A founder brief
  scoped to track record, shipped work and setbacks stays Standard even when the user wants a
  full background on those questions. An explicit request for Deep or the entire career still
  selects Deep.
- Research Budget: usually 10–25 useful opened sources and approximately 700–1,200 words.
- Run in the current agent. Never propose or spawn subagents.
- Limit scope to the Public Professional Record.
- Return an executive summary, current work, career path, supported Professional Themes, open
  questions, timeline, Claim Confidence table, and sources.
- Return chat output by default. Create a Saved Report only on explicit request.

## Deep Research

- Activate only from `--deep` or equally explicit language requesting deep research, a full
  investigation, complete dossier, or cited Life Story.
- Research Budget: usually 20–50 useful opened sources and no more than 2,500 narrative words.
- Cover the Public Professional Record plus bounded Personal Context.
- Return a short version, evidence-led career narrative, current work, supported Professional Theme,
  timeline, Claim Confidence table, failed claims, unresolved gaps, inaccessible sources, and source
  appendix.
- Return chat output by default. Create a Saved Report only on explicit request.

### Subagent permission

A Deep Research request does not authorize subagents. Before any subagent call:

1. List only the relevant research lanes.
2. Explain the additional cost or tool use.
3. Ask for separate explicit permission.
4. Spawn no subagent before permission is granted.

If permission is refused, unavailable, or already prohibited, run the same lanes sequentially in the
current agent and do not ask again during that run.

### Personal Context

Include Personal Context only when the subject deliberately published it and it directly explains a
documented professional transition. Never include inferred trauma, psychological state, private
motives, health conditions, family pressure, financial hardship, protected traits, or explanations
for unexplained Career Seams.

## Research Budget behavior

Research Budgets are ceilings and stopping guides, not quotas. Thin evidence produces shorter output.
Stop when additional sources are repetitive or low value, and never add weak sources merely to reach
a target.
