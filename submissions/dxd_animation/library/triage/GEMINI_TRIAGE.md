# Gemini Deep Research report: triage of leads (2026-12-03)

Source: Roger's Google Doc "AI Decision Animation Evidence Gaps" (Drive id 1PPcirNe6UhMgVOJbClw6BqgP5uZDo1R1tnLzcv1Lzv0),
read in full through the Drive connector on 2026-12-03. Local text copy, outside the repo:
`~/iit-playground/dxd_animation_local/gemini/gemini_report.txt` (569 lines, 199,268 bytes,
sha256 37726be651a0661d4ce0525425a52cdfae7b65680071038e4fdbf1f1da4ebf83). The report answers `../GEMINI_BRIEF.md`.

Every item below is a **lead**. Nothing in the report enters a card or the draft on Gemini's word: each lead is
fetched, carded, verified by a second agent and hand-checked before indexing (brief, line 5).

## What the report holds

- 66 main-table entries across Q1–Q10, about 45 "nearest misses", and 16 quarantined groups.
- Of the 66 main entries, 8 are already held: `garciagarcia2018seeing`, `jiang2026design`, `novick2011communicative`,
  `zachary1986cognitively`, `silvio2010animation`, `silvio2019puppets`, and Thomas & Johnston and McLaren as
  quoted inside held cards. Grella 2026 is a pointer (DECISIONS.md, run 3), Ávila-Muñoz 2021 is reserve R5, Ostinelli 2024
  is owed by interlibrary loan, and Kahneman & Klein 2009 is a tier-3 flag from run 1.
- That leaves about 55 new main-table leads (checked against `cards/`, `TRACKER.tsv` and `triage/` by DOI, arXiv id
  or author string on 2026-12-03).

## Spot checks against what we hold (all pass)

- Jiang et al. reviewed 40 real-world animated visualizations: matches `cards/jiang2026design.md` loci 1 and 6.
- Zachary's six classes, and the quotation "tailored to the needs and capabilities of human cognitive processes":
  the six classes match the card (§4, p. 31). The quotation is in the OCR layer of the held PDF, but Gemini took it
  from a secondary source, and the page (p. 46) still has to be read on the page image.
- Luo et al.'s "79.7%": 1 − 0.048/0.237 = 0.797 (computed). It is consistent with the rates Gemini prints, which
  are themselves unverified.

## What not to take from the report

1. **Read depth is overstated or understated.** García García is marked "abstract only, N paywalled", but we hold the
   full text and the card. Bansal et al. 2019, Jakesch et al. 2023 (PNAS), Harrison et al. 2011 and Zarouali et al.
   2021 are marked metadata only or summarised from secondary sources, and their "key results" come from blogs or
   citing papers.
2. **Q10 page locators come from unauthorised copies.** Gemini took the Williams pages (p. 78, p. 273) and the Silvio
   2019 front matter from dokumen.pub, and the Thomas & Johnston pages from Scribd and from citing works. None of
   them can be used. Every page must be read in a library copy.
3. **Q7 novelty statements (a) and (b)** are Gemini's searches, not ours. A "I found no work …" sentence in the
   paper needs our own documented gap search (`rules/research.md`).
4. **Unnamed items.** Ten entries have no captured authors or title (for example PMC13574978, PMC12646391,
   arXiv 2603.18868, arXiv 2610.27801, arXiv 2601.18966, Frontiers fcomp.2025.1531976). Resolve each record before
   carding it.
5. **Anonymous submission.** The NeurIPS 2026 "False Trust" paper is an anonymous submission under review. Card it
   only as a preprint, with that status stated.

## Proposed tiers (my triage, for Roger's ruling on the ceiling)

**Tier 1: bears directly on a proposition, with an open full text or a likely Bentley copy (32).**

| Claim | Leads |
|---|---|
| P5 (persona against decision cues) | Kellij & Kerstholt (OSF; 2×3, N = 606, null); Röthlingshöfer et al. 2026 (arXiv 2611.21379); Olszewski 2024 (arXiv 2404.00634); Mao et al. 2026 (arXiv 2609.09713); Kosch et al. 2022 (arXiv 2204.04935, TOCHI version to resolve) |
| P4 / Row 3 (notice of a change) | Mumaw, Sarter & Wickens 2001; Björklund, Alfredson & Dekker 2006 (*IJAP* 16(3)); Bansal et al. 2019 (AAAI); Iqbal & Bailey 2008; Bartlett & McCarley 2019 (*Human Factors*); Dragan et al. 2015 (HRI) |
| P2 / Row 1 (disclosure and attribution) | Luo et al. 2019 (*Marketing Science*); Schilke & Reimann 2025 (record to resolve); Liu, Zhang & Liang 2023 (EMNLP Findings); Vasconcelos et al. 2023 (CSCW) |
| P3 / Row 2 (commitments; whether the recipient recovers intent) | He, Demartini & Gadiraju 2025 (CHI); Hancock, Naaman & Levy 2020 (*JCMC*); Jakesch et al. 2019 (CHI); Purcell et al. 2025 (PMC12765382); arXiv 2610.27801 ("Looks Fine to Me") |
| P6 (an action that binds a counterpart) | Hamman, Loewenstein & Weber 2010 (*AER*); Schelble et al. 2026 (*JCEDM*); Lee 2018 (*Big Data & Society*) |
| P7 (designers as participants) | Colusso et al. 2017 (DIS); Amershi et al. 2019 (CHI); Gray et al. 2023 (DIS) |
| Row 3, "intuitive" (R17) | Kahneman & Klein 2009 (*Am. Psych.*); Hogarth, Lejarraga & Soyer 2015 (*CDPS*); DeVito 2021 (CSCW) |
| c1 (goals form during the choice) | Trippas, Gallagher & Mackenzie 2024 (CIKM; counter-evidence); Shen & Liu 2016 (*JDM*) |
| m7 / c9 (the character foil) | Bates 1994 (*CACM*); resolve the DOI on Crossref |

**Tier 2: useful but secondary, narrower, or a measure rather than a finding (about 15).** Zhu et al. 2025 (simulation
only); Wheeler et al. 2026 (stated preferences); Baker et al. 2013 (FAA report); Gielniak & Thomaz 2011; PMC12646391;
Jakesch et al. 2023 PNAS; Mieczkowski et al. 2021; Liu et al. 2022 (CHI); arXiv 2603.18868; Colusso et al. 2019;
Ávila-Muñoz et al. 2023 (*New Design Ideas*); Dogruel et al. 2022; Cotter 2022; Harteis & Billett 2013; Shah et
al. (MSR-TR-2023-32).

**Tier 3: pointer or skip.** Frontiers fcomp 2025 and PMC13574978 (no outcome tied to a decision); the NeurIPS
anonymous submission; Zarouali et al. 2021 and Sotero et al. 2026 (scales, abstract only); Sharma et al. 2023;
arXiv 2601.18966; REALWORLDSHOP (already a pointer: simulated users) and VOGUE (summary only); IJHCI 2026 option
management; the SFU adoption case; Harrison et al. 2011 (Kineticons). All nearest misses, and the quarantine list,
are pointers unless a tier-1 card makes one load-bearing.

**Library copies (not cards from Gemini): pages for Thomas & Johnston, Williams and Silvio 2019**, as in item 2 of
"What not to take from the report".

## The ceiling problem

Run 3 holds 69 of its 70-card ceiling (DECISIONS.md, owed-cards note). Tier 1 alone is 32 cards. Roger rules on
whether to open a run 4 for the Gemini intake, and with what ceiling.
