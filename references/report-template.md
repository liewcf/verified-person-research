# Report Template

The output shapes for each Research Mode. Follow the structure; write the prose like a human, not a
form.

Reports are returned in chat by default. When the user explicitly requests a Saved Report, save to
`research/people/<firstname-lastname>.md` within the current project unless the user specifies a path.

Use the canonical terminology and boundaries in `CONTEXT.md`. This template defines output shape; it
does not broaden the permitted research scope.

---

## Quick Research output

Concise professional-background answer. Omit sections with no evidence.

```markdown
## <Full Name>

Current role and one-line professional context.

### Background

Cover relevant roles, employers and education. Attribute Self-reported details, including a
current role supported only by the subject's profile. Keep each material qualification with its claim.

### Notable findings

What stands out about the public record. Evidence-sensitive: a thin record produces a short section.

### Claim Confidence notes

Any important qualification: Self-reported claims, unverified assertions, sources that could not be
opened.

### Sources

Numbered, linked to the claims they support, with URLs. Mark each as [primary], [press], [company], or [record].
```

---

## Standard Research output

Sourced professional brief. Omit sections with no evidence.

```markdown
# <Full Name>

**Researched:** <date> · **Sources:** <N> · **Footprint:** rich | moderate | thin | near-zero
**LinkedIn:** <url>  (if available)

## Executive summary

Who they are now, their professional arc in one paragraph, and the most important finding. A reader
who stops here should have learned something real.

## Current work

Current role, responsibilities, recent activity, and what they have said publicly about what is next.

## Career path

Key roles and transitions, in chronological order. Each transition that is unexplained is stated as
such, without speculation. Notable Career Seams are identified as research questions.

## Professional Themes

Recurring patterns supported by documented professional choices or the subject's own explicit
explanation. Not inferred personality traits or private motives.

## Open questions

Career Seams and other gaps the research surfaced but could not answer. State why each remains open.

---

# Appendix

## Timeline

| Period | What | Claim Confidence | Source |
|---|---|---|---|
| … | … | … | … |

Show only documented intervals between established anchors. Missing profile content alone does not
establish a gap.

## Claim Confidence table

| Claim | Claim Confidence | Basis |
|---|---|---|
| … | … | … |

Every load-bearing claim, and how solid it is. Uses the canonical classifications: **Confirmed**,
**Probable**, **Self-reported**, **Inferred**, **Unverified**.

## Sources

Numbered, matching inline citations. Title, publisher, date, URL. Mark each as **[primary]**
(the subject's own words), **[press]**, **[company]** (the employer speaking about its own person —
not a neutral witness), or **[record]**.
```

---

## Deep Research output

Full cited Life Story. Omit sections with no evidence.

```markdown
# <Full Name> — Life Story

**Researched:** <date> · **Sources:** <N> · **Footprint:** rich | moderate | thin | near-zero
**LinkedIn:** <url>  (if available)

> Include this line ONLY when it applies:
> **Minimal public footprint.** The opened sources establish only the details below.
> The Gaps section lists what I could not verify.

## The short version

Who they are now, and the one sentence that explains how they got there. A reader who stops here
should still have learned something real.

Inline citations are optional here — it is a recap, and brackets make it unreadable. Two rules make
that licence safe, and both get broken in practice:

1. **Every fact here must appear, cited, in the body below.**
2. **Nothing here may sound surer than the body does.** A claim tiered *Self-reported* downstream
   must read as *"by their own account…"* here, not as fact. This is the sneaky one: the report stays
   technically honest while the summary — the part most people actually read — quietly upgrades a
   claim the report itself doubts.

Check both explicitly before saving.

## Early professional context

Where the professional record starts: education, the first role, and documented professional choices.
If the record begins at their first job, then the story begins at their first job. Do not reach for
private background or an unsupported origin story.

## <Narrative sections — name them for the chapters of the actual life>

Not "Career History". Use headings that carry meaning: "The Goldman years", "Leaving the money",
"Building Ovenbird". Three to five sections, chronological, each covering an era and — crucially —
**the Career Seam that ends it**. State the documented transition; if the record does not explain it,
say so without speculating about private causes.

Every factual sentence is supported by an opened source. Visibly mark Inferred reasoning and
load-bearing Unverified claims; delete unsupported, non-load-bearing candidate facts.

Quote them directly wherever you have their words. Their voice is the point.

## Where they are now

Current role, documented professional priorities, and what they have said publicly about their work.

## The Professional Theme

A recurring pattern supported by repeated documented professional actions or the subject's explicit
explanation. Do not infer personality, motives, psychology, or a hidden narrative. Omit this section
when the evidence does not establish a Professional Theme.

---

# Appendix

## Timeline

| Period | What | Claim Confidence | Source |
|---|---|---|---|
| 2011–2015 | BA Economics, University of Michigan | Self-reported | [1] |
| 2015–2019 | Goldman Sachs — Analyst → VP | Confirmed | [1][4] |
| 2019–2020 | *No public source explains the transition between established anchors; this is a Career Seam, not evidence of a cause.* | — | — |
| 2020– | Founder, Ovenbird Bakery | Self-reported | [2] |

Show documented intervals between established anchors as rows. Missing profile content alone is not
evidence of a gap or a life event.

## Claim Confidence table

Every load-bearing claim, and how solid it is. This is what makes the report auditable — a reader
should be able to look up any sentence in the narrative and find out how much to trust it.

| Claim | Claim Confidence | Basis |
|---|---|---|
| Left Goldman in 2019 after making VP | Confirmed | Two Independent Sources [4][7] |
| Started Ovenbird after leaving Goldman | Self-reported | Their own account on the *Rise & Grind* podcast [2] |

Use the canonical Claim Confidence definitions in `CONTEXT.md`: Confirmed, Probable, Self-reported,
Inferred, and Unverified.

## Claims that did not survive checking

Include this section whenever something in circulation turned out not to hold. It is frequently the
most useful part of the report, because it is the part that stops the reader repeating a falsehood
they would otherwise have had no reason to doubt.

| Claim in circulation | Where it comes from | What checking found |
|---|---|---|
| "Arrested at the protest" | Wikipedia; repeated in most summaries | The article Wikipedia cites reports 31 arrests and **does not name her** [4]. She may have been among the unnamed; nothing establishes it. Independent monitors confirm only that she was *questioned* [5][6]. |
| "CMO at Northwind" | Aggregator sites, her own bio | Independent Sources title her Head of Partnerships [8][9]. The CMO was someone else. |
| "Raised 22M, PE-backed" | Her company's own team page | The figure appears in no source outside that page [10]. Contemporary press describes a single private backer. |
| "Led the Northwind acquisition" | A search snippet | No opened source attributes the acquisition to this person. Excluded. |

State what checking found, not a verdict you cannot support. "The source does not establish this" is
different from "this is false", and the difference is the whole point.

## Gaps — what I could not establish

The honest list. Name the Career Seam questions that stayed unanswered, and say *why*: no public
source, a name collision that could not be broken, a platform that blocked the fetch, a footprint in
a language you could not search. Also name the sources you tried and could not reach.

This section is not an apology. It is the part of the report that tells the reader how much of the
picture is missing — and a report that hides its blind spots cannot be trusted by anyone except the
person who wrote it.

## Sources

Numbered, matching the inline citations. Title, publisher, date, URL. Mark each as **[primary]**
(the subject's own words), **[press]**, **[company]** (the employer speaking about its own person —
not a neutral witness), or **[record]**.

1. LinkedIn profile, as provided by user, retrieved <date> — [primary]
2. "Ep. 112: Sarah Chen on leaving finance", *Rise & Grind*, Mar 2022, <url> — [primary]
3. …
```

---

## Notes on writing it

**Headings are an argument.** "Career History" tells the reader nothing. "Leaving the money" tells
them a life turned. Name the chapters for what happened in them.

**The short version is the part most people will actually read.** Make it carry weight.

**Do not let citation discipline decay.** It always holds in the first section and slips by the
fourth, where the prose gets confident and the sources thin out. That is precisely where invention
creeps in. Watch for it.

**Never state an address, private family information, or anything about health, finances, religion,
or politics as part of this professional report.** Use a birth year only when a reliable public
source supports it and it is materially necessary to resolve identity or answer the professional
request. Deep Research may include Personal Context only when the subject deliberately published
non-sensitive context that directly explains a documented professional transition.
