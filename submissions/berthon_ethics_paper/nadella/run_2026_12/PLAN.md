# Research run 2026-12: distributing algorithmacy, distributing literacy

*Written by the lead (Claude, Opus 5.5) on 2 Dec 2026, on Roger's instruction of the same day. None of it is
his wording.*

## 1. What the run is for

Roger has widened the thesis. The paper is now about how AI tooling, and the competence to use it, is being
**distributed**: the claim is that we are making the same mistakes in distributing algorithmacy that institutions
made in distributing literacy. Nadella is the lead case. Beside him the paper sets other contemporary voices: the
heads of the other model firms and chip suppliers, the skilling programmes those firms run, and the states and
multilaterals that have adopted AI-literacy policy. DRAFT_v3's object, Microsoft's agent trust architecture, becomes
one section: the case of who holds the controls once the tooling arrives.

The run has three jobs:

1. **Carry the new object.** Get primary, dated texts in which these voices say who should receive AI, on what
   terms, with what competence, and who keeps control, and get the programmes and policies that act on those words.
2. **Strengthen the literacy side.** Card the historiography and episodes of literacy's distribution that the
   library does not yet hold (sponsorship, the literacy myth, campaign evaluations, colonial and mission literacy).
3. **Meet the panel.** Close the gaps the eight-reviewer panel found (`manuscript/reviews/2026-11-20/SYNTHESIS.md`):
   the EU AI Act, Microsoft's Services Agreement §14(s)(ix)(1), BEQ positioning (Martin 2019 and kin), novelty risk,
   and the sources the panel listed to read in full (§5 item 9).

## 2. Research questions

- **RQ1 (voices).** What do Nadella and the other voices say, in their own dated words, about who gets AI tooling,
  through whom, at what price, with what training, and who keeps control of the medium, the record and the risk?
- **RQ2 (programmes and policy).** What do the skilling programmes and AI-literacy policies actually provide, to
  whom, measured how, and with what reported results?
- **RQ3 (history).** Which episodes and works in literacy's distribution show each of the fourteen errors, or a
  correction, and what did contemporaries or later evaluations say of them?
- **RQ4 (evidence).** Who is in fact adopting AI, by country, income, language, gender and occupation, and does
  training change who benefits?
- **RQ5 (the case against).** Where does the analogy fail? Where did a sponsor-led or market-led distribution of
  literacy succeed? Who has already made this argument?

## 3. The frame the cards are tagged against

Five families (DRAFT_v3 §3): **F1** who gets in; **F2** what competence is given; **F3** who holds the medium and
the record; **F4** who bears the burden; **F5** how success is claimed.

Fourteen errors (DRAFT_v3 §3, numbered as there): **E1** the gate; **E2** the self-justifying gate; **E3** the
accommodated veto; **E4** withheld competence; **E5** selective provision by usefulness; **E6** literacy taught for
docility; **E7** custody of the medium; **E8** record over the voice; **E9** capture by intermediaries; **E10**
restriction by reader class; **E11** notice the person cannot answer; **E12** blame and stigma; **E13** the oversold
promise; **E14** mismeasured progress.

## 4. Card tags

`structure_sections` takes one or more of: `F1`–`F5`, `E1`–`E14`, `new-error` (a failure outside the fourteen),
`correction` (a design that moved the work onto the artifact or onto a party owed to the weaker side), `voice`
(a contemporary voice's own statement), `programme` (a skilling or literacy programme), `diffusion` (adoption
evidence), `law`, `method` (how to judge a design by its history, or analogy), `novelty` (prior work making this
argument), `counter` (evidence against the paper's claim). Separate with semicolons. `tools/precheck.py` enforces
this list.

## 5. Common rules

Every agent reads `../run_2026_11/PLAN.md` §7 and §8 first and follows them, with these changes:

- Read `run_2026_11` as `run_2026_12` in every path: staging cards go to `run_2026_12/cards/`, logs and facet
  reports to `run_2026_12/facets/`, downloads to `~/iit-playground/berthon_ethics_local/run_2026_12/<facet>/<citekey>/`.
- `structure_sections` uses the tags in §4 above, not the run_2026_11 list.
- Critical notes end with `Bearing: supports | narrows | contests | new error | correction`, naming the tags.
  For a `voice` or `programme` card, add one line: `Gives the person on the receiving end: tool / competence /
  control / record / recourse`, each yes, no or partial, with a locator.
- Self-interested sources (a firm on its own programme, a government on its own policy) are carded as what they
  are. Open Critical notes with "Interested source; corroborate" and name the independent card that corroborates
  each figure, or write "no corroboration found". Anthropic-authored sources keep their run_2026_11 rule.
- Speeches, interviews and podcasts: quote only from a transcript you saved (the publisher's own, or a
  captioned-video transcript you saved); give a timestamp or paragraph locator; say which.
- Before carding, grep `../../literature/CARD_INDEX.md`, `../../literature/references.bib` and
  `../run_2026_11/cards/` for the key, the DOI and the title. A work already carded gets no new card; log it as
  `CARDED <existing key>` and say in the facet report what it already carries.
- Every agent works with the browser off: no Claude in Chrome, no browser automation. The lead fetches blocked
  library items later.

**The four guards (from Roger's CLAUDE.md), repeated in every brief:** (1) nothing from model memory: every claim
comes from a source you opened this run; (2) every quotation carries a locator; (3) every unverified item is
labelled as such; (4) nothing you write enters the manuscript. The lead checks each item by hand against its source
first, and no agent writes a sentence for the paper.

## 6. Stages

| Stage | Who | Output |
|---|---|---|
| S scout | 1 Fable agent | `scout/SOURCES.tsv`, `scout/DISK_INVENTORY.tsv`, `scout/SCOUT.log.md` |
| D draft | 6 Fable agents, one per facet (§7), cap 10 cards each | cards, `facets/<facet>.log.md`, `facets/<facet>.md` |
| P precheck | lead, script | `verify/PRECHECK_ALL.tsv` |
| V verify | 2 Fable agents; V-1 takes V1, P1, H1, V-2 takes V2, S1, D1 | `verify/VERIFY_V-1.md`, `verify/VERIFY_V-2.md` |
| R Fable read | Fable agents, about 14 cards each | `verify/FABLE_READ_<n>.md`; `verified` set |
| Y synthesis | 1 Fable agent | `synthesis/VOICES_MAP.md`, `EVIDENCE_MAP.md`, `COUNTER_EVIDENCE.md`, `GAP_REPORT.md`, `CONFLICTS_FOR_LEAD.md`, `LIBRARY_LIST.md` |
| J adjudication | 1 Fable agent | `synthesis/ADJUDICATION.md` |
| C index | 1 Fable agent | `../../literature/cards/run_2026_12/`, rebuilt index, `INDEX_DELTA.md` |
| W writing | lead, by hand | `CALLS_RULED.md`, ARGUMENT v5, STRUCTURE v6, `manuscript/DRAFT_v4.md`, `manuscript/V4_CHANGES.md` |

## 7. Facets

| Facet | Scope | Leads to check (unverified until a record resolves) |
|---|---|---|
| **V1** Nadella and Microsoft | Nadella's statements on how AI should spread (2023–26): shareholder letters, Build and Ignite keynotes, Davos, interviews; Microsoft Elevate; Microsoft AI Economy Institute and AI-diffusion reports; Brad Smith's posts on AI diffusion and skilling; Services Agreement §14(s)(ix)(1) | Elevate pledge; "AI diffusion" reports 2025–26; Nadella October 2026 post is carded already (`nadella2026models`) |
| **V2** The other voices | Altman, Amodei, Pichai, Hassabis, Huang, Zuckerberg: dated primary texts on who gets AI and on what terms; OpenAI Academy, OpenAI certifications, Google AI Essentials and skilling pledges, Anthropic education programmes | "Machines of Loving Grace" (Amodei 2024); "The Gentle Singularity" (Altman 2025); "Personal superintelligence" (Zuckerberg 2025); Huang on everyone becoming a programmer |
| **P1** States and multilaterals | US executive order on AI education for youth (2025) and America's AI Action Plan (2025); EU AI Act art. 4 (AI literacy), arts. 3(56), 14, 26, 86 and the Digital Omnibus changes; UNESCO AI competency frameworks for students and teachers (2024); OECD/EC AI Literacy Framework; China's AI-education directives; India's programmes; outcome data where any exists | Check what is already carded: `eu2024aiact`, `euomnibus2026`, `euaiact2026dates` exist |
| **H1** Literacy history | Works and episodes not yet carded on how literacy was distributed and by whom: sponsorship of literacy; the literacy myth; autonomous vs ideological literacy; UNESCO's Experimental World Literacy Programme and its 1976 evaluation; mission and colonial literacy; mass campaigns (Soviet likbez, Cuba 1961, Nicaragua 1980) as correction or counter-case; coding literacy as precedent | Brandt *Literacy in American Lives* (2001) and "Sponsors of Literacy" (1998); Graff *The Literacy Myth* (1979); Street (1984); UNESCO/UNDP *The Experimental World Literacy Programme: A Critical Assessment* (1976); Vee *Coding Literacy* (2017) |
| **S1** Scholarship and novelty | Critiques of "AI literacy"; the AI divide and its relation to the digital divide; algorithmic literacy; business-ethics work on how responsibility for AI is allocated (Martin 2019 in J. Business Ethics, and kin); BEQ's AI work; who has already argued that AI's distribution repeats literacy's | Martin "Ethical implications and accountability of algorithms" (2019); Long and Magerko "What is AI literacy?" (CHI 2020); the panel's §5.9 list (Kalantzis and Cope 2025; Lund and Teel 2026) |
| **D1** Diffusion and counter-evidence | Who adopts AI, from the Microsoft AI-diffusion reports, the Anthropic Economic Index, the OpenAI/NBER usage paper, ITU, IMF and the World Bank; evidence on whether AI training changes outcomes; the strongest case that the analogy fails (agents reduce the competence demanded; prices fall; adoption is faster than literacy's) | "How People Use ChatGPT" (NBER 2025); IMF Staff Discussion Note on Gen-AI and jobs (2024); ITU *Facts and Figures* |

Card caps: 10 per facet. The panel's §5.9 sources go to the facet that fits; the scout assigns them.

## 8. Budget

About 17 Fable agents. Roger accepted two to three times run_2026_11's spend (about 2.8M subagent tokens then).
Each drafter: at most about forty pages of any one source, three fetch attempts, then log as blocked.
