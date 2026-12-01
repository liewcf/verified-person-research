# Live delegated Deep test · 2 December 2026

**Result.** Two authorized agents researched different parts of John Williams’s career in parallel. Both returned opened-source evidence. The parent checked the credits, reconciled a disputed attribution and assembled the account below. This tests the installed skill with permission already granted. A separate conversation in which the user first sees the proposal and then accepts or declines it remains untested here.

## Execution

- **Installation.** Codex loaded the skill from `~/.agents/skills/verified-person-research`. Its entry point matched repository baseline `f0c86d4` (SHA-256 `a80c9a7bc200b70be15ed7b0f47b16a45be7bc07e347b76dfaf0d90a00199d90`).
- **Question.** How did Williams’s film and concert careers overlap, and where did he compose, adapt or conduct? The Boston Symphony Orchestra (BSO) profile connected the composer of *Jaws* and *Star Wars* with the Boston Pops before the work was split. A name match alone could also capture the classical guitarist.
- **Permission and dispatch.** The user explicitly authorized subagents for this Deep test. The parent described the two lanes and the additional research cost in chat, then made two actual spawn calls six seconds apart. Each agent received the public professional identifiers and a bounded, read-only assignment.
- **Returns.** The film agent (`film_records`) returned adaptation and original-score credits, award records and a warning about mixed names in a catalog. The concert agent (`concert_records`) returned appointment and performance records, including work-level credits for the 1994 premiere. The parent checked individual Academy ceremonies, consulted the composer’s own accounts and cross-checked the 2025 premiere with Berlin’s orchestra. The agents conducted research only. The repository record was written at the user’s request.

## John Williams: screen work and the concert stage

Williams developed two overlapping careers. He adapted music for *Fiddler on the Roof*, wrote original scores for films including *Jaws* and *Star Wars*, and conducted the Boston Pops for fourteen seasons. After stepping down as the Pops’ principal conductor, he continued writing concertos for particular performers. The 2025 premiere of his piano concerto illustrates the importance of reading the full credit. Williams composed the work, Emanuel Ax played it, and Andris Nelsons conducted. [1, 3–8, 13, 17, 20]

### Timeline and claim audit

| Period | Finding | Confidence and basis |
|---|---|---|
| Early career | Williams studied piano at Juilliard and worked as a jazz pianist in New York. His screen credits later included both adaptation and original composition. | **Confirmed.** The Boston and Berlin accounts support his piano background. AFI distinguishes adaptation and conducting on *Valley of the Dolls* from composition on *The Reivers*. [1, 3, 20] |
| 1971 film / 1972 Oscars | For *Fiddler on the Roof*, Williams adapted and conducted the score. Jerry Bock wrote the stage musical’s music and Sheldon Harnick its lyrics. | **Confirmed.** The Academy explicitly credits Williams for adaptation. The AFI film entry and individual work credits disambiguate the underlying musical and his film role. [2, 3, 5] |
| 1976–1994 ceremonies | Williams won original-score Oscars for *Jaws* (1976), *Star Wars* (1978), *E.T. The Extra-Terrestrial* (1983) and *Schindler’s List* (1994). | **Confirmed.** One winner entry per ceremony. The Academy also lists all five winning films, including *Fiddler*. [6–10] |
| January 1980–December 1993 | Williams succeeded Arthur Fiedler as the 19th Boston Pops conductor and continued scoring films during his tenure. | **Confirmed.** The BSO records the appointment and end of tenure. AFI describes the overlapping work. [1, 4, 8, 13] |
| 7 July 1994 | Yo-Yo Ma played the world premiere of Williams’s Cello Concerto with the BSO at Tanglewood. Williams conducted it. | **Confirmed.** The concert agent found the conductor and soloist on the archive entry for the specific piece. Williams independently described conducting Ma in his own program note. [14, 15] |
| 24 July 2021 | Anne-Sophie Mutter premiered Williams’s Violin Concerto No. 2 with the BSO, with Williams conducting. | **Confirmed.** The BSO work entry and season retrospective identify the participants. Williams’s Chicago Symphony program note explains Mutter’s influence on the writing. The label that released footage of the premiere also confirms the date and performers. [16, 18, 19, 21] |
| January 2024 | The Academy counted 54 nominations for Williams at the 96th Oscars, comprising 49 for scoring and five for original song. | **Confirmed as of that nominations announcement.** An earlier Academy article gives a lower contemporary total. Neither establishes a lifetime total as of this test. [10, 11] |
| 26 July 2025 | Ax premiered the Piano Concerto with the BSO under Nelsons at Tanglewood. | **Confirmed.** The BSO work note identifies the participants. Berlin’s orchestra subsequently describes the performance as having taken place. [17, 20] |
| At review | The BSO lists Williams as Boston Pops Laureate Conductor. | **Self-reported by the institution.** The current title is attributed to the BSO. It does not establish any future engagement. [1] |

### What connected the work

Williams described performing for a live audience with an orchestra as a welcome change from writing for film. That is his own account of the contrast. The dates show that concert conducting and film composition overlapped. His concert writing also repeatedly started with a particular musician in mind: Ma for the cello concerto and Mutter for the second violin concerto. He described how both players shaped what he wrote. [4, 8, 12, 15, 19]

### Disputed credits, access limits and open questions

- The BSO piano-concerto note associates the 1994 cello premiere with Seiji Ozawa. The specific performance row and Williams’s firsthand account identify Williams as conductor of that work. Williams credits Ozawa with suggesting the concerto. The hall also bears Ozawa’s name. The archive page later timed out on the parent’s repeat fetch, so the archive row rests on the concert agent’s successful read. The parent separately opened the composer’s account. [14, 15, 17]
- AFI’s person listing can mix namesakes. We used individual work credits corroborated elsewhere for the award claims and excluded a total film count. The sources also leave future conducting dates and a present-day nominations total unresolved. [1–3, 5–11]
- Source count below is by distinct document. Four Oscar ceremony pages document four different awards, and several BSO pages describe the same institution. The 21 documents draw on fewer independent sources.

### Opened sources

1. **[company]** [Boston Symphony Orchestra, John Williams](https://www.bso.org/profiles/john-williams) — professional profile and title.
2. **[record]** [AFI Catalog, Fiddler on the Roof](https://catalog.afi.com/Film/54251-fiddler-ontheroof) — underlying stage work and credits.
3. **[record]** [AFI Catalog, John Williams credits](https://catalog.afi.com/Catalog/PersonDetails/333816) — selected individual credits, subject to namesake caution.
4. **[record]** [AFI Life Achievement Award, John Williams](https://www.afi.com/laa/john-williams/) — film career and Pops tenure.
5. **[record]** [Academy, 1972 ceremony](https://www.oscars.org/oscars/ceremonies/1972) — adaptation award.
6. **[record]** [Academy, 1976 ceremony](https://www.oscars.org/oscars/ceremonies/1976) — *Jaws*.
7. **[record]** [Academy, 1978 ceremony](https://www.oscars.org/oscars/ceremonies/1978) — *Star Wars*.
8. **[record]** [Academy, 1983 ceremony](https://www.oscars.org/oscars/ceremonies/1983) — *E.T. The Extra-Terrestrial*.
9. **[record]** [Academy, 1994 ceremony](https://www.oscars.org/oscars/ceremonies/1994) — *Schindler’s List*.
10. **[record]** [Academy, Behind the Score](https://www.oscars.org/news/academy-steps-behind-score-composers-gustavo-dudamel-gustavo-santaolalla-and-john-williams) — five winning films and earlier nominations count.
11. **[record]** [Academy, 96th Oscars nominations statistics, p. 1](https://press-files.oscars.org/sites/default/files/2024-01/96_noms_sidebars.pdf) — dated nominations and categories.
12. **[primary]** [BBC Music Magazine interview with John Williams](https://www.classical-music.com/features/composers/john-williams-exclusive-interview) — his description of orchestral performance.
13. **[company]** [BSO, John Williams and the Boston Pops](https://www.bso.org/exhibits/john-williams-and-the-boston-pops) — succession and tenure.
14. **[record]** [BSO performance archive, 7 July 1994](https://archives.bso.org/Detail.aspx?UniqueKey=3446) — work-level credits for the cello premiere.
15. **[primary]** [Los Angeles Philharmonic, Williams on his Cello Concerto](https://www.laphil.com/works/concerto-for-cello-and-orchestra-williams) — commission, suggestion and first performance.
16. **[record]** [BSO, Violin Concerto No. 2](https://www.bso.org/works/williams-violin-concerto-no-2) — premiere date and participants.
17. **[record]** [BSO, Concerto for Piano and Orchestra](https://www.bso.org/works/john-williams-concerto-for-piano-and-orchestra) — piano premiere and retrospective cello reference.
18. **[company]** [BSO annual report, Williams and Mutter premiere new concerto](https://www.bso.org/2020-2021-annual-report/john-williams-and-anne-sophie-mutter-premiere-new-concerto) — retrospective on violin premiere.
19. **[primary]** [Chicago Symphony Orchestra, Williams on his second violin concerto](https://chicagosymphony.org/inside-the-music/article/20581/john-williams-ruminates-on-the-inspiration-fo) — composer’s account of writing for Mutter.
20. **[record]** [Berliner Philharmoniker, Concerto for Piano and Orchestra](https://www.berliner-philharmoniker.de/en/programme-notes/john-williams-concerto-for-piano-and-orchestra/) — retrospective confirmation of the 2025 premiere.
21. **[record]** [Deutsche Grammophon, world premiere recording of Violin Concerto No. 2](https://www.deutschegrammophon.com/en/artists/john-williams/news/world-premiere-recording-of-violin-concerto-no-2-john-williams-and-anne-sophie-mutter-reunite-266646) — label account of the July 2021 premiere and its filmed performance.
