# RS_NOVELTY_SEARCH — run_2026_12r, facet RS

Agent-drafted (RS drafter, Opus 5.5, 4 Dec 2026). The author has not reviewed it and none of the text is his. Nothing
here enters the manuscript; the lead checks each item against its source first.

## The claim tested

DRAFT_v6 L99-101 [NEEDS] note, as the cards supported it on 2-3 Dec: no work found "tests the comparison error by
error against the dated words of named firms and states, or asks which of five goods each gives the person on the
receiving end." Split for searching into:

- **C1** prior work that tests AI distribution (tools, AI-literacy and skilling programmes) against literacy's history
  error by error;
- **C2** prior work that asks which of tool / competence / control / record / recourse AI programmes give the person an
  AI system acts on;
- **C3** (side claims the drafts lean on) prior work that applies republican domination to the deployer and the people
  its system acts on, and prior work that asks AI to carry the burden instead of the user.

## Databases, dates, queries, hits

All on 4 Dec 2026 unless stated. "Read" means titles read for every hit and abstracts or full text opened as stated.
The scout's three Consensus searches (SCOUT.log lines 138-142) are included as rows S1-S3; this drafter did not rerun
them.

| # | Database | Query (exact) | Hits | What was opened |
|---|---|---|---|---|
| S1 | Consensus (scout) | "AI literacy compared to the history of mass literacy campaigns: lessons and design errors for AI education" (page_size 30) | 30 | titles (scout) |
| S2 | Scholar Gateway (scout) | same, natural language | ACCESS_DENIED | — |
| S3 | Consensus (scout) | "corporate AI literacy initiatives critique power accountability affected persons recourse rather than skills" (20) | 20 | titles (scout); led to Balán, Shapiro, Domínguez, Pi |
| S4 | Consensus (scout) | "republican non-domination artificial intelligence corporations arbitrary power business ethics" (20) | 20 | titles (scout); led to Maas 2022, Maas 2025, Lazar 2024 |
| 1 | Scholar Gateway | "Has prior research compared the distribution of artificial intelligence tools and AI literacy programmes by firms and governments with the history of mass literacy campaigns, identifying historical design errors and testing whether they recur?" (topN 20) | ACCESS_DENIED | one try, per brief |
| 2 | Consensus | "AI literacy history of literacy lessons from print literacy campaigns repeating errors" (page_size 50) | 50 | 50 titles; abstracts of Ginsberg & Zhao 2025, Krichevsky 2026, Jeon et al. 2025, Knaus 2025; Knaus full text |
| 3 | Consensus | "corporate AI skilling programs give tool and training but not control, record or recourse to people affected by AI decisions" (30) | 30 | 30 titles; first-line abstracts |
| 4 | Consensus | "historical analogy literacy sponsorship Brandt generative AI corporations sponsors of literacy" (30) | 30 | 30 titles; abstracts of Nichols et al. 2024, Rapanta et al. 2025, Fuller 2022 |
| 5 | Consensus | "deployer duties to persons affected by AI agents: action logs, receipts, access to records, contestation, business ethics" (30) | 30 | 30 titles; first-line abstracts |
| 6 | Consensus | "AI literacy responsibilization shifts burden onto users instead of designers and deployers" (30) | 30 | 30 titles; abstracts of Paljor et al. 2026, Ivic et al. 2026 |
| 7 | OpenAlex | /works?search= for "AI literacy history of literacy campaigns errors"; "literacy sponsors artificial intelligence corporations"; "AI skilling programme critique affected persons recourse" | HTTP 429 | BLOCKED (3 retries each) |
| 8 | OpenAlex | filter=title_and_abstract.search: `"AI literacy" history "literacy campaign"`; `"AI literacy" "sponsors of literacy"`; `"AI literacy" corporate skilling critique`; `"AI literacy" (recourse OR contestation OR redress) affected`; later `"AI literacy" "literacy campaign"`; `"AI literacy" skilling corporate critique` | HTTP 429 | BLOCKED (two sittings, backoff); OpenAlex DOI lookups worked all day |
| 9 | Crossref | query.bibliographic: "AI literacy history of literacy campaigns errors"; "literacy sponsors artificial intelligence corporations"; "AI skilling programme critique affected persons recourse" | 2,987,988; 1,662,795; 1,042,817 | top 10 titles each; nothing relevant (bag-of-words) |
| 10 | Crossref | query.title, from 2019: "AI literacy history"; "literacy campaigns artificial intelligence"; "sponsors of literacy artificial intelligence"; "AI skilling"; "AI literacy critique" | 736,458; 589,722; 583,307; 412,853; 534,187 | top 15 titles each; one unopened lead (see below) |
| 11 | Semantic Scholar | /paper/search: "AI literacy history of literacy campaigns"; "corporate AI skilling critique"; "AI literacy affected persons recourse contestation"; "literacy sponsorship generative AI corporations" | HTTP 429 | BLOCKED (3 tries each) |
| 12 | arXiv API | abs:"AI literacy" AND abs:history AND abs:campaign / AND abs:corporate / AND abs:recourse / AND abs:domination / AND abs:"print" | 0; 2; 0; 10; 0 | all titles; only Lund & Teel 2026 relevant (carded) |
| 13 | arXiv API | au:Nama AND abs:literacy | 1 | the agentic-debt paper only |
| 14 | Web search (discovery only) | `"AI literacy" history of literacy campaigns lessons errors corporations "literacy sponsors" 2026` (extended); `AI skilling programmes Microsoft Google OpenAI critique affected people "record" "recourse" business ethics paper` | 9; 10 | result list read; no scholarly work on point |

Not searched (no access from this agent): ACM Digital Library, Google Scholar, Scopus, Web of Science, PhilPapers,
ERIC. Earlier runs (2-3 Dec) covered ERIC and DOAJ, per the DRAFT_v6 L99-100 note.

## The closest works, opened this run

Each was opened in full or in part (basis given). Nothing is listed that was not opened.

| Work (card) | Basis | What it does | What it does not do |
|---|---|---|---|
| Balán 2026, Frontiers in Education (`balan2026skills`) | full text | Critical discourse analysis of 15 Microsoft skilling texts: skills-first framing, product-tied curriculum, "digital credentialism", one analogy to colonial education's production of clerks (pp. 6-9) | One firm only; no literacy history as errors; the subject is the learner, not the person an AI system acts on; no control, record or recourse (whole text searched) |
| Knaus 2025, Zeitschrift für Bildungsforschung (`knaus2025why`) | pp. 473-477, 483 | Sets AI beside print literacy "genealogically"; says AI-literacy concepts reduce the subject to a tool user (p. 473) | Reads the history as a success (the school as the venue for literacy, p. 483), so draws the opposite lesson; no firms, programmes or affected person |
| Domínguez Figaredo & Stoyanovich 2023, Big Data & Society (`dominguez2023responsible`) | pp. 1-6, 10-11 | "Stakeholder-first" AI literacy, including individuals affected by AI; lists recourse as a responsible-AI principle (Murad 2022, p. 4) | Remedy is more teaching of the affected person; no firms tested; history only as the definition of literacy (p. 2) |
| Maas 2022, AI & Society (`maas2022machine`) | full text | Neo-republican domination of "end-users" by developers and deploying "users", bank-loan case; remedies: external audit, contestability (pp. 1495-1499) | No literacy, no programmes; treats a second bank as lowering domination (p. 1497) |
| Pi et al. 2026, FAccT (`pi2026push`) | arXiv main text pp. 1-15 | 43 contestation cases; deployers deny responsibility, restrict contestation by contract, withhold evidence; remedies partial (pp. 8-13) | No literacy or programmes; no five-goods frame |
| Lazar 2024, MIT Press chapter (`lazar2024automatic`) | preprint pp. 1-2, 11-16 | Procedural legitimacy: understanding and contestation for those subject to governing AI; participation insufficient while the deployer decides (pp. 14, 16) | No literacy or programmes |
| Maas 2025, AIES abstract (`maas2025making`) | full text | Explainability necessary but not sufficient; regulation gives "participation teeth" (p. 33) | No literacy or programmes |
| Shapiro, Souto-Otero & Watermeyer 2026 (`shapiro2026metacognitive`) | abstract only | Critique of skills-gap AI literacy; collective, metacognitive literacy | Full text BLOCKED; on the abstract no history and no five goods |
| Ivic, Ratzan & Parker 2026, Nature Human Behaviour (`ivic2026building`) | abstract only | "Health-literate AI": the system, not the user, carries the interpretive burden | Full text BLOCKED; health only; on the abstract no history and no firms |
| Already in the library, re-found by this search | as carded | Kalantzis & Cope 2024; Lund & Teel 2026; Nama 2026a (full text, arXiv AAM) and 2026b (abstract); Oleart & Flores Moleón 2026; Paljor et al. 2026; Li 2026 (RC, this run) | see their cards; none tests the error list or the five goods |

Unopened leads, UNVERIFIED (titles only; not evidence of anything): "Limitations of AI Skilling Programs in India: A
Critical Analysis" (Journal of Informatics Education and Research, 2024, DOI 10.52783/jier.v4i2.1173; no abstract in
Crossref); agent-receipt preprints seen in query 5 (Figuera 2026 "Notarized Agents", arXiv 2606.04193; Zhang 2026
"Right to History", arXiv 2602.20214), which bear on the §7 receipt duty and belong to facet RC.

## Verdict: the claim narrows

- **C1 survives, narrowed.** In the sources searched (Consensus, Crossref, arXiv, web search; Scholar Gateway denied;
  OpenAlex search and Semantic Scholar search rate-limited) I found no work that tests AI distribution against
  literacy's history error by error, or against the dated words of several named firms and states. But the bare
  comparison is not new: Knaus (2025) sets AI literacy beside print literacy's history (drawing the opposite lesson),
  Balán (2026) likens Microsoft's African skilling to colonial education, and the cards already held (Proctor and
  Rish; Kamperman and Graff; MLA Task Force; Kalantzis and Cope) make the comparison in general terms. The claim
  that survives is the method: a list of errors, each condemned at the time, tested one by one against named voices.
- **C2 survives, narrowed.** I found no work that sorts what AI programmes give the affected person into tool,
  competence, control, record and recourse. Its parts are not new: Domínguez Figaredo and Stoyanovich (2023) centre
  AI literacy on people affected by AI and name recourse; Balán (2026) shows one programme gives a product-tied
  competence and credentials; Pi et al. (2026) show deployers withhold the evidence a challenge needs; Nama (2026a,
  2026b) put the cost on the people agents act for. The five-way sort applied to the voices is what is unclaimed.
- **C3 does not hold as novelty.** Applying republican domination to a deployer and the people its system acts on is
  in Maas (2022), with the same bank case and contestability and audit as remedies; asking design to carry the burden
  instead of the user is in Nama (2026b, abstract) and Ivic et al. (2026, abstract). The paper can use these, not
  claim them.
- What would kill C1 or C2: a work in the databases this agent could not reach (ACM DL, Google Scholar, Scopus, Web
  of Science, PhilPapers), or the unread full texts of Shapiro et al. 2026, Ivic et al. 2026 and Nama 2026b. The
  verdict is dated 4 Dec 2026 and limited to the sources listed.
