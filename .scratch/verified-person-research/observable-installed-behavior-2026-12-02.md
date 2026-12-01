# Live citation checks for the installed skill, 2026-12-02

Codex explicitly loaded the installation at `~/.agents/skills/verified-person-research` from commit
`d5096a3698c05e18a0d77f28a9b10a1aa5bd1949`. Its `SKILL.md` matched the repository copy
(SHA-256 `a80c9a7bc200b70be15ed7b0f47b16a45be7bc07e347b76dfaf0d90a00199d90`).

| Mode | Test case | Distinct sources cited | Citation check |
|---|---|---:|---|
| Quick | Katie Bouman’s contribution to the M87 image | 6 | All five claims supported at the stated confidence |
| Standard | Moderator’s introduction and question for Radia Perlman | 10 | Technical credit supported, present employment qualified |
| Deep | Tim Berners-Lee’s career from CERN through Solid | 20 | Chronology and shared credit supported, stale role excluded |

The same session opened the cited pages, produced the reports and checked the claims against
specific passages. Counts are distinct cited documents within each run. Two pages repeating a
speaker’s account can establish what the speaker said without independently confirming its content.
These are evidence summaries of the completed runs. No new research was run to prepare this record.

## Quick — Katie Bouman

The case tested whether a brief could identify Bouman’s personal contribution while crediting the
Event Horizon Telescope collaboration with the image. Caltech’s profile tied her name to the
project and her computational imaging work before the substantive research began.

| Claim | Evidence checked and qualification retained |
|---|---|
| Current research | Caltech lists Bouman as a professor and describes her research as computational imaging. The report attributed the present role to her employer. [Faculty profile](https://www.cms.caltech.edu/people/klbouman) |
| Doctoral work | MIT’s event entry names Bouman, dates the thesis defense to August 4, 2017 and lists both seeing around corners and imaging black holes. The claim concerns the defense listing. [MIT CSAIL notice](https://www.csail.mit.edu/event/thesis-defense-extreme-imaging-physical-model-inversion-seeing-around-corners-and-imaging) |
| Individual contribution | TIME identifies Bouman as one of the researchers who developed and tested image reconstruction methods. Caltech’s report of her talk describes her computational imaging work and records her account of the collaboration. [TIME interview](https://time.com/5568063/katie-bouman-first-image-black-hole/) · [Caltech talk report](https://www.caltech.edu/about/news/how-take-picture-black-hole) |
| Team achievement | NSF records the collaboration’s April 10, 2019 unveiling of the M87 black hole image. TIME’s contemporaneous report also credits the team. [NSF announcement record](https://www.nsf.gov/news/media-toolkits/event-horizon-telescope) · [TIME interview](https://time.com/5568063/katie-bouman-first-image-black-hole/) |
| Imaging procedure | Bouman described four teams working separately before comparing reconstructions. The report attributed this description to her testimony. [Written testimony, p. 3](https://www.congress.gov/116/meeting/house/109466/witnesses/HHRG-116-SY00-Wstate-BoumanK-20190516.pdf#page=3) |

Four other retrieval attempts supplied no evidence. MIT’s repository returned HTTP 429, PBS and
Science News returned HTTP 403, and the DOI link was blocked by robots rules.

## Standard — Radia Perlman

The moderator brief explained the purpose of spanning tree and proposed asking what its longevity
taught Perlman about compatibility. The underlying distinction matters for a speaker introduction:
the 1985 paper bears her name, whereas the 2011 base specification credits five authors.

| Claim | Evidence checked and qualification retained |
|---|---|
| Career path | The National Inventors Hall of Fame records mathematics degrees at MIT in 1973 and 1976, work at BBN, and her 1980 move to DEC to work on DECnet routing. The spanning-tree paper lists DEC as her affiliation. [Inventors Hall of Fame profile](https://www.invent.org/inductees/radia-perlman) · [1985 paper](https://prl.khoury.northeastern.edu/img/p-sigcomm-1985.pdf) |
| Spanning-tree design | Perlman’s paper describes bridges selecting a loop-free subset of the network. The Internet Hall of Fame credits her with the design. MIT’s Lemelson profile explains how redundant links can provide backup paths. [Original paper](https://prl.khoury.northeastern.edu/img/p-sigcomm-1985.pdf) · [Internet Hall of Fame](https://www.internethalloffame.org/inductee/radia-perlman/) · [MIT Lemelson](https://lemelson.mit.edu/resources/radia-perlman) |
| Expectations and later tradeoff | Perlman recalled expecting spanning tree to be temporary. RFC 5556 separately documents the bandwidth constraint of forwarding over a subset of links. RFC 6325 lists Perlman among five authors in July 2011. The proposed question treated the expectation as her recollection. [Inventors Hall of Fame](https://www.invent.org/inductees/radia-perlman) · [TRILL problem statement](https://www.rfc-editor.org/rfc/rfc5556) · [TRILL base specification](https://www.rfc-editor.org/rfc/rfc6325) |
| Research and speaking theme | Her 1988 thesis examines routing when participating nodes malfunction or behave maliciously. Her Virginia Tech lecture asks how reliable systems can be built from unreliable components. The recurring theme was labelled an interpretation. [MIT thesis](https://publications.csail.mit.edu/lcs/pubs/pdf/MIT-LCS-TR-429.pdf) · [Virginia Tech lecture](https://website.cs.vt.edu/research/Seminars/Radia_Perlman.html) |
| Recognition | MIT records the IEEE Eric E. Sumner Award for routing and bridging contributions. The linked IEEE recipients page blocked access, so the report attributed the award information to MIT. [MIT award notice](https://math.mit.edu/wim/2022/12/01/mother-of-internet-radia-perlman-73-sm-76-phd-88-receives-ieee-eric-e-sumner-award/) |
| Current title | Texas A&M’s 2023–24 cohort listing and a Virginia Tech speaker record identify her as a Dell Fellow. Neither established December 2026 employment. The introduction used her documented work. [Texas A&M profile](https://hias.tamu.edu/fellow/radia-perlman/) · [Virginia Tech speaker record](https://website.cs.vt.edu/research/Seminars/Radia_Perlman.html) |

## Deep — Tim Berners-Lee

The sequential career history traced a professional problem at CERN through the original Web,
standards coordination and Solid. The report checked individual bylines, co-authored records,
institutional actions and current-role wording separately.

| Period | Evidence checked and qualification retained |
|---|---|
| 1980–1989 | Berners-Lee described his 1980 CERN contract, linked-note program and 1984 return in testimony. His March 1989 proposal documents the problem of information loss. A later five-author paper explains why independently developed projects needed to be linkable. [Testimony](https://dig.csail.mit.edu/2007/03/01-ushouse-future-of-the-web.pdf) · [Original proposal](https://www.w3.org/2002/Talks/01-sweb/proposal) · [1994 paper](https://www.w3.org/People/Berners-Lee/1994/08-CACM-p76-berners-lee.pdf) |
| 1990–1991 | Berners-Lee and Robert Cailliau signed the November 1990 proposal. CERN and the Internet Hall of Fame credit Berners-Lee with writing the first browser and server. His August 6, 1991 post describes working software and invites collaborators. [Joint proposal](https://www.w3.org/Proposal.html) · [CERN chronology](https://web30.web.cern.ch/web-history.html) · [Internet Hall of Fame](https://www.internethalloffame.org/inductee/tim-berners-lee/) · [Original announcement](https://www.w3.org/People/Berners-Lee/1991/08/art-6484.txt) |
| 1993–1994 | CERN records its April 30, 1993 public-domain release. W3C dates its founding by Berners-Lee at MIT, in collaboration with CERN, to October 1994. He explained his rationale for royalty-free participation in an interview. [CERN chronology](https://web30.web.cern.ch/web-history.html) · [W3C history](https://www.w3.org/about/history/) · [MIT interview](https://infinite.mit.edu/video/timothy-j-berners-lee/) |
| 1995–1996 | HTML 2.0 lists Berners-Lee and Dan Connolly in November 1995. HTTP/1.0 lists Berners-Lee, Roy Fielding and Henrik Frystyk in May 1996. The credit is specific to those documents. [HTML 2.0 record](https://www.rfc-editor.org/info/rfc1866/) · [HTTP/1.0 record](https://www.rfc-editor.org/info/rfc1945/) |
| 2006–2017 | His Linked Data note recommends identifiers that people can look up over HTTP. ACM’s April 4, 2017 announcement names him as the recipient of the 2016 Turing Award. The report distinguished the award year from the announcement date. [Linked Data note](https://www.w3.org/DesignIssues/LinkedData) · [ACM announcement](https://awards.acm.org/binaries/content/assets/press-releases/2017/april/turing-award-2016.pdf) |
| 2018 onward | Berners-Lee named John Bruce as Inrupt co-founder and described user control of data as an aim for Solid. Contemporary reporting places both in the startup. A W3C charter records community specification work. The report left practical adoption open. [Berners-Lee’s announcement](https://www.inrupt.com/blog/one-small-step-for-the-web) · [Fast Company reporting](https://www.fastcompany.com/90243936/exclusive-tim-berners-lee-tells-us-his-radical-new-plan-to-upend-the-world-wide-web?partner=rss) · [W3C charter](https://www.w3.org/2024/09/linked-web-storage-wg-charter) |
| 2024 onward | Inrupt lists him as CTO and co-founder. W3C lists him as emeritus director. Its biography also uses present tense for a Web Foundation role, but the foundation’s September 27, 2024 letter records its board’s decision to wind down at month-end. The report excluded the active foundation role. Oxford’s research project records his book in September 2025. [Inrupt leadership](https://www.inrupt.com/about) · [W3C biography](https://www.w3.org/People/Berners-Lee/) · [Web Foundation letter](https://webfoundation.org/docs/2024/09/Public_letter_WWWF.pdf) · [Oxford project notice](https://ewada.ox.ac.uk/news/2025-09-10-book) |

## Scope of the result

Each run returned its result in chat and used public professional material. No personal report
was saved. The pass applies to live retrieval and claim-to-citation support for these specific
prompts. The recheck was performed in the same session. Automatic skill selection, the 30 trigger
cases, delegated Deep execution, cross-host behavior and future source availability remain outside
this evidence. Word counts and full-suite evaluation scores were not measured in these runs.
