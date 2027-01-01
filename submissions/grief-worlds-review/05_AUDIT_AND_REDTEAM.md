# Stage 5 Audit and Red-Team Report: grief-worlds-review

- Project: `grief-worlds-review`
- Mode: `book-review` (full effort)
- Audited manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `996f748c`, 8,846 words, 279 lines, 41 references, 14 direct quotations)
- Primary source: Matthew Ratcliffe (2023), *Grief Worlds: A Study of Emotional Experience*, The MIT Press, DOI `10.7551/mitpress/13987.001.0001`, open access CC BY-NC-ND 4.0, checked against `source/ratcliffe_2023_grief_worlds.pdf` (SHA-256 prefix `8a5b402a`; printed Arabic page = PDF page - 11; front matter Roman numerals i-x)
- Lab commit verified: `5711f970` on `rogerSuperBuilderAlpha/algorithmacy-lab` (`contrib`)
- Audit date: Wednesday, December 30, 2026 (America/New_York)

## 1. Verdict and Summary Counts

- **Verdict:** **REVISE**
- **CRITICAL findings:** 0
- **MAJOR findings:** 2 (M1, M2; both substantive citation/source errors)
- **MINOR findings:** 7 (5 substantive/citation/locator: m1-m5; 0 hygiene; 2 style: s1-s2)
- **Hygiene findings:** 0 (`clean_prose.py --inspect` returned `total_flagged: 0` on `04_MANUSCRIPT.md`; 0 em/en dashes; 0 body bold outside `**Keywords:**`; 0 formulaic "not X, but Y"; 0 banned AI tells)
- **Style findings:** 2 MINOR (s1, s2; reported separately from hygiene)

Summary of required fixes before acceptance:
- **M1 (MAJOR, L250):** The reference entry for Prigerson, Singer, and Killikelly (2024) prints a fabricated subtitle ("Data-driven corrections of cognitive distortions") instead of the published Crossref title ("Addressing misconceptions with evidence").
- **M2 (MAJOR, L79, L89, L188):** The manuscript attributes Gateway Women survey dissemination to the Appendix (pp. 227-232 / 227-229). The Appendix mentions only Twitter, Facebook, and Cruse Bereavement Care (p. 228); Gateway Women appears only in Chapter 6, note 15 (p. 246, stating that most childlessness respondents were members of Gateway Women) and Chapter 8 (p. 212).
- **m1-m5, s1-s2 (MINOR):** Four wrong pins to p. 67 instead of p. 66 for unopened letters (L133, L149, L160, L166); missing attribution to earlier work for the Möbius topology framing (L23, L103); minor imprecision on the lab 2026a persistence-dial collapse threshold (L129); slight smoothing of the Peters et al. (2006) abstract (L135); missing diacritics and minor bibliographic details in five references (L115, L216, L232, L242, L258, L260); imperative scene cue "Now picture" (L15); mild grading adjectives outside the Introductory Note (L85, L87, L190).

## 2. Hard Editorial Constraint Check (Roger's Personal Introductory Note)

- **Requirement (00_BRIEF.md, Roger's 11:56 AM ET clarification):** Include a brief personal introductory note acknowledging Roger's appreciation for Matthew Ratcliffe's work and its importance to his master's study on Freud and Heidegger; confine this personal material strictly to that introductory note so that the analytical sections do not use, rely on, or echo it.
- **Result: PASS.**
  - Present at L9-L11 (`## Introductory Note`): clearly states Roger's appreciation for Matthew Ratcliffe's philosophical work and its importance to his master's study on Freud and Heidegger, and explicitly leaves it behind before the analysis.
  - Strictly confined: zero references to Roger's personal appreciation, master's study, or Heidegger/Freud biographical background appear anywhere in L13-L190. (Freud at L61 is Ratcliffe's own Chapter 6 reading of *Mourning and Melancholia*; Heideggerian world-time at L121 is Stendera's 2026 paper.)
  - Praise-adjective exemption applied only to L11; mild grading phrasing elsewhere (L85, L87, L190) is flagged separately under Style (s2).

## 3. Citation and Reference Parity Audit

### 3.1 Bidirectional Parity, Alphabetical Order, and Placement

- **Reference entries:** 41 (L198-L278).
- **Distinct works cited in body (L1-L195):** 41 (100 percent 1:1 bidirectional parity; 0 uncited references; 0 missing reference entries).
- **Total parenthetical citation groups:** 179 (237 individual citation instances).
- **End-of-sentence parenthetical placement:** 179/179 (100 percent; 0 mid-sentence parentheticals).
- **Reference list alphabetical order:** 0 errors.
- **Multi-work parenthetical alphabetical order (APA 7 Section 8.12):** 44/44 multi-work parentheticals correctly alphabetized (0 errors).

### 3.2 DOI, URL, and Author First-Name Verification

- **DOIs resolved:** 35/35 resolved via Crossref/OpenAlex (HTTP 200).
- **Non-DOI URLs:** 6/6 Algorithmacy Lab GitHub URLs pinned to commit `5711f970` resolved (HTTP 200).
- **Metadata error found:** 1 MAJOR (M1: Prigerson, Singer, & Killikelly, 2024 title mismatch at L250); 5 MINOR diacritic/metadata slips (m5: L115/L232 Jiménez-Alonso & Brescó de Luna accents, L216 Précis accent, L242 missing "2025" in CHI proceedings title, L258 missing issue "(7)" in Reyna & Brainerd, L260 Noûs accent).
- **Valenti (2026) subtitle check:** Crossref prints only the main title, while the publisher OpenEdition HTML page (`https://journals.openedition.org/ejpap/7137`) confirms the full title and subtitle "Quasi-Interlocution and the Limits of Reciprocity: A Phenomenological-Pragmatist Analysis of Deathbots." Verified.
- **Every author first name written in body prose (9 distinct names checked):**
  - Matthew Ratcliffe (L5, L11, L17): verified against title page and Crossref.
  - Peter Goldie (L31): verified against Crossref (`Peter Goldie`).
  - William James (L51): verified against Ratcliffe (pp. 91, 263).
  - Denise Riley (L53): verified against Ratcliffe (pp. 101, 269).
  - C. S. Lewis (L57): verified against Ratcliffe (pp. 123, 265).
  - William Maxwell (L57, L133): verified against Ratcliffe (pp. 129, 266).
  - Margaret Gibson (L59): verified against Ratcliffe (p. 138, "Margaret Gibson", and p. 260).
  - Kim Sterelny (L67, L81): verified against Crossref (`Kim Sterelny`).
  - Byron J. Good (L81): verified against Ratcliffe (p. 200 misprints "Byrom Good"; p. 261 lists "Good, B. J.").
  - Zero guessed or wrongly expanded author first names.

### 3.3 Source-Depth and Support Audit

- **Standing theory files on disk (`/workspace/conceptualising-concepts-review/source/theory/`):**
  - Stark and Vanden Broeck (2024), FULL TEXT: pp. 2, 14-16 verified for communication partners, Möbius form, and cooptation. Minor gap: manuscript omits that Stark and Vanden Broeck (p. 16) credit earlier work (Watkins & Stark, 2018; Stark & Pais, 2020) for the Möbius topology framing (flagged as m2).
  - Reyna and Brainerd (2023), FULL TEXT XML: both cited section headings ("Risk according to fuzzy-trace theory" and "Precision and gist in decision making", L135) exist verbatim in the Europe PMC XML and support the verbatim-versus-gist distinction.
  - Peters et al. (2006), ABSTRACT ONLY: PubMed abstract confirms four studies, retrieving numerical principles, resisting framing effects, and drawing stronger or more precise affective meaning, while adding that this tendency may sometimes lead to worse decisions. L135 slightly smooths this as "sounder affective meaning" (flagged as m4).
- **External ABSTRACT ONLY sources (16 total in manuscript):**
  - Spot-checked abstracts of Araya and Arriagada-Bruneau (2026), Fabry and Alfano (2024), Jiménez-Alonso and Brescó de Luna (2023), and Krueger and Osler (2022) directly via OpenAlex and Springer landing pages. Every claim at L115, L121, and L172 ("thin reciprocity", "fictionalist stance", "continuing bonds", "affective scaffolds", "promises and perils", "private conversational space", "profit-oriented afterlife industry", "obstruct", "making models more rigid") is supported verbatim by the published abstracts and explicitly bounded in prose as abstract-only.
  - The remaining 11 abstract-only sources (Bonanno, 2004; Brinkmann & Kofod, 2018; Colombetti & Krueger, 2015; Fuchs, 2018; Goldie, 2011; Parkes, 1975; Ramachandran & Hirstein, 1998; Schwitzgebel, 2002; Sterelny, 2010; Stroebe & Schut, 1999, 2010) are cited strictly for their documented roles inside Ratcliffe's chapters, matching their abstracts.
- **METADATA ONLY sources (13 in Stage 2, including 4 paywalled reviews of *Grief Worlds*):**
  - Zero METADATA ONLY sources appear in the 41 references. L87 mentions the four paywalled reviews solely for bibliographic existence and explicitly attributes zero critiques to them. PASS.

## 4. Verbatim Quotation and Ratcliffe Page-Pin Audit

### 4.1 Quotations (14 Direct Quotations + Short Quoted Phrases)

- **All 14 direct quotations verified verbatim: 14/14 VERIFIED (0 WRONG, 0 SOFTENED, 0 NOT CHECKED).**
  1. L29 (p. vii): "Grief: A Study of Human Emotional Experience": VERIFIED (PDF p. 8).
  2. L31 (p. 3): "an emotional response to loss (which, as we will see, also involves recognizing, responding to, and adapting to loss)": VERIFIED (PDF p. 14).
  3. L31 (p. 8): "It also involves coming to reconcile the structure of one's experiential world with an explicit acknowledgment of loss": VERIFIED (PDF p. 19).
  4. L33 (p. 34): "the significance attached to an experienced object destabilizes the backdrop through which it is encountered as significant": VERIFIED (PDF p. 45).
  5. L39 (p. 40): "Instead, the implications of a death are, to a large degree, integrated": VERIFIED (PDF p. 51).
  6. L41 (pp. 44-45): "Many bodily feelings are themselves intentional and their objects are not restricted to one's own bodily states; it is through our feeling bodies that we experience things emotionally": VERIFIED across page break PDF pp. 55-56.
  7. L43 (p. 50): "The whole scene thus takes on the form of a background to an absent foreground, akin to a picture frame without a picture": VERIFIED (PDF p. 61).
  8. L51 (p. 99): "linguistic faith falters too; words are no longer integrated into the experiential world in a coherent way, pointing instead to conflicting possibilities": VERIFIED (PDF p. 110).
  9. L55 (p. 121): "To know someone is, in part, to experience and be affected by that person's distinctive style, by relational possibilities that are unique to her": VERIFIED (PDF p. 132).
  10. L59 (p. 135; Walter, 2019, p. 389): "new integration of the dead into everyday life": VERIFIED (PDF p. 146).
  11. L61 (p. 160): "in conceiving of grief as an engagement with lost possibilities, I have in mind something that is phenomenologically unitary, encompassing a 'me,' a 'you,' and an 'us'": VERIFIED (PDF p. 171; inner double quotes properly converted to single quotes per APA 7).
  12. L67 (p. 248): "I will remain metaphysically neutral here": VERIFIED (PDF p. 259, Ch. 7 n. 13).
  13. L69 (p. 173): "a pervasive loss of what we might call trust or confidence in other people; one loses a principal regulator and is then confronted with a world where it seems that nobody can be relied upon for anything": VERIFIED (PDF p. 184).
  14. L121 (Valenti, 2026, Section 1, para. 2): "a technologically mediated structure in which linguistically responsive exchange is decoupled from embodied exposure and mutual vulnerability": VERIFIED against OpenEdition HTML (`ejpap/7137`, para. 2).
- Short quoted phrases ("word scaffolding" pp. 174-179; "likely to", "tend to", "generally" pp. 193-196; "disturbance of oscillation" p. 210; "user/resource model" and "mind invasion" Slaby, 2016) and all 7 editorial slips at L81 (pp. iv, 127, 189, 200, 227, 261, 271; Crossref `edited-book`) all VERIFIED against the PDF and local Crossref JSON.

### 4.2 Ratcliffe Page Pins and Digital-Term Count

- **Total individual Ratcliffe page-pin tokens in manuscript:** 155 (93 unique page/range pins).
- **Verified:** 148/155.
- **Wrong:** 7/155:
  - 4 pins to `p. 67` for unopened letters / fixed artifacts (L133, L149, L160, L166): unopened letters appear on **p. 66** ("papers and unopened letters still lie on the table"), not p. 67 (flagged as m1).
  - 3 pins linking Gateway Women to Appendix `pp. 227-232` / `pp. 227-229` (L79, L89, L188): Gateway Women does not appear in the Appendix; it appears on **p. 246** (Ch. 6, note 15) and **p. 212** (Ch. 8) (flagged as M2).
- **Not checked:** 0.
- **Digital-term count in Ratcliffe's body text (pp. 1-226, PDF pp. 12-237):** Directly searched via `pdftotext`:
  - `digital`: 0
  - `algorithm`: 0
  - `chatbot`: 0
  - `griefbot`: 0
  - `deadbot`: 0
  - `facebook`: 1 (p. 135, citing Walter, 2019)
  - `twitter`: 0 in body text (appears only in Appendix p. 228)
  - Across the entire 297-page PDF (pp. i-286), `digital`, `algorithm`, `chatbot`, `griefbot`, and `deadbot` all occur 0 times. L19 accurately states this and frames digital bereavement strictly as an algorithmacy extension/test.
- **Apparatus counts checked:** 164 endnotes across pp. 233-254 (verified exact); 265 survey responses (236 bereavement, 130 long-term partner, 29 involuntary childlessness, 240 female [90.6 percent, rounded to 91 percent in Ch. 1 n. 1 p. 233], 25 male, 173 ongoing, 92 past, 101 quoted) all verified against pp. 227-233.

## 5. Coverage, Upstream Fidelity, and Lab Grounding

### 5.1 Book Coverage and Upstream Fidelity

- **Coverage:** 100 percent of *Grief Worlds* covered: front matter and Acknowledgments (pp. i-x), Chapters 1-9 (pp. 1-226), Appendix (pp. 227-232), Notes (pp. 233-254), References (pp. 255-273), and Index (pp. 275-286), matching Stage 1's coverage log.
- **Upstream fidelity:** Accurately carries forward Stage 1's structural reading, Stage 2's balanced PGD literature (both validation defenders and critics), and Stage 3's integrate/revise/reject framework, comparative table, propositions, and five objections. Explicitly flags unaudited primary editions (Merleau-Ponty, James, Husserl) at L51 and L77 as Ratcliffe's documented internal positions.

### 5.2 Lab Grounding (6 Files at Commit `5711f970`)

All 6 `results/summary.json` files on `rogerSuperBuilderAlpha/algorithmacy-lab` at commit `5711f970` were fetched directly and checked against every figure in L109, L111, L127, L129, L141, L143, L145, and L147:

1. **`algorithmic_memory_and_persistence` (Algorithmacy Lab, 2026a):** `stateless_xor` at eps=0.10 -> `0.0000`; `stateful_parity_3` at eps=0.10 -> `0.8200`; mediator actual-causation share at eps=0.05 -> `0.4941` (49.4 percent) to `0.7423` (74.2 percent); `stateful_veto_memory` at eps=0.05 -> `0.9525` and `0.7132` (71.3 percent); `stateful_maj_3` at eps=0.10 -> `0.0000`; `stateful_sticky_or` at eps=0.05 -> `0.014615` (0.0146). All exact. Minor precision note on `part_b_persistence_dial` above 0.60 (flagged as m3).
2. **`asymmetric_cooption_phase_diagram` (Algorithmacy Lab, 2026b):** 50 rows; all 18 zero-feedback cells -> `0.0000` macro triad mass; 11 of 32 two-sided cells -> `0.0000`; AND peak at (0.75, 1.0) -> `0.852918` (0.8529); XOR at same off-diagonal point -> `0.358628` (0.3586 / 35.9 percent); off-diagonal XOR at (0.25, 1.0) -> `0.708949` (0.7089). All exact.
3. **`explainability_disclosures_and_legibility_illusion_in_triads` (Algorithmacy Lab, 2026c):** Performative legibility: human share `0.6543 -> 0.5306`, strict macro emergence `0.2140 -> 0.2845`; mechanism simplification: human share `0.6543 -> 0.6666`, WSC triad mass `0.6369`; legibility plus direct coupling: phi_s `0.0000`, WSC `0.0000`, WC `1.0000`, human share `0.8520`. All exact.
4. **`human_exit_rights_and_opt_out_thresholds_in_triads` (Algorithmacy Lab, 2026d):** Unilateral human opt-out: WSC `0.6399`, strict macro emergence `1.0000`; bilateral symmetric exit: phi_s `0.0000`, WC `1.0000`. All exact.
5. **`intent_specification_and_idempotent_integration_in_triads` (Algorithmacy Lab, 2026e):** Intent specification: human share `0.6654 -> 0.6459`, WSC `0.1476 -> 0.6595`; idempotent integration and joint algorithmacy: phi_s `0.0000`, WC `1.0000`. All exact.
6. **`oracy_literacy_algorithmacy_phase_transition_in_triads` (Algorithmacy Lab, 2026f):** Direct oracy path human share `1.0000 -> 0.5227`; literacy cooptation path human share `0.6666 -> 0.5227`. All exact.

## 6. Theory Fidelity Check (Roger Hunt, December 19, 2026 Definitions)

- **Oracy, literacy, algorithmacy definitions (L21):** Faithfully preserve Roger's December 19, 2026 wording ("ostensive, parochial, directly dyadic"; "symbolic, representational, moderated dyadic"; "opaque, cooptive, irreducible (fully mediated) triadic") using people-as-subject framing.
- **Three parallel conditions (L23, L149):** Phenomenological, cognitive, and coordinative conditions properly tracked, with explicit caution at L23 that pairing the three adjectives directly with the three conditions remains an interpretive reading.
- **Möbius form and cooptation (L23, L103, L105-L107):** Conversion, joinder, and retained terms clearly operationalized with explicit non-cooptive exclusions (local static archives).
- **Numeracy model rather than Ong (L23, L135-L137, L147):** Explicitly grounds refactoring in fuzzy-trace theory (Reyna & Brainerd, 2023) and numeracy (Peters et al., 2006), never Ong, and honestly flags the open tension with the lab's linear phase-transition dial (L147).
- **Algorithmacy distinct from legibility (L23, L141-L143):** Explicit and backed by lab data (Algorithmacy Lab, 2026c).
- **Zero consciousness or mind claims (L25, L111, L168, L178):** Strict firewall maintained throughout; integrated information is restricted strictly to formal causal irreducibility in three-node Boolean models with zero consciousness, sentience, or mentality claims about AI, griefbots, platforms, or organizations. PASS.

## 7. Fairness and Adversarial Red-Team

### 7.1 Fairness to Ratcliffe

Strong overall fairness. Chapters 1-9 and the Appendix are reconstructed accurately and sympathetically before critique; Ratcliffe's contributions on two-sided emotional structure, relational possibility spaces, eroded trust, and non-uniform COVID-19 sociality are credited first; and the digital-bereavement analysis is explicitly framed as an external structural test rather than an accusation of omission.

### 7.2 Adversarial Objections (Ranked by Damage)

1. **Rank 1 (High Damage: Structural Fit of the Cooptive Triad When One Human Party Is Dead):** A critical reviewer could argue that algorithmacy's standard triad models two living human counterparts coordinated by an adaptive platform (worker/customer, driver/passenger), whereas in bereavement the deceased cannot act, perceive, or bargain. Calling the bereaved-griefbot-platform setup an "irreducible triad" stretches the definition unless the second node is explicitly a dead person's data corpus or a network of living co-mourners. *What answers it:* The manuscript partly addresses this at L147 and L186 (noting the deceased cannot exercise bilateral exit and proposing a non-exiting node model), and could sharpen this by distinguishing a dyadic human-vendor-corpus interface from a genuinely multi-party living-mourners memorial feed.
2. **Rank 2 (Medium Damage: Reliance on 16 Abstract-Only External Sources):** Almost half of the non-lab references (16 of 35) are abstract-only, including four central digital-grief papers (Araya & Arriagada-Bruneau, 2026; Fabry & Alfano, 2024; Jiménez-Alonso & Brescó de Luna, 2023; Krueger & Osler, 2022) and Peters et al. (2006). A hostile referee will note that abstract-only citations cannot engage internal arguments or edge cases. *What answers it:* The manuscript transparently bounds those citations in prose ("strictly within their published abstracts", "Within its abstract") and builds its main critical weight on full-text sources (Ratcliffe, 2023; Slaby, 2016; Stark & Vanden Broeck, 2024; Reyna & Brainerd, 2023; Hollanek & Nowaczyk-Basińska, 2024; Lindemann, 2022; Lemma, 2024; Morris & Brubaker, 2025; Stendera, 2026; Valenti, 2026). Roger should sign off on retaining the abstract-only set.
3. **Rank 3 (Medium Damage: Steelmanning Ratcliffe's Metaphysical Neutrality):** Ratcliffe's note 13 (p. 248) is a philosophical neutrality about the constitutive-versus-causal debate in extended-mind metaphysics, not a claim that social or technical environments are politically benign. A defender of Ratcliffe could argue that Chapter 7 already notes how social environments can obstruct or disenfranchise grief (pp. 173, 182-183, 211-212, 252), so equating metaphysical neutrality with Slaby's user/resource blind spot slightly overreaches. *What answers it:* The review already credits Ratcliffe's non-uniformity safeguard; tightening L95 and L103 to say that metaphysical neutrality leaves the *political economy of commercial scaffolds* unexamined (which L95 already states well) keeps the critique precise.
4. **Rank 4 (Low-Medium Damage: Validation Gap of 3-Node Boolean Models):** Six lab files are cited across L109-L147, yet all model small 3-node Boolean circuits rather than human grief. *What answers it:* The manuscript handles this well by reporting every null regime, noting that zero-Phi regimes model triad exit rather than competence inside a triad, and keeping the lab results strictly exploratory (L111, L176, L190).

## 8. Prose Hygiene and Substack Style Audit

### 8.1 Hygiene (0 Findings: PASS)

- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`: `length: 66724, counts: {}, samples: {}, total_flagged: 0`.
- Em dashes: 0. En dashes: 0. Spaced hyphens: 0. Double hyphens in prose: 0 (only Markdown table separator at L156).
- Body bold: 0 (only `**Keywords:**` at L7 and Markdown headings).
- Formulaic "not X, but Y": 0 (natural "rather than" allowed per SUBSTACK_PROSE_MODEL.md Section 8).
- Banned AI tells (`/home/box/writing-shared/ai-prose-hygiene.md`): 0.
- Title subtitle: none (`# Grief Worlds Under Algorithmacy`).
- Disclosure placeholder: present verbatim at L194 (`This review was drafted with AI assistance. [Roger to state his own review and changes]`).
- Special checks requested by coordinator:
  - `"First,"` (1 occurrence, L71): surname in `(Ratcliffe, 2023, pp. 193-196; Wakefield & First, 2012)`: NOT an enumerator. 0 "First,/Second,/Third," chains.
  - `"we"` (3 occurrences, L31, L41, L69): all 3 occur inside verbatim Ratcliffe quotations: 0 editorial "we".

### 8.2 Substack Style Match (2 MINOR Findings: Reported Separately from Hygiene)

Checked against `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8) and the book-review exemplars (`causation-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`):
- Authorial "I" used cleanly throughout; concrete opening scene; people-as-subject mode definitions at L21; 0 process narration ("cover to cover", "proceeds in four steps"); 0 rhetorical questions; 0 front-loaded "Because" sentences over 40 words; 0 endings that grade the source; no dropped concessions, citations, or quotations.
- Two MINOR style items (s1, s2) are listed in Section 9 below.

## 9. Ranked Findings List (With Locations, Evidence, and Concrete Fixes)

### CRITICAL (0)

None.

### MAJOR (2)

- **M1 [Citation / Wrong Reference Title]: L250 (`## References`):**
  - **Original:** `Prigerson, H. G., Singer, J., & Killikelly, C. (2024). Prolonged grief disorder: Data-driven corrections of cognitive distortions. *The American Journal of Geriatric Psychiatry*, 32(5), 527-534. https://doi.org/10.1016/j.jagp.2023.10.020`
  - **Evidence:** Crossref metadata for DOI `10.1016/j.jagp.2023.10.020` gives the actual title as *"Prolonged Grief Disorder: Addressing Misconceptions With Evidence"*. The printed subtitle was carried over from an error in Stage 2 (`02_RESEARCH_SYNTHESIS.md`, Section 6, entry 33).
  - **Fix:** Replace with:
    `Prigerson, H. G., Singer, J., & Killikelly, C. (2024). Prolonged grief disorder: Addressing misconceptions with evidence. *The American Journal of Geriatric Psychiatry*, 32(5), 527-534. https://doi.org/10.1016/j.jagp.2023.10.020`

- **M2 [Source Fidelity / Misattributed Appendix Content]: L79, L89, L188:**
  - **Original:**
    - L79: `The Appendix documents the University of York ethics approval, the June 1, 2020 to February 4, 2021 Qualtrics deployment, all 21 present-tense open-ended questions, dissemination through Twitter, Facebook, Cruse Bereavement Care, and Gateway Women, and respondent demographics (Ratcliffe, 2023, pp. 227-232).`
    - L89: `...and it mixes 236 bereavement responses with 29 involuntary-childlessness responses recruited through Gateway Women despite opening with bereavement framing (Ratcliffe, 2023, pp. 227-229, 233).`
    - L188: `...in Ratcliffe's 265-respondent survey distributed through Cruse Bereavement Care and Gateway Women (Ratcliffe, 2023, pp. 227-229).`
  - **Evidence:** In `source/ratcliffe_2023_grief_worlds.pdf`, the Appendix (pp. 227-232) documents dissemination through Twitter, Facebook, and Cruse Bereavement Care (p. 228) and never mentions Gateway Women. Gateway Women is documented in Chapter 6, note 15 (p. 246: "Most of the study participants who described grief over childlessness were members of the support network Gateway Women") and Chapter 8 (p. 212).
  - **Fix:**
    - L79: Change `dissemination through Twitter, Facebook, Cruse Bereavement Care, and Gateway Women` to `dissemination through Twitter, Facebook, and Cruse Bereavement Care`.
    - L89: Change `with 29 involuntary-childlessness responses recruited through Gateway Women despite opening with bereavement framing (Ratcliffe, 2023, pp. 227-229, 233).` to `with 29 involuntary-childlessness responses, most from members of Gateway Women, despite opening with bereavement framing (Ratcliffe, 2023, pp. 227-229, 233, 246).`
    - L188: Change `distributed through Cruse Bereavement Care and Gateway Women (Ratcliffe, 2023, pp. 227-229).` to `distributed through Twitter, Facebook, and Cruse Bereavement Care, with most childlessness respondents coming from Gateway Women (Ratcliffe, 2023, pp. 228-229, 246).`

### MINOR (7: 5 Substantive/Citation/Locator, 0 Hygiene, 2 Style)

- **m1 [Page Pin]: L133, L149, L160, L166:**
  - **Original:** Pins unopened letters / fixed artifacts to `p. 67` (`pp. 67, 131`, etc.) and says "on a desk" (L45, L133).
  - **Evidence:** In the PDF, "papers and unopened letters still lie on the table" is on printed **p. 66** (PDF p. 77); p. 67 discusses phantom limbs and diffuse presence with no mention of letters.
  - **Fix:** Change `67` to `66` at L133, L149, L160, and L166 (and optionally change "desk" to "table" at L45 and L133).

- **m2 [Theory Attribution]: L23, L103:**
  - **Original:** Attributes the Möbius form solely to `(Stark & Vanden Broeck, 2024, pp. 14-16)`.
  - **Evidence:** `SOURCE_NOTE.md` and `stark_vanden_broeck_2024.txt` (p. 16) note that Stark and Vanden Broeck credit earlier work (Watkins & Stark, 2018; Stark & Pais, 2020) for the Möbius-like topology framing.
  - **Fix:** At L23, revise to `Platform coordination takes a Möbius form, drawn from earlier work on Möbius organizations, that dissolves clean organizational boundaries between inside and outside, with cooptation as its basic coordinative operation (Stark & Vanden Broeck, 2024, pp. 14-16).`

- **m3 [Lab Precision]: L129:**
  - **Original:** `and high self-loop persistence on a continuous dial collapsed macro emergence once retention exceeded 0.60 (Algorithmacy Lab, 2026a).`
  - **Evidence:** In `algorithmic_memory_and_persistence/results/summary.json` (`part_b_persistence_dial`), at `p_keep = 0.70`, AND rebounds to `0.3239` while XOR (`0.0562`) and W_AND_NOT_C (`0.0571`) remain small; full collapse to `0.0000` across all three gates occurs at `p_keep = 0.90`.
  - **Fix:** Replace with `and high self-loop persistence on a continuous dial sharply reduced macro emergence above 0.60 (aside from a temporary AND rebound at 0.70) before collapsing all three gates to 0.0000 at 0.90 (Algorithmacy Lab, 2026a).`

- **m4 [Abstract Support Precision]: L135:**
  - **Original:** `and draw sounder affective meaning from probabilities (Peters et al., 2006).`
  - **Evidence:** The PubMed abstract states that highly numerate individuals draw "different (generally stronger or more precise) affective meaning" and explicitly cautions that "Although generally helpful, this tendency may sometimes lead to worse decisions."
  - **Fix:** Replace with `and draw stronger or more precise affective meaning from probabilities, though the abstract cautions that this tendency can sometimes lead to worse decisions (Peters et al., 2006).`

- **m5 [APA 7 Diacritics & Reference Metadata]: L115, L216, L232, L242, L258, L260:**
  - **Original:** `Jimenez-Alonso` / `Bresco de Luna` (L115, L232); `Precis:` (L216); `*Proceedings of the CHI Conference...*` (L242); `*Nature Reviews Psychology*, 2, 421-439.` (L258); `*Nous*` (L260).
  - **Evidence:** Crossref records `Jiménez-Alonso`, `Brescó de Luna`, `Précis:`, `Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems`, `2(7), 421-439`, and `Noûs`.
  - **Fix:** Restore those four diacritics, insert `2025` in L242, and add `(7)` in L258.

- **s1 [Style: Imperative Scene Cue]: L15:**
  - **Original:** `Now picture a different morning: a bereaved user opens a commercial griefbot application on a phone...`
  - **Evidence:** Imperative scene-setting cue inside the opening paragraph, contrary to `SUBSTACK_PROSE_MODEL.md` and the book-review exemplars.
  - **Fix:** Replace with `On a different morning, a bereaved user opens a commercial griefbot application on a phone...`

- **s2 [Style: Mild Grading Phrasing Outside Introductory Note]: L85, L87, L190:**
  - **Original:** L85 `*Grief Worlds* earns its place in contemporary philosophy of emotion through four durable analytical contributions.`; L87 `also show disciplined empirical restraint by documenting`; L190 `provides a disciplined phenomenological account`.
  - **Evidence:** The praise-adjective exemption in `00_BRIEF.md` applies only to the brief Introductory Note (L11).
  - **Fix:** L85: `*Grief Worlds* contributes four analytical resources to contemporary philosophy of emotion.`; L87: `also document bereaved people who found...`; L190: `develops a phenomenological account of bereavement...`.

## 10. Unverified Items

1. Four paywalled journal reviews of *Grief Worlds* (Bell, 2023; Corns, 2023; Herman, 2023; Montes Sánchez, 2026) remain unread (METADATA ONLY in Stage 2; zero claims attributed in manuscript).
2. Primary editions of Merleau-Ponty (1973), William James (1907/1981), and Husserl cited inside Chapters 4 and 9 were not independently audited (explicitly flagged in prose at L51 and L77 as Ratcliffe's documented internal positions).
3. Sixteen external references in the manuscript (including Peters et al., 2006, and four digital-grief papers at L115 and L121) were verified at ABSTRACT ONLY depth, with all claims kept within their published abstracts.

## 11. Sign-Off Items for Roger Hunt

1. Replace the disclosure placeholder `[Roger to state his own review and changes]` at L194 before publication.
2. Confirm the wording of the personal `## Introductory Note` at L11 (appreciation for Ratcliffe and master's study on Freud and Heidegger) and confirm it sits where you want it.
3. Confirm the publication-year convention (citing *Grief Worlds* as 2023 per MIT Press release date January 24, 2023 and Crossref, while noting the 2022 copyright page at L29 and L81).
4. Confirm whether to retain the 16 abstract-only references (including Peters et al., 2006, and the four digital-grief papers at L115/L121) at abstract-only depth.
5. Confirm whether L23/L103 should simply credit "earlier work on Möbius organizations" or explicitly add Watkins and Stark (2018) and Stark and Pais (2020) to the reference list.
6. Confirm the heuristic-status caveat on pairing the three mode adjectives with the three parallel conditions (L23) and the interpretation of zero-Phi lab regimes as triad exit (L143, L145, L147, L176).
7. Confirm whether 8,846 words (including references) is an acceptable Substack length.
