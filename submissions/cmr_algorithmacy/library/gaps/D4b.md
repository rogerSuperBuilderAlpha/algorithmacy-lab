# Gap D, round 4: kill report (D4b)

- Run: cmr-lib-2026-12. Date of all searches and reads: 2026-12-18.
- Role: independent gap-killer, confirmation round. I received the gap sentence and a list of places
  where earlier searchers were weak. I did not read `FACETS.md`.
- Independence note: I read `README.md`, the D rows and log of `GAP_LEDGER.md`, and from
  `gaps/D3b.md` the header and verdict (lines 1 to 125), search-log sections 4.1 to 4.5, the headings
  of its near misses, and sections 6 to 8. I read only the headings of `gaps/D2b.md`. I used D3b to
  avoid repeating its seeds, not to find sources. Items that D3b already holds are marked "in D3b".
  Every other item below came from my own searches. One slip: a lookup script of mine matched
  record text in other agents' saved Consensus results, which sit in the same session folder. I
  re-ran the lookups and the quotation check on my own result files only. Every item and quotation
  below is in my own files.
- Nothing here comes from model memory. Every title, author, date, DOI and quotation comes from a
  record or text retrieved this session. Section 6 holds what I could not retrieve; it does not
  count toward the verdict.
- Quotations keep the source's wording. I replaced typographic quotation marks and apostrophes with
  plain characters. Where a reference marker sat inside a quoted span, I ended the quotation before
  it and started a new one after it.
- Each quotation names one of three kinds of object: (1) a file I saved and read as text (a PDF
  text layer, a PubMed Central XML file, a page's text, or an API record); (2) a Consensus record or
  full-text passage; (3) a page read through a fetch tool that passes the page through a model and
  caps quotations at 125 characters. I label kind (3) "model-mediated". I never quote a
  search-engine summary as source text.
- Item numbers (C1 to C5, N1 to N15, U1 to U9) are local to this file.
- Conflict between instructions: the repository `CLAUDE.md` says to branch and push before
  substantive work. The brief says "Do not commit or push". I followed the brief: no branch, no
  commit, no push. I wrote this file and nothing else in the repository.

**Gap sentence tested:** "No published work takes Okhuysen and Bechky's account of coordination
(mechanisms that work by creating accountability, predictability and common understanding) or
relational coordination theory as its source, diagnoses worker strain (burnout, exhaustion,
overload) in AI-assisted knowledge work as a failure of those conditions, and derives
organizational levers from that diagnosis."

**How I split the claim.** A work fills the gap only if it has all four elements:

- (a) its source is the Okhuysen and Bechky account of coordination or relational coordination
  theory;
- (b) its setting is AI-assisted knowledge work;
- (c) it diagnoses worker strain (burnout, exhaustion, overload) as a failure of those conditions;
- (d) it derives organizational levers from that diagnosis.

---

## 1. Verdict: NARROWED

I found no work that has all four elements as the sentence words them. I searched Consensus
(14 searches, 318 forward-citation records, 4 full-text calls), Europe PMC (4 full-text queries),
Crossref (56 journal title lists from 2023-01-01, 1,392 records, plus 8 other queries), DOAJ,
OpenAIRE, CORE (4 queries), arXiv (7 queries) and the web (24 queries) on 18 December 2026.

I still call the gap narrowed, not open, because three sources that D3b does not hold each fall
short on a different single element: C1 on (c), C2 on (a), C3 on (b). For C1 the shortfall rests on
the list in parentheses alone. The table below shows where an element is met only in part.

1. **Relational coordination theory has been applied to generative-AI integration, with levers
   (C1).** Firth, Triche and Tama-Sweet (2026) name relational coordination theory as one of four
   frameworks for AI integration in a university, read the arrival of AI as exposing "low levels of
   relational coordination", tie one of its seven dimensions to "faculty resentment and anxiety",
   and recommend "Prioritize Relational Coordination". The article attributes "cognitive overload
   and burnout" to a different framework, the automation-augmentation paradox. Only the list
   "(burnout, exhaustion, overload)" in the gap sentence keeps this article out. Under D3b's wider
   use of "strain", which included reduced well-being, it would be a thin fill.
2. **Relational coordination has been named as a buffer between AI and clinician burnout, with
   interventions (C2).** Li, Masood and Singer (2026) study generative AI and health information
   technology among clinicians, find that "Resilient teams transformed stressors through" seven
   things, one of which is "relational coordination", and list interventions. Their source is
   transactional stress theory, and none of the 42 references they deposited with Crossref is by
   Gittell, Okhuysen or Bechky. Only "as its source" keeps this article out. I read the abstract
   and the reference list, not the body (U1).
3. **The full argument already exists for digital work that is not AI (C3, C4).** Dakin and
   colleagues (2025, 2026) use relational coordination inside their framework, diagnose staff
   strain in UK general practice as a relational failure brought on by digital work, and recommend
   strengthening "relational structures". The same group has since written about AI scribes with
   the technostress part of that lens (C4), without relational coordination. Only "AI-assisted"
   keeps this line of work out.

The Okhuysen and Bechky half of the sentence is untouched. Consensus holds 276 records from 2025
on that cite Okhuysen and Bechky (2009). None joins a strain word and an AI word in its title,
abstract or takeaway line (section 4.2). The one work I found that applies their three integrating
conditions to clinical technology is a University of Oslo thesis on digital boards and mobile
devices, with no AI and no strain outcome (C5).

If the lead applies the rule "no work has all four elements as worded" literally, the sentence is
open as worded. I recommend the restatement in section 3 because the sentence, read by someone who
later finds C1 or C2, claims more than the evidence supports for relational coordination.

### Coverage by element

| Item | (a) source | (b) AI-assisted knowledge work | (c) strain diagnosed as failure of the conditions | (d) organizational levers |
|---|---|---|---|---|
| C1 Firth, Triche & Tama-Sweet 2026 | part: relational coordination is one of four frameworks | yes: generative AI in a university | part: anxiety and resentment under one dimension; overload and burnout under another framework | yes |
| C2 Li, Masood & Singer 2026 | no: transactional stress theory; relational coordination is one of seven buffers | yes: generative AI and health IT, clinicians | part: burnout depends on whether teams absorb the demands | yes |
| C3a Dakin et al. 2025 | part: relational coordination concepts inside a three-strand framework | no: remote and digital work | yes | yes |
| C3b Dakin, Meier et al. 2026 | yes: one of three named theories | no | part: staff wellbeing depends on relational infrastructure | yes |
| C4 Ladds et al. 2026 | no | yes: AI scribes | part: technostress and eroded relational practice | weak: an appeal to co-design |
| C5 Hansen & Kvalheim 2026 | yes: Okhuysen and Bechky | no: digital boards, mobile devices | no | not in the abstract |

---

## 2. Counter-evidence

### C1. Firth, Triche & Tama-Sweet (2026). New; not in D3b.

- **Reference as retrieved:** Firth, D., Triche, J., & Tama-Sweet, I. (2026). Designing for
  Tension: Balancing the Pace of Trust and the Pace of Innovation in AI-Integrated Higher
  Education. *Information Systems Education Journal*, 24(6), 75-88.
  https://doi.org/10.62273/MONF8056. Crossref lists it as a journal article with 23 references.
- **Tier:** journal article, labelled "Invited Article" in a special issue. The journal's front
  matter calls it "a double-blind peer-reviewed academic journal". The file does not say whether
  this invited piece was reviewed.
- **Read depth:** part. Object: the publisher's PDF (17 pages), saved and converted to text. I read
  the abstract, sections 3.2 to 3.4, Table 1, section 5 and section 6, and scanned the rest by
  keyword. The text holds no mention of Okhuysen or Bechky.
- **Fills:** (a) part, (b) yes, (c) part, (d) yes.
- **Quotations** (kind 1; page numbers are the journal's):
  - Abstract, p. 75: the university's framework "can be mapped to four robust organizational
    frameworks (i.e., organizational ambidexterity, relational coordination theory, the
    automation-augmentation paradox, and psychological safety)".
  - Section 3.2, p. 79: "While ambidexterity provides the structure, relational coordination theory
    (RCT) provides the social mechanism for successful AI integration."
  - Section 3.2.1, p. 79: "In many institutions, the introduction of AI has exposed fragmented and
    poorly coordinated relationships across functional groups, reflecting low levels of relational
    coordination (Gittell, 2002; Gittell, 2011)."
  - Table 1, p. 79, row "Timely Communication", column "Outcomes": "Prevents the buildup of faculty
    resentment and anxiety."
  - Section 3.3, p. 80, on the automation-augmentation paradox: "overemphasizing augmentation
    without sufficient automation can lead to cognitive overload and burnout for faculty who are
    forced to manage increasingly complex student-AI, faculty-AI, and administration-AI workflows."
  - Section 5.2 "Prioritize Relational Coordination", p. 85: "Invest in human architecture before
    technical architecture. Use the seven dimensions of RCT to build trust between IT, faculty,
    students, and administration."
- **Why it does not close the gap:** the article's object is the pace of AI policy, not worker
  strain. Strain appears in one table cell (anxiety, resentment) and one sentence (overload,
  burnout), and the sentence belongs to a different framework.

### C2. Li, Masood & Singer (2026). New; not in D3b.

- **Reference as retrieved:** Li, L. Z., Masood, A., & Singer, S. J. (2026). From technostress to
  team resilience: Artificial intelligence, health information technology, and clinician burnout.
  *SSM - Qualitative Research in Health*, 10, 100902.
  https://doi.org/10.1016/j.ssmqr.2026.100902. Crossref: issued 2026-12; CC BY 4.0 on the version
  of record from 2026-11-07; 42 references deposited. Consensus record:
  https://consensus.app/papers/details/w:f7507edb-8f7e-43bc-b49b-28ac6c9e67b6/?utm_source=claude_desktop
  (institutions given there: National University of Singapore, Stanford University, University of
  California, San Francisco).
- **Tier:** peer-reviewed journal.
- **Read depth:** abstract only, plus the deposited reference list. Objects: the DOAJ API record
  (id 995aebf9074643b48f479e0a9c852cae) and the Crossref record. ScienceDirect refused the fetch
  tool (HTTP 403) and Consensus holds no text for the article, so the body is unread.
- **Fills:** (a) no, (b) yes, (c) part, (d) yes.
- **Quotations** (kind 1, abstract in the DOAJ record):
  - "We advance a multilevel social determinants perspective: AI- and HIT-related distress is
    shaped not only by tool design or individual coping, but also by organizational and
    institutional resources that determine whether clinical teams can absorb technological
    demands."
  - Clinicians' "accounts supported transactional stress theory while showing how appraisal and
    coping were socially organized."
  - "AI introduced additional concerns about verifying generated outputs, accountability, and
    clinical discretion."
  - "Resilient teams transformed stressors through resource slack, participatory implementation,
    collective digital efficacy, relational coordination, psychological safety and voice, boundary
    protection, and moral agency."
  - "Interventions included protected time, participatory governance, local champions, leader
    commitment to contextualized training, boundary norms, and targeted digital-infrastructure
    support."
  - "Technostress should be understood as a health systems and implementation problem: AI and HIT
    can worsen or reduce healthcare workforce burnout depending on whether environments equip teams
    to adapt."
- **Reference list (Crossref record, 42 entries):** no entry by Gittell, Okhuysen or Bechky and no
  title with "relational coordination". The list holds the technostress literature (Ayyagari 2011;
  Ragu-Nathan 2008; five Tarafdar entries), Lazarus 1984, Alliger 2015 on team resilience, Nembhard
  2006, and Singer 2013 and 2015.
- **Why it does not close the gap:** relational coordination is a named finding, not the source
  theory. The body may say more than the abstract; it needs a hand-read (U1).

### C3. Dakin et al. (2025) and Dakin, Meier et al. (2026). New; not in D3b.

- **References as retrieved:**
  - (C3a) Dakin, F. H., Hemmings, N., Kalin, A., Moore, L., Ladds, E., Payne, R., Rosen, R., Byng,
    R., Wherton, J., Wieringa, S., & Greenhalgh, T. (2025). Technostress, technosuffering, and
    relational strain: a multi-method qualitative study of how remote and digital work affects
    staff in UK general practice. *British Journal of General Practice*, 75(752), e211-e221.
    https://doi.org/10.3399/BJGP.2024.0322. PMID 39778944; PMC11849694. Consensus record:
    https://consensus.app/papers/details/w:7bd48f4a-7acc-4f84-ad8a-94929695b541/?utm_source=claude_desktop
  - (C3b) Dakin, F. H., Meier, N., Ladds, E., Wieringa, S., Wherton, J., Rybczynska-Bunt, S.,
    Kalin, A., Moore, L., & Greenhalgh, T. (2026). Teamwork and relational infrastructure: a
    qualitative study of modern UK general practice. *British Journal of General Practice*,
    76(767), e464-e478. https://doi.org/10.3399/BJGP.2025.0603. PMID 41628984; PMC13531584.
    Consensus record:
    https://consensus.app/papers/details/w:b6df00a3-b0b7-4593-8f5f-274a18754a9d/?utm_source=claude_desktop
- **Tier:** peer-reviewed journal (both; CC BY 4.0).
- **Read depth:** full text saved for both (PubMed Central XML through NCBI E-utilities). I read
  the abstracts and the passages on theory, relational strain and recommendations, and searched
  both texts for AI terms. Neither discusses AI: C3a mentions only automated processes; C3b lists
  "remote access, changes to practice software, remote consultations, the NHS app".
- **Fills:** C3a (a) part, (c) yes, (d) yes; C3b (a) yes, (c) part, (d) yes. Neither fills (b).
- **Quotations** (kind 1):
  - C3a, Method, "Data management, analysis, and developing a theoretical framework": "We
    ultimately selected and combined three strands of theoretical work that fit our emerging
    analysis: technostress," [reference markers] "organisational suffering, and the relational
    workplace; incorporating concepts from relational coordination" [reference markers] and
    psychological safety.
  - C3a, Introduction: the authors use the relational workplace "to explore the strain that this
    suffering places on team relations, with adverse effects on mutual accountability and support."
  - C3a, Results, "Relational support and relational strain": "Technostress and workplace suffering
    driven by the introduction of digitalised work processes had a powerful impact on staff
    relationships and their ability to coordinate and communicate effectively."
  - C3a, Abstract, Conclusion: "To embed the benefits of digitalisation, we must first improve
    practice teams' readiness for change, which includes strengthening practices' relational
    structures that provide support during periods of adaptation."
  - C3b, Introduction: "To define relational infrastructure, we draw specifically on three
    theoretical perspectives from the organisation studies literature: Gittell's relational
    coordination theory, Edmondson's psychological safety," [reference markers] and Bartel and
    Rockmann's attentional infrastructures.
  - C3b, Abstract, Results: "Practices in which such relations were valued and nurtured (that is,
    those with a strong relational infrastructure) appeared to have stronger team identities,
    better coordination of work tasks, and higher overall staff wellbeing than those in which team
    relations were not actively nurtured."
  - C3b, "Defining the theoretical framework": "Relational coordination has, to our knowledge, not
    yet been applied to the study of UK general practice teamwork beyond our own work."
- **Why it matters:** this group already runs the argument "relational coordination lens, staff
  strain, relational levers" for digital work. The step from digital work to AI is short, and the
  group has begun to take it (C4).

### C4. Ladds, Barry, Dixon & Dakin (2026). New; not in D3b.

- **Reference as retrieved:** Ladds, E., Barry, E., Dixon, S., & Dakin, F. H. (2026). Ambient
  scribes in general practice - help or hindrance? *British Journal of General Practice*, 76(769),
  376-379. https://doi.org/10.3399/BJGP.2026.0097. PMID 42532861; PMC13531519.
- **Tier:** journal analysis article; "Freely submitted; externally peer reviewed" (Provenance
  note).
- **Read depth:** full text (PubMed Central XML), read whole.
- **Fills:** (b) yes, (c) part, (d) weak. Not (a): the article uses technostress and relational
  care, and does not name relational coordination theory.
- **Quotations** (kind 1):
  - "The 'system' argument": "When this becomes overwhelming for staff, they suffer 'technostress'
    and a sense of diminished wellbeing."
  - Same section: "AI scribes risk exacerbating this pressure by diverting attention from
    relational interactions to ensuring the system has not misunderstood, omitted, or over-recorded
    information."
  - Same section: "AI scribes are at risk of functioning less as a liberating innovation and more
    as another layer of technological demand that exacerbates fatigue and inequities, undermines
    autonomy, and subtly reshapes what it means to do clinical work."
  - Conclusion: "we worry that commercial interests will drive diminished relational care and
    professional values, imparting pressures on the wellbeing of individual practitioners and
    teams."

### C5. Hansen & Kvalheim (2026). New; not in D3b.

- **Reference as retrieved:** Hansen, M. M., & Kvalheim, I. H. (2026-05-15). Lettvektsteknologi på
  sengepost. En komparativ kvalitativ casestudie om hvordan lettvektsteknologi påvirker
  integrerende betingelser for koordinering i sykepleieres arbeid på sengepost. University of Oslo;
  NVA (Nasjonalt vitenarkiv). Consensus record:
  https://consensus.app/papers/details/w:95d2583e-3996-4c9f-9f09-3e686dd90003/?utm_source=claude_desktop
- **Tier:** thesis (the Consensus record gives the institution and repository, not the degree).
- **Read depth:** abstract only (kind 2). A Consensus full-text query for strain and AI terms in
  Norwegian returned "no matching passages".
- **Fills:** (a) yes, for Okhuysen and Bechky. Not (b): the technology is digital boards and mobile
  devices. Not (c).
- **Quotations** (kind 2, abstract):
  - "funnene er tolket i lys av Okhuysen og Bechky (2009) sitt rammeverk for integrerende
    betingelser for koordinering, med fokus på ansvarlighet, forutsigbarhet og felles forståelse."
  - "Funnene viser også at lettvektsteknologi kan skape nye former for koordineringsarbeid knyttet
    til oppdatering og fortolkning av informasjon."
- **Why it matters:** it shows that the three integrating conditions are already in use as a lens
  on workplace technology, and that the lens finds new coordination work. It stops short of AI and
  of strain.

---

## 3. Restatement

No published work takes Okhuysen and Bechky's integrating conditions (accountability,
predictability, common understanding) as its source for a diagnosis of burnout, exhaustion or
overload in AI-assisted knowledge work, and the two works that bring relational coordination to
generative-AI integration (Firth, Triche and Tama-Sweet 2026) or to AI-related clinician burnout
(Li, Masood and Singer 2026) use it as one framework among four or one buffer among seven and do
not make strain the outcome that a failure of the coordination conditions explains.

---

## 4. Search log

All searches ran on 2026-12-18. "On target" means a record with all four elements.

### 4.1 Consensus search (14 searches)

I set a first year on most searches because the brief asks about work on generative and agentic AI.
No result carried a sign-up, upgrade or usage message.

| # | Query | Year from | n | On target | Notable records |
|---|---|---|---|---|---|
| S1 | relational coordination theory generative AI knowledge workers burnout exhaustion shared goals shared knowledge mutual respect | 2023 | 30 | 0 | C3b; N8; N9; N13 (Reif, Patel, Fang); Hall et al. (in D3b) |
| S2 | integrating conditions accountability predictability common understanding coordination artificial intelligence worker overload burnout | 2023 | 30 | 0 | N13 (Bienefeld, Fang); Klonek & Parker (in D3b) |
| S3 | ambient AI scribe or clinical decision support and relational coordination among care team: clinician burnout | none | 30 | 0 | N12 (Zhou) |
| S4 | relational coordination buffers technostress from AI and health information technology among clinicians; team resilience | 2024 | 25 | 0 | C2, C3a, C3b; Olive et al. (in D3b) |
| S5 | coordination theory applied to agentic AI and multi-agent workflows in organizations: human worker overload, exhaustion, accountability gaps, loss of common understanding | 2024 | 40 | 0 | N10; N13 (Niederberger, Alderson, Ciftci) |
| S6 | relational coordination as buffer or moderator between AI adoption and employee burnout, technostress or job strain | 2023 | 40 | 0 | C3a; N13 (Fang) |
| S7 | Okhuysen and Bechky coordination mechanisms generative AI knowledge work accountability predictability common understanding employee well-being | 2023 | 40 | 0 | C5 |
| S8 | workslop AI-generated work burdens coworkers: coordination theory, accountability and shared understanding, employee strain | 2025 | 30 | 0 | N7; N8 |
| S9 | relational coordination and digital technology implementation in healthcare teams: nurse or physician burnout, exhaustion, workload; artificial intelligence | 2022 | 40 | 0 | C3a; N12 (Kyratsis, Zhou) |
| S10 | coordination failure as cause of AI fatigue or AI-related burnout in knowledge work: organizational design remedies roles routines boundary objects | 2024 | 40 | 0 | N10; N13 (Niederberger, Fang) |
| S11 | relational coordination challenged in digitally-enhanced environments: AI agents impact human-to-human relationships (information systems conference paper) | 2024 | 25 | 0 | N6; N8; N9 |
| S12 | Healthcare Management and Human Well-Being in a Turbulent Era symposium Brewster Gittell Parker Gifford Avgar Singer | none | 8 | 0 | N15 |
| S13 | Academy of Management proceedings 2026 relational coordination artificial intelligence employee well-being burnout (journal preference: Academy of Management Proceedings) | 2025 | 40 | 0 | N14 (Bonasa); N8 |
| S14 | relational coordination theory large language models human-AI teaming expectations disclosure collaborators pilot study | 2023 | 25 | 0 | Hall et al. only |

### 4.2 Consensus forward citations (2 passes, 318 records)

| Pass | Seeds | Filter | Records | Screen | On target |
|---|---|---|---|---|---|
| F1 | Hall et al. 2026 (`w:12a357de-7e24-465b-86a9-3a67beb46320`), C3a, Olive et al. 2026 (`w:6ca23caf-f8ad-4f7c-a837-e7f6e0eb5e50`), C3b, C2 | none; newest first | 42 (complete, one page) | read every title; opened the relevant records | 0. Found C4, N1, N11 |
| F2 | Okhuysen & Bechky 2009, DOI 10.5465/19416520903047533 | 2025 on; newest first | 276 (complete: pages of 100, 100, 76) | pattern screen of title, abstract and takeaway for a strain word and an AI word; then read the 11 strain-only and 43 AI-only titles | 0 with both words. Found N4, N5 and three N13 items (Reif, Rana, Müller); C5 and N11 appear again |

D3b reports that D2b and D3b together screened the Okhuysen and Bechky citations from 2023 on and
the citations to twelve relational coordination sources. F2 repeats the 2025-on part independently.
I did not repeat the twelve-seed pass; F1 covers five newer seeds instead.

### 4.3 Consensus full text (4 calls, and one that failed)

| Target | Query | Result |
|---|---|---|
| C2 by DOI | relational coordination, accountability for AI output, buffer against technostress | no passages |
| C2 by id | whole text | "open access, but Consensus holds no text for it" |
| C3a, C3b, Olive et al. 2026 | relational coordination theory used to explain staff stress, burnout, overload or wellbeing from digital tools | 8 passages each for C3a and C3b; none for Olive et al. |
| C5 | workload, stress, strain, burnout, extra work; artificial intelligence (in Norwegian) | no matching passages |

One further call failed because I passed a truncated id.

### 4.4 Europe PMC, DOAJ, OpenAIRE, CORE

| Source | Query | n | On target |
|---|---|---|---|
| Europe PMC e1 | `"relational coordination" AND ("artificial intelligence" OR "generative AI" OR "large language model" OR "ambient scribe" OR "ChatGPT" OR "machine learning") AND (burnout OR exhaustion OR overload OR "well-being" OR wellbeing) AND PUB_YEAR:[2023 TO 2027]` | 63 | 0 |
| Europe PMC e2 | `Okhuysen AND Bechky AND ("artificial intelligence" OR "generative AI" OR "large language model" OR "algorithm") AND (burnout OR exhaustion OR overload OR strain OR "well-being") AND PUB_YEAR:[2022 TO 2027]` | 1 | 0 (Schmutz et al. 2023, off target) |
| Europe PMC e3 | `"relational coordination" AND ("ambient" OR "AI scribe" OR "clinical decision support" OR "generative" OR "large language model" OR "chatbot" OR "AI-assisted" OR "AI tools") AND (burnout OR "emotional exhaustion") AND PUB_YEAR:[2022 TO 2027]` | 28 | 0 |
| Europe PMC e4 | `"accountability" AND "predictability" AND "common understanding" AND ("artificial intelligence" OR "generative AI" OR "AI") AND (burnout OR exhaustion OR overload OR strain) AND PUB_YEAR:[2022 TO 2027]` | 8 | 0 |
| DOAJ articles | `"relational coordination" AND ("artificial intelligence" OR "generative AI" OR "AI")` | 2 | 0 (C2 is one of the two) |
| OpenAIRE publications | keywords `"relational coordination" "artificial intelligence"`, accepted from 2023-01-01 | 13 | 0 (Hall et al.; N14 Bonasa, Phiri) |
| CORE k1 | `"relational coordination" AND ("artificial intelligence" OR "generative AI") AND (burnout OR exhaustion OR overload) AND yearPublished>=2023` | 1 | 0 (Olive et al., in D3b) |
| CORE k2 | `"relational coordination" AND ("artificial intelligence" OR "generative AI" OR "ChatGPT" OR "large language model") AND yearPublished>=2023` | 5 | 0 |
| CORE k3 | Okhuysen AND Bechky AND AI terms AND strain terms | 0 | 0 |
| CORE k4 | "integrating conditions" AND coordination AND AI terms | 0 | 0 |

### 4.5 Crossref

Crossref's bibliographic query is fuzzy, so I used it for title lists, lookups and preprint scans.

| Query | Scope | n | On target |
|---|---|---|---|
| Journal scan, health: `relational coordination` and `artificial intelligence burnout team coordination`, from 2023-01-01, up to 100 rows per query | 18 journals: Health Care Management Review; Medical Care Research and Review; Health Services Research; BMC Health Services Research; JAMIA; JAMIA Open; Social Science & Medicine; SSM - Qualitative Research in Health; Journal of Interprofessional Care; Journal of Nursing Management; International Journal of Nursing Studies; BMJ Quality & Safety; Journal of General Internal Medicine; Journal of Healthcare Management; Frontiers in Health Services; British Journal of General Practice; Journal of Health Organization and Management; Health Policy | 816 unique records; 26 flagged | 0. Three queries hit the 100-row cap (BMC Health Services Research 203, JAMIA 107, Journal of Nursing Management 119) |
| Journal scan, management: `relational coordination` and `coordination generative artificial intelligence burnout overload exhaustion`, same limits | 38 journals, among them Business Horizons; Organizational Dynamics; Journal of Organization Design; MIT Sloan Management Review; California Management Review; Academy of Management Perspectives, Discoveries, Journal and Review; MIS Quarterly Executive; Human Relations; Organization Science; Organization Studies; Information and Organization; Computer Supported Cooperative Work; Production and Operations Management; New Technology, Work and Employment | 576 unique records; 6 flagged | 0. Four of 76 calls failed (Harvard Business Review, both queries; Technological Forecasting and Social Change, one; Technovation, one) |
| Author query `Gittell`, from 2024-01-01 | all types | 11 (9 by J. H. Gittell) | 0. No title names AI; see N15 |
| c1 `relational coordination artificial intelligence` | all types | 60 shown | 0 |
| c2 `relational coordination generative AI burnout well-being` | all types | 40 shown | 0 |
| p1 `coordination failure burnout generative AI knowledge work accountability` | preprints from 2024 | 40 shown | 0 |
| p2 `relational coordination AI employees well-being burnout` | preprints from 2024 | 40 shown | 0 |
| p3 `coordination theory AI agents workers overload exhaustion organizational design` | preprints from 2024 | 40 shown | 0 |
| t1, t2: title of C2 | all types; preprints | 8 shown each | no preprint of C2 found |

The flag in the journal scans was: "relational coordination", Gittell, Okhuysen or Bechky anywhere
in title or abstract; or an AI word in the title together with a coordination word and a strain
word in title or abstract. I read the 32 flagged titles and opened four abstracts: two are in N12
and one in N13; the fourth (Pagnozzi, Renkema & Antonelli 2026, on chatbots and help-seeking) is
off target.

### 4.6 arXiv (7 queries)

| Query | n | On target |
|---|---|---|
| `all:"relational coordination"` | 26 | 0 |
| `all:Okhuysen OR all:"integrating conditions"` | 1,506 | noise (mathematics and physics); replaced by the next two |
| `all:Okhuysen` | 0 | 0 |
| `all:"integrating conditions" AND all:coordination` | 57 | 0 |
| `all:coordination AND all:burnout AND (all:"generative AI" OR all:LLM OR all:"AI agents" OR all:"artificial intelligence")` | 2 | 0 |
| `abs:coordination AND (abs:overload OR abs:exhaustion OR abs:burnout OR abs:strain) AND (abs:"knowledge work" OR abs:"knowledge workers") AND (abs:AI OR abs:LLM OR abs:agents)` | 1 | 0 |
| `all:"common understanding" AND all:accountability AND all:predictability` | 1 | 0 |

### 4.7 OpenAlex and Semantic Scholar (tried once, as the brief asked)

- OpenAlex: the lookup of Okhuysen & Bechky (2009) worked (W4229671734; cited_by_count 1357). The
  `cites:` filter returned HTTP 429, "Insufficient budget". I did not retry and did not request a
  key, because a key needs an email address.
- Semantic Scholar: the DOI lookup returned 404 and the search returned 429. Not retried.

### 4.8 Web search (24 queries)

No query returned a work with all four elements. The queries, in order:

1. Relational Coordination Roundtable 2026 program abstracts artificial intelligence well-being
   relational coordination
2. "relational coordination" "artificial intelligence" burnout OR exhaustion OR overload workers
   theory levers
3. site:heller.brandeis.edu relational-coordination roundtable program "artificial intelligence" OR
   "AI" abstract "relational coordination" well-being motivation
4. "relational coordination" "generative AI" OR "agentic AI" burnout OR "well-being" OR "wellbeing"
   Gittell 2026
5. "From technostress to team resilience" "artificial intelligence, health information technology,
   and clinician burnout" Li Masood Singer
6. "accountability, predictability, and common understanding" "AI" burnout OR overload OR
   exhaustion OR "workload" coordination Okhuysen Bechky 2025 OR 2026
7. "relational coordination" AI burnout site:hbr.org OR site:cmr.berkeley.edu OR
   site:sloanreview.mit.edu OR site:forbes.com OR site:fastcompany.com
8. dissertation OR thesis "relational coordination" "artificial intelligence" OR "generative AI"
   burnout OR "emotional exhaustion" OR "technostress" 2025 2026
9. site:cmr.berkeley.edu "coordination" burnout OR exhaustion OR overload AI "accountability" OR
   "common understanding" OR "relational coordination" OR "Okhuysen" OR "Gittell"
10. "relational coordination" "ambient AI" OR "AI scribe" OR "ambient scribe" OR "clinical decision
    support" team burnout Gittell framework implementation
11. site:cmr.berkeley.edu 2026 "The Burnout Tax on AI Productivity Gains" OR "The Coasean Fragility
    of Agentic Productivity" OR "Blind Overseers"
12. "coordination" "generative AI" burnout "accountability" "predictability" "shared understanding"
    coordination failure not workload organizational levers managers 2026 article
13. Danish, Norwegian and Swedish: "relationel koordinering" OR "relasjonell koordinering" OR
    "relationell koordinering" with AI terms and strain terms (found N2)
14. Spanish, Portuguese and French: "coordinación relacional" OR "coordenação relacional" OR
    "coordination relationnelle" with AI terms and burnout terms
15. German: "relationale Koordination" with "künstliche Intelligenz" OR "KI" and strain terms
16. "relational coordination" "AI integration" "intrinsic motivation" moderator autonomy competence
    relatedness "affective well-being" conceptual paper
17. "Embracing Paradox" "Relational Coordination" "Human-AI Collaboration" "Rural Health Centers"
18. "relational coordination" "relational infrastructure" AI adoption "AI leadership" "AI
    governance" 392 organizations study
19. hbr.org 2026 "How AI Erodes Teamwork" OR "Team Dynamics Weaken When Employees Turn to AI
    Instead of Colleagues" coordination trust burnout
20. Gittell "relational coordination" "artificial intelligence" OR "AI" article OR chapter OR
    working paper 2025 OR 2026 workers well-being "relational" technology adoption
21. ACIS 2025 proceedings "relational coordination" "AI agents" paper title authors
    aisel.aisnet.org acis2025
22. Chinese: "关系协调" 生成式人工智能 知识型员工 职业倦怠 协调 "共同理解" OR "relational coordination"
23. Japanese: "関係的調整" OR "リレーショナル・コーディネーション" 生成AI バーンアウト OR 疲弊 知識労働
24. "relational coordination" "generative AI" faculty OR "knowledge workers" burnout OR overload
    "shared goals" "mutual respect" 2026

Queries 22 and 23 returned no Chinese-language or Japanese-language scholarly source. The search
tool is US-only, so those two queries test little.

### 4.9 Pages and files fetched

- Saved and read as text: PubMed Central XML for C3a, C3b, C4 and N1 (NCBI E-utilities `efetch`);
  the Magma article page and abstract page for N2 (robots.txt allows); the ISEDJ PDF for C1
  (isedj.org serves no robots.txt); a TU Delft master's thesis PDF that two web searches returned
  (Klenk, "Enacting Large Language Models at Work", defended 30 January 2026; robots.txt allows;
  no "relational coordination", "Gittell" or "burnout" in the text; off target); the BI Norwegian
  Business School page for the 2026 Relational Coordination Roundtable (16th Annual Roundtable,
  "Leadership for Systems Change", Oslo, 12 to 14 November 2026; no programme or abstracts on the
  page); two practitioner pages (healthforce.ucsf.edu, ie.edu; off target).
- Read through the fetch tool (model-mediated): the Stanford GSB listing for C2 (title, authors and
  journal confirmed; no working paper); three CMR Insights pages (N3).
- Robots.txt files read: bi.no, cmr.berkeley.edu, hbr.org, mitsloan.mit.edu, odc.aom.org,
  rcanalytic.com, isedj.org (404), repository.tudelft.nl, proquest.com, search.ndltd.org,
  diva-portal.org, nva.sikt.no.

### 4.10 Failed or blocked

| Target | Result | What I did |
|---|---|---|
| heller.brandeis.edu (Relational Coordination Collaborative, roundtable programmes) | HTTP 403 to curl, including robots.txt, and to the fetch tool | treated as a bot wall; did not use an archive copy or a browser; see U2 |
| sciencedirect.com (C2) | HTTP 403 to the fetch tool | abstract from DOAJ; see U1 |
| api.elsevier.com (C2) | HTTP 429 to an unauthenticated request | not retried; no key used |
| aisel.aisnet.org (ACIS 2025 paper) | HTTP 403 to curl and to the fetch tool | see U3 |
| Europe PMC `fullTextXML` | HTTP 503 twice | used NCBI `efetch` instead |
| oatd.org; dart-europe.org | HTTP 403 (challenge page) | not queried |
| search.ndltd.org | robots.txt disallows `/search` and `/?` | not queried |
| hbr.org | robots.txt disallows the Anthropic crawlers; paywall | no page fetched; see U4 |
| mitsloan.mit.edu, sloanreview.mit.edu | the brief rules out automated fetches of MIT Sloan Management Review | no page fetched |
| Scholar Gateway | the brief says it denies access | not tried |

---

## 5. Near misses

Each entry gives the object read and the elements it has.

- **N1. Mache, Klimaschewski, Bernburg, Groneberg & Harth (2026).** Healthcare Professionals'
  Perspectives on Agentic Artificial Intelligence in Clinical Work: A Qualitative Study.
  *Healthcare*, 14(20), 3386. https://doi.org/10.3390/healthcare14203386. PMID 42940431;
  PMC13704506. Peer-reviewed journal. Full text saved (kind 1); abstract and keyword passages read.
  25 interviews with physicians and nurses in Germany about anticipated agentic AI. Has (b), part
  of (c) and (d). Not (a): section 1.1 says "The Job Demands–Resources (JD-R) model provided the
  primary theoretical framework for examining occupational well-being." It reaches two of the three
  integrating conditions by another route. Section 3.5: "participants described accountability as
  remaining with healthcare professionals despite increasing AI autonomy." Section 3.6, a nurse
  (P13): "So, yeah, maybe it's just a different kind of overload." Its reference list cites Olive,
  Gastaldi and Appio (2026) on relational coordination once.
- **N2. Egeland & Schei (2026).** Kunstig intelligens og samhandling: Sterkere individuelt, men
  svakere sammen? *Magma*, 29(1), 98-106. https://doi.org/10.23865/magma.v29.1523. Peer-reviewed
  section ("Fagfellevurderte artikler"); Norwegian. Article page saved (kind 1); abstract, table
  and keyword passages read. 39 interviews in four knowledge-intensive organizations. Has (b) and
  (d). Not (a): the frame is self-determination theory; the text names neither Gittell nor
  relational coordination. Not (c): the outcomes are isolation and weaker collaboration, not
  burnout. English abstract: "The result is often faster individual outputs but weaker
  relationships and poorer coordination when complex challenges demand collective intelligence."
  and "The solution lies in establishing new collaboration rituals and clear guidelines that
  safeguard both efficiency and human relationships." Table row on consequences: "Kan svekke det
  relasjonelle limet og koordinering samt føre til isolasjon og dårligere samhandling."
- **N3. CMR Insights, the target venue (three pages; model-mediated; not checked against page
  source).** None cites Okhuysen and Bechky or builds on relational coordination theory, according
  to the fetch tool's reading.
  - Nishimura, H., Jolles, D., Lordan, G., & Canavan, F. (2 October 2026). Why AI Training Is
    Driving Adoption but Not Sustainable Productivity.
    https://cmr.berkeley.edu/2026/10/why-ai-training-is-driving-adoption-but-not-sustainable-productivity/
    The page links AI to "additional review, coordination, and decision-making work" that "can
    expand workload and lead to overload or burnout", and gives levers. It has (b), (d) and an
    untheorized form of (c). Not (a).
  - Shah, P., Kull, T. J., & Finkenstadt, D. J. (25 September 2025). The Silo Effect in the AI Age.
    https://cmr.berkeley.edu/2025/09/the-silo-effect-in-the-ai-age/ A coordination diagnosis with
    AI as the lever; lists Gittell's "Paradox of Coordination and Control" (California Management
    Review, 2000) among related articles; no strain terms. Not (c).
  - Mann, H. (26 January 2026). AI Productivity Blind Spot.
    https://cmr.berkeley.edu/2026/01/ai-productivity-blind-spot/ Jevons paradox, technostress and
    automation bias; no coordination theory.
- **N4. Asgari et al. (2026).** When Copilot Joins the Crew: AI Adoption and Team Performance. SSRN.
  https://doi.org/10.2139/ssrn.7679979. Preprint; cites Okhuysen and Bechky (pass F2). Abstract
  only (kind 2):
  https://consensus.app/papers/details/w:6ab85d0f-7cb5-43a4-b3ef-f3c7b64309c5/?utm_source=claude_desktop
  "We argue that individual AI adoption can disrupt coordination by changing members' customary
  activities, on which colleagues rely to anticipate one another's contributions." Has (b) and a
  predictability argument. Not (c): the outcome is team output.
- **N5. Manohar (2026).** Synergizing Leadership and Well-Being: A Qualitative Study of Adaptive
  Mechanisms for Sustainable Growth. SSRN. https://doi.org/10.2139/ssrn.6651718. Preprint; cites
  Okhuysen and Bechky (pass F2). Abstract only (kind 2):
  https://consensus.app/papers/details/w:e3ab0039-c0ec-42ab-b5a4-abf27a28fe18/?utm_source=claude_desktop
  Themes include "uncertainty-driven cognitive load as the primary well-being stressor;
  psychological safety erosion under blame and unpredictability". Has part of (a), part of (c) and
  (d). Not (b): the abstract does not mention AI. Müller et al. (2025), a systematic review of
  managerial burnout in the *German Journal of Human Resource Management*
  (https://doi.org/10.1177/23970022251315650), also cites Okhuysen and Bechky without AI.
- **N6. Priharsari & Bosua (2025).** The Dilemmas of Human-AI Teams: An Integrative Literature
  Review. ACIS 2025 Proceedings. Conference paper. Abstract only (kind 2):
  https://consensus.app/papers/details/w:4f23619b-6f1b-4ee3-8a26-e766da348935/?utm_source=claude_desktop
  "This research provides a foundational understanding of how an IM's agentic nature alters
  relational coordination." ("IM" is the authors' term for an intelligent team member.) Has part
  of (a) and (b). Not (c) or (d): the abstract names four dilemmas, one of which involves "a
  human's limited cognitive load".
- **N7. Kozuka (2026).** When AI Supervises and is Supervised: The Algorithmic Sandwich Model of
  Work. *Academy of Management Proceedings*. https://doi.org/10.5465/amproc.2026.17571abstract.
  Conference abstract (kind 2):
  https://consensus.app/papers/details/w:babec3f8-8376-47c9-b43d-71c62210ffa2/?utm_source=claude_desktop
  Verification burden and accountability for generative AI output, "in which outcomes diverge
  constructively through role conflict and cognitive exhaustion." Has (b), (c) in another theory's
  terms, and (d). Not (a): self-determination theory and configuration theory.
- **N8. Lu (2026).** When AI makes coworkers less necessary: relational dependence and the new
  people-management challenge in knowledge work. *Social Science and Management*.
  https://doi.org/10.61784/ssm3101. Abstract only (kind 2):
  https://consensus.app/papers/details/w:1db3dfaa-7e84-4eeb-86e9-b89e425079ed/?utm_source=claude_desktop
  Conceptual; has (b) and (d). Not (a) or (c): no relational coordination theory and no strain
  outcome in the abstract.
- **N9. Shehu & Tatarinov (2026).** Internal Knowledge Flows: The Transformative Role of AI Agents.
  *Academy of Management Proceedings* (poster). https://doi.org/10.5465/amproc.2026.20042poster.
  Abstract (kind 2):
  https://consensus.app/papers/details/w:e8a6af6f-f0ea-4e7c-98d8-089102a2273c/?utm_source=claude_desktop
  "These shifts surface tensions around trust, accountability, and role clarity as responsibility
  can drift in AI-mediated workflows." Boundary-spanning theory; no strain outcome.
- **N10. Zheng, Hong et al. (2025).** The agentic shift: Making human-AI coordination work by
  addressing two critical junctures. *Business Horizons*.
  https://doi.org/10.1016/j.bushor.2025.12.001. Abstract only (kind 2):
  https://consensus.app/papers/details/w:1dfb5283-4dfe-4b5f-961d-cf649cf87740/?utm_source=claude_desktop
  "we identify five coordination breakpoints that trace back to two critical junctures", with a
  playbook of interventions. A coordination diagnosis with levers in a practitioner journal. Not
  (a) on the abstract, and not (c).
- **N11. Pompei et al. (2026).** More AI, better coordination? Comparing AI incorporation and
  institutionalized project management practices in project work. *International Journal of
  Project Management*. https://doi.org/10.1016/j.ijproman.2026.102934. Cites Okhuysen and Bechky
  (pass F2). Abstract only (kind 2):
  https://consensus.app/papers/details/w:2c8101cd-c517-4302-af96-904a0b10cdec/?utm_source=claude_desktop
  "The findings suggest that greater artificial intelligence incorporation should not be treated as
  evidence of better coordination." No strain outcome.
- **N12. Health-care items that join AI, teams and burnout without relational coordination.**
  Kyratsis (2026), *Frontiers in Digital Health*, https://doi.org/10.3389/fdgth.2026.1777607
  (kind 2:
  https://consensus.app/papers/details/w:9aa84405-9259-4cab-94ff-23fc0aae0adc/?utm_source=claude_desktop):
  "Effects like burnout, resistance, and workflow disruption are often framed as implementation
  failures rather than systematic outcomes of how work is reorganized." Jalilian, Lukac & Lane-Fall
  (2025), Enhancing Structured Team Communication in Acute Care Settings with Ambient AI Scribes,
  *JAMIA*, https://doi.org/10.1093/jamia/ocaf166 (Crossref abstract): AI scribes for handoffs and
  rounds, with clinician well-being as a hoped-for benefit. Jia et al. (2026), *Journal of Nursing
  Management*, https://doi.org/10.1155/jonm/8980490 (Crossref abstract): grounded theory of
  nurse-generative-AI value co-creation. Zhou, Ng et al. (2026), *Journal of Healthcare Leadership*,
  https://doi.org/10.2147/jhl.s622179 (kind 2:
  https://consensus.app/papers/details/w:98cce0dd-e464-49ff-ab62-d36618c24518/?utm_source=claude_desktop):
  ambient scribes through Leavitt's Diamond.
- **N13. Coordination and AI without strain, or strain and AI without the coordination source**
  (kind 2, abstracts or takeaway lines): Reif et al. (2026), *Academy of Management Review*,
  https://doi.org/10.5465/amr.2024.0538 (cites Okhuysen and Bechky; team satisfaction, not strain);
  Niederberger & Pandey (2026), https://doi.org/10.5465/amproc.2026.19570abstract (coordination
  costs); Patel & Dey (2026), https://doi.org/10.1177/02663821261429686; Alderson & Woods (2026),
  https://doi.org/10.1002/aaai.70083 (joint activity); Bienefeld, Keller & Grote (2025),
  https://doi.org/10.2196/50852 (sociotechnical framework COMPASS); Ciftci (2026),
  https://doi.org/10.3233/faia260561 (cognitive load theory and self-determination theory); Rana
  (2026), NVA thesis on generative AI and coordination mechanisms in agile teams (cites Okhuysen
  and Bechky; no strain); Fang, Han & Ma (2026), https://doi.org/10.3389/fpsyg.2026.1922281
  (systematic review of AI and burnout; abstract only, so I do not know whether it uses a
  coordination source); Tafvelin, Forsgren & Stenling (2026), *Journal of Applied Behavioral
  Science*, https://doi.org/10.1177/00218863261488834 (Crossref abstract, kind 1; AI in the leader
  role, with role overload, through work design theory and conservation of resources theory).
- **N14. Relational coordination as a term inside a general framework.** Bonasa (2026),
  Human-Centred Well-Being as Strategic Capital: The 4A Framework for Sustainable Performance in
  the Age of Artificial Intelligence, https://doi.org/10.47191/ijmei/v12i7.06 (OpenAIRE record,
  kind 1): "The framework explains how well-being creates value through five mechanisms: cognitive
  quality, relational coordination, adaptive capacity, responsible innovation, and reduced
  human-friction costs." The causal arrow runs from well-being to coordination, the reverse of the
  gap. Phiri (2026), *Strategic HR Review*, https://doi.org/10.1108/shr-03-2026-0021 (OpenAIRE
  record, kind 1): a leadership framework that "reconceptualises leadership as a behavioural
  capability comprising intrapersonal regulation, interpersonal attunement, relational coordination
  and adaptive sensemaking." No strain diagnosis in either abstract.
- **N15. Gittell's own recent record.** Crossref lists nine works by J. H. Gittell from 2024 on.
  None has AI in its title. The closest is the Academy of Management 2026 symposium "Healthcare
  Management and Human Well-Being in a Turbulent Era" (Brewster, Gittell, Parker, Gifford, Avgar,
  Burns, Singer), https://doi.org/10.5465/amproc.2026.13226symposium. Its abstract (kind 2:
  https://consensus.app/papers/details/w:eaad08a5-980b-40a5-82c7-e648bae7289a/?utm_source=claude_desktop)
  names the workforce, systems and payment, and does not mention AI. S. J. Singer, a co-author of
  C2, is on the panel.

Seen again and already in D3b: Hall, Gardner & Wright (2026); Olive, Gastaldi & Appio (2026);
Grisold et al. (2025); Klonek & Parker (2025).

---

## 6. Unverified leads

Everything in this section is UNVERIFIED and does not count toward the verdict.

- **U1. Body of Li, Masood & Singer (C2). UNVERIFIED beyond the abstract.** The article is CC BY on
  ScienceDirect (PII S2667321526002064). A hand-read should settle whether the body treats
  relational coordination as theory or only as a theme. It is the item most likely to move the
  verdict.
- **U2. Relational Coordination Roundtable abstracts, 2024 to 2026. UNVERIFIED; known only from
  search-engine summaries of pages on heller.brandeis.edu, which refused every request.** The
  summaries name: a 2024 paper by Trivedi and Ladzekpo, "Exploring Relational Coordination
  Expectations When Teaming Up with Someone Using AI", and a 2024 track "Technology, AI and
  Workplace Relationships"; 2025 papers "Embracing Paradox: Building Relational Coordination into
  Human-AI Collaboration in Rural Health Centers" and "Interrogating with AI: Exploring the Usage
  of and Auditing of Large Language Models in Relational Coordination Research"; 2025 sessions
  "Relational Coordination for Well-Being and Resilience in Times of Crisis" and "Relational
  Coordination as a Facilitator and Outcome of Technology Adoption"; a February 2025 "RC Cafe",
  "Coordinating Ecosystems in the Age of AI - What is the Role of Relationships?"; and a 2026 study
  of whether relational coordination gives organizations the relational infrastructure to adopt
  AI. D3b's lead on relational coordination as a moderator of AI's effect on well-being belongs
  here too. Web queries 16 to 18 and 20 found no published form of any of them. This is the main
  unverified risk to the relational coordination half of the gap.
- **U3. An ACIS 2025 paper on the AIS eLibrary (`viewcontent.cgi?article=1261&context=acis2025`).
  UNVERIFIED.** A search summary says it discusses relational coordination and the effect of AI
  agents on human-to-human relationships. It may be N6; I could not confirm that.
- **U4. Harvard Business Review items. UNVERIFIED; search summaries only.** October 2026 pieces on
  AI and weakening teamwork, and mid-2026 pieces on "workslop".
- **U5. Three CMR Insights titles that the ledger names. UNVERIFIED.** "The Burnout Tax on AI
  Productivity Gains", "Blind Overseers: AI and the Erosion of Judgment" and "The Coasean Fragility
  of Agentic Productivity". Web query 11 did not locate them.
- **U6. Shaik (2025), "The Burnout Society 2.0: Managing Employee Energy in an Always-On Digital
  World", CMR Insights. UNVERIFIED.** Seen only in the reference list that the fetch tool reported
  for the Nishimura et al. page.
- **U7. Vendor and consultancy pieces. UNVERIFIED; search summaries only.** Upwork Research
  Institute, "From Tools to Teammates: Navigating the New Human-AI Relationship"
  (https://upwork.com/research/navigating-human-ai-relationships), which a summary says links AI
  burnout to weakened connection; FTI Consulting, "Don't Wait for the Fallout: Building
  Human-Centred AI Collaboration"
  (https://www.fticonsulting.com/insights/articles/dont-wait-fallout-building-human-centred-ai-collaboration).
- **U8. An MIT Institute for Work and Employment Research page on redesigning work for AI.
  UNVERIFIED.** A search summary mentions strategies for "reducing overload, burnout, and
  turnover". Not fetched.
- **U9. Hermann, Puntoni & Morewedge (2025), "GenAI and the psychology of work", *Trends in
  Cognitive Sciences*, 29(9), 802-813. UNVERIFIED beyond the entry in N2's reference list.** N2
  describes it as a conceptual paper built on self-determination theory.

Candidates for `BROWSER_LIST.md` (for the lead; I did not edit that file): U1, U2, U3, U4, and the
CMR Insights pages in N3 and U5.

---

## 7. Limits

- **One day, one searcher.** All searches ran on 18 December 2026.
- **Read depth.** I read C2, C5 and most near misses as abstracts. I read C1 in part. Only C3a,
  C3b, C4, N1 and N2 rest on saved full text, and I read those by abstract and keyword passage,
  not line by line, except C4.
- **The Relational Coordination Collaborative site is unread.** Brandeis refused every automated
  request. I treated the refusal as a bot wall and did not go around it. Roundtable abstracts are
  where a relational coordination study of AI and well-being would appear first (U2).
- **Forward citations cover what Consensus holds.** Pass F2 screens titles, abstracts and takeaway
  lines by pattern. A work that names strain only in its body would pass unseen. OpenAlex and
  Semantic Scholar were unavailable for a second count.
- **Crossref journal scans are title-and-abstract scans** of at most 100 records per query, ranked
  by a fuzzy match. Three health queries hit the cap. Four management calls failed, including both
  for Harvard Business Review.
- **Practitioner venues.** I read three CMR Insights pages through the fetch tool. The site's
  robots.txt blocks named AI crawlers, among them ClaudeBot and anthropic-ai, and allows other
  agents outside `/pdf/`. I did not fetch those pages with curl under a generic client name, and I
  deleted, unread, one page I had downloaded before reading the file in full. I cannot see which
  client name the fetch tool sends, so the lead should judge whether those three reads stand. They
  are model-mediated either way, and a hand-read is the safe course. I fetched no Harvard Business
  Review or MIT Sloan Management Review page.
- **Theses.** OATD and DART-Europe returned challenge pages, and NDLTD disallows search. Thesis
  coverage came through CORE, OpenAIRE, Consensus (which indexes NVA, Lund, KIT, Cologne and
  Arizona repository records) and web query 8.
- **Languages.** I searched in English, the Scandinavian languages, Spanish, Portuguese, French,
  German, Chinese and Japanese. The Chinese and Japanese queries ran on a US-only search tool and
  returned English-language pages. I did not search CNKI, CiNii or KCI.
- **Consensus filters.** I set a first year on 12 of 14 searches and a journal preference on one.

---

## 8. Objects read (sha256)

Saved in the session scratchpad, outside the repository. No PDF or text layer is in the repository.

| Object | sha256 |
|---|---|
| PMC11849694.xml (C3a) | eabd614a98c178dd1e172c24cb49dab8c4ae26869683618b5f2df61cda262ac7 |
| PMC13531584.xml (C3b) | 44354b15d4777ffce4c434c48fb64792857e7b90613b75067f924ece1668a62e |
| PMC13531519.xml (C4) | c2a1c4a1140020a3a0fb367ee2c014f81f61d15759e1ca375bb773d5c291dddd |
| PMC13704506.xml (N1) | 0d061bddc23fa9037ca2d9952759c53578a8cb77c9e5199615d2b16f53ecb258 |
| ISEDJv24n6p75.pdf (C1) | cdca6677ff88e73d67dd37a5b075ffe87de643b5cebd3f8ae5bc77892b27d18d |
| DOAJ API response holding the C2 record | 4b4c6dcc9097027c44f76c022200bbfbb3c073bc2081eacc02203e75cfba51db |
| Crossref record for C2 | a0aaa0931ba41e8a51047e593f89426b1fca8bce04d9efe0794a29cd164ef72b |
| Magma abstract page (N2) | 990aaa3747b56908defecbe58fa2be1210a9c6db6102f373e4db534fee56b02d |
| Magma article page (N2) | 9288bb51a2152d57eb9b219de5d97f402bb8d64b3433587e0336153a76dfeeb6 |
| TU Delft thesis PDF (off target) | 0f019d0ba03e2c32aacef811f53c39e9768da243dcf765bc8765a263f4c958ef |

Consensus records and passages (C5, N4 to N15, and the passages for C3a and C3b) are held in the
session's saved tool results, not as separate files.

---

## Checks run

- **Quotations.** I checked 43 quoted sentences against the saved objects by exact match after
  normalizing whitespace and typographic quotation marks: 43 of 43 match. I then checked 25 short
  quoted fragments and section labels the same way: 25 of 25 match. Both checks used my own result
  files only. Together they cover every quotation in sections 1, 2 and 5 from objects of kinds 1
  and 2. The two short quotations in N3 come from the fetch tool and were not checked against page
  source.
- **Locators.** For C3a, C3b, C4 and N1, I took section names from the nearest preceding title
  element in the XML. For C1, I took page numbers from the page footers in the PDF text.
- **References.** I checked the bibliographic details of C3a, C3b, C4 and N1 against the XML front
  matter, C1 against Crossref and the PDF, and C2 against Crossref and DOAJ.
- **Reference-list check for C2.** I searched the 42 deposited references for Gittell, Okhuysen,
  Bechky and "relational coord": 0 matches.
- **Forward-citation count.** Pass F2 returned pages of 100, 100 and 76 records; the pattern screen
  read 276 records.
- **Repository.** I wrote this file only. I made no branch, commit or push.
