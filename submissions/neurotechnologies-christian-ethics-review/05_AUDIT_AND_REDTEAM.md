# Stage 5 Audit and Red-Team Report: neurotechnologies-christian-ethics-review

- **Project:** `neurotechnologies-christian-ethics-review`
- **Mode:** `book-review` | **Effort:** `full` | **Stage:** 5 (Manuscript Auditor)
- **Date:** Monday, December 28, 2026 (America/New_York)
- **Audited manuscript:** `pipeline/04_MANUSCRIPT.md` (279 lines, 7,789 prose words across 73 paragraphs)
- **Manuscript SHA-256:** `150f22b70e3bb640d3d4f0c2bbab3a197f0a8dd51ba1276875ea3a523416ad4a` (unchanged; read-only audit)
- **Primary source:** `source/messer_2026.page-marked.txt` (SHA-256 `8ad7675d5a2e34c4c522770e2a756d04cc69f1241fc725ecca2983769fb64a3c`; printed pages 1-74)
- **Algorithmacy Lab commit:** `f3dc35a06f63029079c8ac039744085c022397e7` (verified directly via raw GitHub URLs; no local clone; `dissertation/` untouched)

## 1. Verdict and Summary Counts

- **Verdict:** REVISE
- **CRITICAL:** 0
- **MAJOR:** 2 (M1, M2: both citation/source-depth/page-pin accuracy; 0 hygiene MAJOR; 0 style MAJOR)
- **MINOR:** 5 (3 citation/quotation/formatting: m1, m2, m3; 2 Substack style: s1, s2)
- **Hygiene findings:** 0 (`clean_prose.py --inspect`: `length: 72280`, `total_flagged: 0`, `counts: {}`, `samples: {}`; zero em dashes, zero en dashes, zero double hyphens, zero spaced hyphens, zero body bold, zero subtitle in H1, zero formulaic 'not X, but Y')
- **Style findings:** 2 MINOR (s1, s2), 0 MAJOR

The manuscript is substantively strong, fair to Messer's Protestant theological framework, 100 percent faithful to all seven commit-pinned Algorithmacy Lab `summary.json` files and the clinical counts in Bodien et al. (2024), and clean on prose hygiene and consciousness boundaries. Two MAJOR errors require revision before acceptance: (1) attributing the Chilean Supreme Court ruling and case name *Girardi v. Emotiv Inc.* solely to `Munoz et al. (2024)`, which Stage 2 verified strictly as `METADATA ONLY` and whose title does not name Chile or *Girardi v. Emotiv Inc.* (M1); and (2) mis-pinning Messer's reference entry for `Lyreskog et al.` to printed page 70 instead of printed page 69 on lines 157 and 159 (M2).

---

## 2. Citation and Reference Parity Audit

### 2.1 Bidirectional Parity, Ordering, and Placement
- **Reference entries:** 37 total (8 Algorithmacy Lab entries `2026a`-`2026h`, 1 primary source `Messer, 2026`, 28 external references).
- **Unique in-text citation keys:** 37 total.
- **Bidirectional parity:** 37 of 37 (100 percent 1:1 parity; 0 uncited references; 0 in-text citations missing from References).
- **Alphabetical order (APA 7):** PASS (all 37 entries sorted cleanly, with `van Mil` under V).
- **End-of-sentence parenthetical placement (per `00_BRIEF.md`):** PASS (0 mid-sentence parenthetical citations across all 200 body lines).
- **Formatting slips:** Two extra blank lines appear in References before `Etienne et al.` (L225-L226) and before `Future of Privacy Forum` (L228-L229), and author diacritics are stripped in `Munoz` / `Fernandez Sanchez` (L246), `Vastfjall` (L250), and `Aguera y Arcas` (L276) (logged as m3).

### 2.2 DOI and URL Resolution Summary
All 37 references resolved to real works:
- **25 DOI-bearing entries:** All 25 DOIs independently resolved via `doi.org` CSL-JSON content negotiation, Europe PMC API, and web verification against publisher records (23 resolved directly via `doi.org` / Europe PMC metadata; `Gilbert et al., 2017` and `Ramsay, 2010` hit HTTP 429 on `doi.org` and were confirmed on Taylor & Francis and Wiley Online Library via web search). Note: `Gilbert et al. (2018)` and `Pugh et al. (2018)` match Crossref `issued: 2018` (online first) with print supplement `Neuroethics 14(Suppl. 1)` dated 2021; no error.
- **4 non-DOI external URLs:** `Future of Privacy Forum (2025)` PDF returned HTTP 200 and was verified directly via `pdftotext`; `UNESCO (2025)`, `van Mil et al. (2019)`, and `Zuboff (2019)` were verified via web search / Stage 2 (bot-blocked or 403 on raw `HEAD` request).
- **8 Algorithmacy Lab GitHub URLs:** All 8 files at commit `f3dc35a06f63029079c8ac039744085c022397e7` returned HTTP 200 from `raw.githubusercontent.com` and were parsed directly.

### 2.3 Source-Depth and Support Audit
- **MAJOR support issue (M1):** `Munoz et al. (2024)` (`10.1038/s41587-024-02303-2`) is paywalled on *Nature Biotechnology*, has no abstract on Europe PMC, and was verified in Stage 2 strictly as `METADATA ONLY`. Its title (*Effects of the first successful lawsuit against a consumer neurotechnology company for violating brain data privacy*) does not mention Chile, the Chilean Supreme Court, or *Girardi v. Emotiv Inc.* Citing `Munoz et al. (2024)` alone on L153 and L174 for the Chilean Supreme Court ruling in *Girardi v. Emotiv Inc.* exceeds verified source depth. Independent verification confirms that the open-access full text of `Ruiz et al. (2024)` (`PMC11491849`, already in the manuscript's Reference list) explicitly documents the August 2023 Chilean Supreme Court ruling granting a plaintiff's constitutional writ against a US-based home BCI company for accessing and storing private neural data, citing *Girardi vs. EMOTIV* (ref. 93). Adding `Ruiz et al. (2024)` and splitting the attribution fixes M1 cleanly without adding a new reference or changing claim strength.
- **Other `ABSTRACT ONLY` and `METADATA ONLY` sources:** Verified within their documented limits:
  - `Bodien et al. (2024)` (verified directly via NEJM / Europe PMC `PMC7617195`): 353 adults at 6 centers; 60/241 (25 percent) behaviorally unresponsive patients showed CMD; 43/112 (38 percent) behaviorally responsive patients showed task-based fMRI/EEG responses, leaving a 62 percent false-negative rate. All counts on L105, L107, L169, and L196 are VERIFIED.
  - `Clark et al. (2025)` (verified directly via Europe PMC abstract): 'risk-making' vs. 'risk-taking' VERIFIED; L169 omits the `Abstract` locator used on L107 and L196 (m2).
  - `Etienne et al. (2020)`, `Li et al. (2022)`, `Levy et al. (2014)`, `Yuan et al. (2023)`, `Wang et al. (2026)`, `Webb et al. (2022)`, `Ricard et al. (2023)`, `Kwasa et al. (2023)`: all cited numbers and claims verified directly against Europe PMC abstracts / PMC full text (`PMC10203458`, `PMC10630899`, `PMC8926333`, `PMC4398979`, `PMC13894282`, `PMC9138180`, `PMC12884511`).
  - `Future of Privacy Forum (2025)`: verified directly via `pdftotext` on the live PDF (Colorado HB 24-1058, California SB 1223, Montana SB 163, Connecticut SB 1295; nonneural proxy exclusions including pupil dilation, motor activity, and breathing rate; California purpose limitation).
  - `Gilbert et al. (2018)` (>1,535 articles) and `Pugh et al. (2018)` (moral significance despite trial causal-proof limits): within verified abstract-only scope per Stage 2.
  - `UNESCO (2025)` (adopted November 11, 2025; paras. 53, 81, 156-166; non-binding 'Member States should' language): within verified full-text scope per Stage 2.
  - `van Mil et al. (2019)` (Royal Society public dialogue, >200 UK citizens, Sections 2.2 and 3.1): within verified full-text scope per Stage 2.
  - `Engelhart (2026)` and `Farahany (2023)`: not cited in the manuscript; `Engelhart` is referenced solely via Messer's footnote 190 on p. 38 (L107).
- **Uncited factual claims:** None found.

---

## 3. Verbatim Quotation and Page-Pin Audit

All 51 double-quoted spans in the body (lines 1-200) were extracted programmatically and checked directly against `source/messer_2026.page-marked.txt` (for Messer, 2026) or primary sources / Stage 2 (for external works).

- **Messer (2026) body quotations (35 verbatim spans across L25-L141):**
  - 34 of 35 VERIFIED verbatim on their exact cited printed pages (1, 2, 4, 11, 13, 16, 19, 20, 23, 26, 27, 28, 30, 32, 33, 34, 36, 38, 42, 47, 50, 51, 53, 56, 59, 60, 61, 63), including the Stage 4 correction of Muers on p. 36 (L51).
  - 1 MINOR punctuation issue (m1): On L27, `data "about brain activity are becoming the latest commodity in what Shoshana Zuboff has termed 'surveillance capitalism.'" (Messer, 2026, pp. 2-3).` carries a double period (period inside the closing single quote and again after the parenthetical). The word `data` ends body text on printed p. 2 and the entire quoted span sits on printed p. 3, so `pp. 2-3` for the sentence is accurate; drop the inner period before the citation.
- **Messer (2026) bibliographic and print-typo checks (L157-L159):**
  - `Ruiz et al.` dated 2021 on p. 72: VERIFIED (p. 72).
  - `Van Mil, S.` on p. 73: VERIFIED (p. 73).
  - `Lyreskog et al.` missing hyphen in DOI and singular "Impact" on page 70: WRONG PAGE PIN (M2). Verified directly on printed page 69 (`Neuroethics 16 (2023), e12. https://doi.org/10.1007/s12152-02309516-3`). Nothing cited on L157-L159 sits on p. 70, so L159's summary range `pp. 5, 13, 49, 70-74` is also wrong and must be `pp. 5, 13, 49, 69, 71-74`.
  - `Wexler and Reiner` malformed "doi.org." on p. 73: VERIFIED (p. 73).
  - `Naci and Owen` en dash in DOI on p. 71: VERIFIED (p. 71, printed as `10.1055/a-1892` + en dash + `1715`).
  - `Zuboff` dated 2018 on p. 74: VERIFIED (p. 74).
  - Print typos: fn. 26 p. 5 ("Novel Neurotchnologies"), fn. 69 p. 13 (missing opening quote on `Novel Neurorights"`), body p. 49 ("cognitive biases than limit"): all 3 VERIFIED.
- **External quotations (6 spans):**
  - `Clark et al. (2025, Abstract)`: "risk-making" (L107, L196): VERIFIED directly via Europe PMC abstract (access: ABSTRACT ONLY).
  - `van Mil et al. (2019)`: Section 2.2 "more personal than data generated by the use of devices such as smartphones or the use of social media," and Section 3.1 "having to work harder, faster and longer, which could impact negatively on their health and wellbeing" (L113): VERIFIED against Stage 2 full-text record (raw PDF returned HTTP 403 to `httpFetch`; access: FULL TEXT READ in Stage 2).
  - `UNESCO (2025)`: "Member States should" (L151): VERIFIED against Stage 2 full-text record (access: FULL TEXT READ in Stage 2).
  - `Algorithmacy Lab (2026b)`: "cooption" terminology note (L121, L190): VERIFIED directly against `asymmetric_cooption_phase_diagram/results/summary.json` (access: FULL TEXT READ).

---

## 4. Coverage and Upstream Fidelity

- **Coverage of all 6 Messer (2026) sections:** PASS.
  - Section 1 (pp. 1-14; C1-C6): L23-L29.
  - Section 2 (pp. 14-28; C7-C15): L31-L41.
  - Section 3 (pp. 28-39; C16-C20): L43-L53.
  - Section 4 (pp. 39-54; C21-C25): L55-L61.
  - Section 5 (pp. 54-61; C26-C29): L63-L69.
  - Section 6 (pp. 61-63; C30): L71-L73.
- **Upstream fidelity (Stages 1-3b to Stage 4):** PASS, with M1 and M2 traced to upstream propagation from Stage 2 (`Munoz et al.` metadata note on `02_RESEARCH_SYNTHESIS.md:183`; `Lyreskog` p. 70 slip in Stage 2 / Stage 3b). All concessions, nulls (Wave 124 RGI negative/weak correlations), internal lab tensions (L190), and scope limits (L188) from Stage 3 were preserved without inflation.
- **Unmerged companion pieces (`00_BRIEF.md`):** PASS. Zero citations to open PRs #1899, #1900, #1901, or #1903. Cooptation stays strictly conditional (L117, L196) and consistent with `cooptation-and-algorithmacy/pipeline/06_FINAL.md` (conversion, joinder, retained terms).

---

## 5. Algorithmacy Lab Grounding Check (`f3dc35a06f63029079c8ac039744085c022397e7`)

All 7 quantitative `summary.json` files and 1 companion review (`2026h`) were fetched directly from commit `f3dc35a06f63029079c8ac039744085c022397e7` and recomputed independently. 100 percent of reported figures match to two decimal places:

| Lab Entry | Wave / Study | Manuscript Claims | Independent Verification at `f3dc35a0` | Status |
|---|---|---|---|---|
| `2026a` | Wave 208 (choice architecture, 90 systems) | Status-quo opt-out: mShare 0.35 -> 0.48, align 0.75 -> >0.88, phi3 -> 0.00; sludge: mShare -> 0.44, align >0.88, phi3 -> 0.00; active choice: phi3 0.06, mShare 0.26 (L125) | `opt_out`: mShare 0.3521 -> 0.4788, `P_W_eq_C` 0.7521 -> 0.8809, phi3 0.0000; `sludge`: mShare 0.4401, `P_W_eq_C` 0.8837, phi3 0.0000; `boost_active`: phi3 0.0568, mShare 0.2566 | VERIFIED |
| `2026b` | Wave 92 (asymmetric cooption, 50 systems, AND & XOR) | Unilateral triad = 0.00; moderate feedback dyad = 1.00; full feedback 33.5% vs 17.1%; bilateral AND (0.75,1.0) = 0.85; XOR (0.5,1.0) = 1.00; XOR (0.75,1.0) = 35.9% (L119, L121) | All unilateral `macro_triad_WSC_mass` = 0; `aC=0.5` `macro_dyad_SC_mass` = 1; `aC=1` `actual_C_pct` 33.53% vs `actual_W_pct` 17.06%; AND (0.75,1) = 0.8529; XOR (0.5,1) = 1.00; XOR (0.75,1) = 0.358628 (35.9%) | VERIFIED |
| `2026c` | Wave 124 (counterfactual accountability, 24 systems) | Strict macro vs RGI Spearman -0.13; micro integration vs RGI 0.16; Pearl vs Shapley 1.00; Pearl/Shapley vs IIT singleton -0.38 (L95, L97) | `TM_strict_vs_RGI` -0.1321; `phi_s_vs_RGI` 0.1562; `pearl_vs_shapley` 1.00; `actualSingleton_vs_pearl/shapley` -0.3841; RGI accurately glossed | VERIFIED |
| `2026d` | Wave 183 (explainability/legibility, 90 systems, 5 gates) | Performative legibility: hShare 0.65 -> 0.53, mShare 0.35 -> 0.47, hDyad 0.07 -> 0.00, strictMacro 0.21 -> 0.28; simplification: hDyad 0.07 -> 0.04; direct coupling: hShare 0.85, hDyad 0.15, phi3 0.00 (L91, L93) | `PERFORMATIVE`: hShare 0.6543 -> 0.5306, mShare 0.3457 -> 0.4694, hDyad 0.0711 -> 0.0000, strictMacro 0.2140 -> 0.2845; `SIMPLIFICATION`: hDyad 0.0711 -> 0.0423; `DIRECT`: hShare 0.8520, hDyad 0.1480, phi3 0.0000 | VERIFIED |
| `2026e` | Wave 178 (exit rights, 90 systems, 5 gates) | Unilateral opt-out: strictMacro 0.21 -> 1.00; bilateral symmetric exit: phi3 0.00, hShare 0.80 (L123) | `UNILATERAL`: strictMacro 0.2140 -> 1.0000; `BILATERAL`: phi3 0.0000, hShare 0.8029 | VERIFIED |
| `2026f` | Wave 190 (intent spec & idempotent integration, 90 systems) | Intent spec: phi3 0.08 -> 0.11, hDyad 0.18 -> 0.07, mShare 0.33 -> 0.35; idempotent integration: hShare 0.79, phi3 0.00 (L99) | `INTENT_SPEC`: phi3 0.0768 -> 0.1072, hDyad 0.1807 -> 0.0682, mShare 0.3346 -> 0.3541; `IDEMPOTENT`: hShare 0.7854, phi3 0.0000 | VERIFIED |
| `2026g` | Wave 191 (phase transition, 90 systems) | Direct dyadic hShare 1.00, strictMacro 0.00; linear mediation hShare 0.67; full nonlinear hShare 0.52, strictMacro 0.45 (L109) | `ORACY_TO_ALG` x=0: hShare 1.0000, strictMacro 0.0000; `LIT_TO_ALG` x=0: hShare 0.6666; both x=1: hShare 0.5227, strictMacro 0.4465 | VERIFIED |
| `2026h` | Privacy & Surveillance review (Sorell) | Control-of-access limits, Nissenbaum contextual integrity, stalking vs episodic chilling, ambient occupation of mental staging area (L131, L133) | Verified directly in `Privacy_and_Surveillance_Algorithmacy_Review.md` (`staging area`: 3 hits, `stalking`: 21 hits, `contextual integrity`: 16 hits) | VERIFIED |

---

## 6. Theory Fidelity and Consciousness Boundary

- **December 19, 2026 definitions (L15):** Exact match (oracy: ostensive, parochial, directly dyadic; literacy: symbolic, representational, moderated dyadic; algorithmacy: opaque, cooptive, irreducible [fully mediated] triadic; competencies: speaking/hearing, reading/writing, intent specification/idempotent interpretation), rendered in people-as-subject prose.
- **Three parallel conditions (L17):** Phenomenological, cognitive, and coordinative named cleanly; adjective-to-condition mapping explicitly marked as an interpretive reading rather than settled doctrine.
- **Numeracy model rather than Ong (L17, L103, L109):** Grounded in Peters et al. (2006) and Reyna & Brainerd (2023); explicitly notes the tension between numeracy refactoring and Wave 191's weight-dial interpolation. Zero Ong citations.
- **Möbius form and cooptation (L17, L115, L117, L131):** Grounded in Stark & Vanden Broeck (2024); cooptation kept conditional and tested via conversion, joinder, and retained terms.
- **Algorithmacy distinct from legibility (L17, L89, L91-L93):** Explicitly stated and demonstrated against Messer's non-black-box BCI remedy.
- **Consciousness boundary:** PASS (ZERO violations). All 7 occurrences of `conscious`/`consciousness` in the body either report Messer's clinical term `disorders of consciousness` (L27, L41, L105, L107, L169) or explicitly disclaim machine/system consciousness while restricting Phi to causal irreducibility (L89, L188).

---

## 7. Adversarial Red-Team Review (Steelmanning Messer and Ranked Objections)

### Steelmanning Messer's Theological and Bioethical Position
Messer is writing a 74-page Cambridge Element in *Elements of Christianity and Science* aimed at Protestant theologians, pastors, clinicians, and educated lay readers, rather than a technical treatise on platform governance or statutory drafting. His core move is to rescue Christian neuroethics from two dead ends: essentialist biological boundary-policing (which breaks down whenever assistive medicine alters brain function) and uncritical transhumanist enthusiasm (which mistakes technological mastery for the *imago Dei*). By anchoring discernment in Bonhoeffer's penultimate/ultimate distinction, McFadyen's performative *imago Dei*, Barth's health-as-strength, and Muers's covenantal hearing knowledge, Messer builds a portable normative grammar that does not expire when today's specific EEG headsets or statutes change. From Messer's standpoint, endorsing UNESCO's November 2025 Recommendation is a realistic prudential move for churches that lack legislative power, and rejecting Brian Brock's Trojan-horse thesis protects legitimate medical neurotechnologies (such as DBS and DoC imaging) from blanket theological suspicion.

### Ranked Objections by Potential Damage
1. **High damage: Scale leap from 3-node Boolean systems to clinical and commercial neurotechnology (L89-L125, L184-L188).** A skeptical neuroethicist or theologian will object that seven in-silico studies of 3-node binary Markov gates under IIT 4.0 cannot refute Messer's practical bioethical prescriptions for hospital BCIs or workplace wearables. *What answers it:* The manuscript already includes a candid scope-limit paragraph (L188) and frames the models as consistent with, rather than empirical proof of, the structural critique (L89, L119, L125). Keep that conditional phrasing intact during Stage 6a.
2. **Medium damage: Over-stating Messer's reliance on 'eagerness' and soft law (L3, L113, L151).** A careful reader of Messer (pp. 2, 30, 32-34, 60-61) can reply that Messer explicitly calls for 'greater oversight' of DTC apps (p. 2), condemns bossware as a serious dignity violation (p. 32), and endorses UNESCO as one prudential vehicle ('If Christians and churches find opportunities to support its ongoing reception...') rather than claiming soft law alone suffices. *What answers it:* The manuscript already quotes Messer's p. 2 oversight call (L25) and p. 61 conditional UNESCO endorsement (L69); Stage 6a should avoid sharpening L3 or L151 beyond Messer's text.
3. **Medium damage: Reliance on `METADATA ONLY` for the Chilean hard-law centerpiece (L153, L174).** A reviewer checking references will immediately spot that `Munoz et al. (2024)` is a paywalled 2-page *Nature Biotechnology* comment whose title does not name Chile or *Girardi v. Emotiv Inc.* *What answers it:* M1 directly fixes this by grounding the August 2023 Chilean Supreme Court ruling in the open-access full text of `Ruiz et al. (2024)` (`PMC11491849`) while restricting `Munoz et al. (2024)` to its verified title.
4. **Low-medium damage: Wrong page pin inside a bibliographic-slips critique (L157, L159).** Pointing out nine minor bibliographic and print errors in Messer's Element while mis-pinning `Lyreskog et al.` to page 70 instead of page 69 invites immediate tu-quoque pushback. *What answers it:* M2 fixes both L157 and L159 cleanly.
5. **Low damage: Absence of engagement with Catholic social teaching's institutional subsidiarity.** Messer explicitly writes from a Protestant Bonhoefferian standpoint, and the review rightly avoids delivering a theological verdict; no change required.

---

## 8. Prose Hygiene and Substack Style (Reported Separately)

### 8.1 Prose Hygiene: PASS (0 findings)
- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`:
```json
{
  "length": 72280,
  "counts": {},
  "samples": {},
  "total_flagged": 0
}
```
- **Em dashes / en dashes / double hyphens / spaced hyphens:** 0 across all 279 lines (including title, table, and References). Plain hyphens used for all page ranges.
- **Body bold:** 0 (bold used only on structural label `**Keywords:**` on L5).
- **Subtitle rule:** PASS (`# Neurotechnologies and Christian Ethics Under Algorithmacy`, no colon or subtitle).
- **Formulaic 'not X, but Y' / 'Not only X, but also Y':** 0. Natural 'rather than' used appropriately.
- **AI-tell watchwords:** `precisely` (L35) and `foster` (L49) occur strictly inside verbatim Messer quotations and are exempt.

### 8.2 Substack Style Match (`SUBSTACK_PROSE_MODEL.md` + 4 Book-Review Exemplars): 2 MINOR (s1, s2), 0 MAJOR
- **MAJOR style checks:** `First,/Second,/Third,` chains: 0 (PASS); editorial `we` in solo work: 0 (PASS, consistent authorial `I`); praise/grading adjectives: 0 (PASS); process narration: 0 (PASS); scene opening (L9): concrete ICU and warehouse scenes, no imperative opener, no choppy staccato stack (PASS); negation setups: 0 (PASS); closing paragraph (L198): ends on what the Element does and where its boundary lies, not on a grade (PASS).
- **MINOR style checks:** Roadmap (L19) opens with `Below, I reconstruct...` (permitted by `SUBSTACK_PROSE_MODEL.md` lines 181, 208, 256: PASS); nominal definitions: 0, uses people-as-subject (L15: PASS); front-loaded `Because`/`When` >40 words: 0 (PASS); rhetorical questions: 0 (PASS); unnecessary intensifier `simultaneously` on L131 flagged as s1; paragraph/sentence density (mean 106.7 w/para vs. 47.5-66.3 in the 4 exemplars; 28 paras >115w; mean 30.0 w/sent vs. 20-29 target) flagged as s2.

---

## 9. Mode Checks (`book-review`, `ARCHITECTURE.md` Section 3.3 & `00_BRIEF.md`)

- Full section-by-section reconstruction of Messer (2026) (Sections 1-6): PASS.
- Rigorous critical assessment against empirical neuroethics, neuroimaging, and neural data law: PASS (pending M1, M2).
- Comparative table (8 dimensions, L165-L174): PASS (pending M1 on L174 and m2 on L169).
- Algorithmacy synthesis (integrate / revise / set aside + 4 testable propositions): PASS.
- Open questions and scope boundaries: PASS.
- AI-drafting disclosure placeholder on L200: present for Roger sign-off.
- Theological neutrality (no theological verdict): PASS.

---

## 10. All Findings (Tagged with Location, Original Text, and Concrete Fix)

### CRITICAL (0)
None.

### MAJOR (2)

- **M1 (MAJOR: Citation / Source-Depth Over-Attribution)**
  - **Location:** `pipeline/04_MANUSCRIPT.md`, Line 153 and Line 174.
  - **Original text (L153):** `Hard-law enforcement is already active: Munoz and colleagues document the Chilean Supreme Court ruling in *Girardi v. Emotiv Inc.*, the first successful lawsuit against a consumer neurotechnology company for violating brain data privacy (Munoz et al., 2024).`
  - **Original text (L174):** `Proposes pairing caution against neuroexceptionalism with enforceable legal remedies, such as the Chilean ruling, and with closing the nonneural-proxy exclusions in California SB 1223 and Montana SB 163 (Future of Privacy Forum, 2025; Munoz et al., 2024).`
  - **Why:** `Munoz et al. (2024)` is `METADATA ONLY` (paywalled, no abstract); its title does not name Chile, the Chilean Supreme Court, or *Girardi v. Emotiv Inc.* The August 2023 Chilean Supreme Court ruling (*Girardi vs. EMOTIV*, ref. 93) is verified in the open-access full text of `Ruiz et al. (2024)` (`PMC11491849`), already in References.
  - **Concrete fix (L153):** `Hard-law enforcement is already active: in August 2023, Chile's Supreme Court granted a constitutional writ against a US-based home brain-computer interface company in *Girardi v. Emotiv* for accessing and storing private neural data, and Munoz and colleagues examine the effects of the first successful lawsuit against a consumer neurotechnology company for violating brain data privacy (Munoz et al., 2024; Ruiz et al., 2024).`
  - **Concrete fix (L174):** `Proposes pairing caution against neuroexceptionalism with enforceable legal remedies, such as the Chilean ruling, and with closing the nonneural-proxy exclusions in California SB 1223 and Montana SB 163 (Future of Privacy Forum, 2025; Munoz et al., 2024; Ruiz et al., 2024).`

- **M2 (MAJOR: Wrong Printed Page Pin for Messer, 2026)**
  - **Location:** `pipeline/04_MANUSCRIPT.md`, Line 157 and Line 159.
  - **Original text (L157):** `Lyreskog et al. omits a hyphen in its DOI and prints singular "Impact" for "Impacts" on page 70 (Lyreskog et al., 2023).`
  - **Original text (L159):** `Minor print typos occur in footnote 26 on page 5 ("Novel Neurotchnologies"), footnote 69 on page 13 (missing opening quotation mark), and body text on page 49 ("cognitive biases than limit") (Messer, 2026, pp. 5, 13, 49, 70-74).`
  - **Why:** Verified in `source/messer_2026.page-marked.txt`, Messer's entry for `Lyreskog et al.` appears on printed page 69, and none of the bibliographic slips cited on L157-L159 appear on page 70.
  - **Concrete fix (L157):** `Lyreskog et al. omits a hyphen in its DOI and prints singular "Impact" for "Impacts" on page 69 (Lyreskog et al., 2023; Messer, 2026, p. 69).`
  - **Concrete fix (L159):** `Minor print typos occur in footnote 26 on page 5 ("Novel Neurotchnologies"), footnote 69 on page 13 (missing opening quotation mark), and body text on page 49 ("cognitive biases than limit") (Messer, 2026, pp. 5, 13, 49, 69, 71-74).`

### MINOR (5)

- **m1 (MINOR: Quotation Punctuation, L27):**
  - **Original:** `data "about brain activity are becoming the latest commodity in what Shoshana Zuboff has termed 'surveillance capitalism.'" (Messer, 2026, pp. 2-3).`
  - **Fix:** Drop the inner period before the parenthetical citation: `data "about brain activity are becoming the latest commodity in what Shoshana Zuboff has termed 'surveillance capitalism'" (Messer, 2026, pp. 2-3).`

- **m2 (MINOR: Inconsistent Abstract Locator, L169):**
  - **Original:** `Calls for explicit clinical protocols for noisy decoders, false negatives, and surrogate risk-making (Clark et al., 2025).`
  - **Fix:** Add `Abstract` to match L107 and L196: `Calls for explicit clinical protocols for noisy decoders, false negatives, and surrogate risk-making (Clark et al., 2025, Abstract).`

- **m3 (MINOR: Reference List Spacing and Diacritics, L225-L229, L246, L250, L276):**
  - **Original:** Double blank lines at L225-L226 and L228-L229; stripped diacritics in `Munoz`, `Fernandez Sanchez` (L246), `Vastfjall` (L250), and `Aguera y Arcas` (L276).
  - **Fix:** Remove the extra blank lines at L226 and L229; optionally restore standard Latin diacritics (`Muñoz`, `Fernández Sánchez`, `Västfjäll`, `Agüera y Arcas`) in References and in-text citations.

- **s1 (MINOR: Style Intensifier, L131):**
  - **Original:** `Yet contextual integrity itself strains under a Möbius platform that acts simultaneously as wellness tool, workplace monitor, and data broker (Algorithmacy Lab, 2026h; Stark & Vanden Broeck, 2024).`
  - **Fix:** Delete `simultaneously` per `SUBSTACK_PROSE_MODEL.md`: `Yet contextual integrity itself strains under a Möbius platform that acts as wellness tool, workplace monitor, and data broker (Algorithmacy Lab, 2026h; Stark & Vanden Broeck, 2024).`

- **s2 (MINOR: Style Paragraph Density, L39, L113, L149):**
  - **Original:** 28 of 73 paragraphs exceed 115 words (mean 106.7 w/para vs. 47.5-66.3 in the 4 Substack book-review exemplars; mean 30.0 w/sent vs. 20-29 target).
  - **Fix:** Split the longest multi-topic paragraphs at natural subject shifts without detaching quotations from end-of-sentence pins: split L39 between DBS and BCI; split L113 between commercial privacy (Section 2.2) and workplace productivity (Section 3.1); split L149 between `Li et al. (2022)` and `Yuan et al. (2023)` / `Wang et al. (2026)`.

---

## 11. Unverified / Non-Full-Text Items

- **METADATA ONLY (paywalled or bot-blocked; cited strictly within verified title/metadata or Messer's own text):** `Gilbert et al. (2017)`, `Munoz et al. (2024)` (paywalled; fix M1 restricts attribution to title), `Naci & Owen (2022)`, `Peters et al. (2006)`, `Ramsay (2010)`, `Stark & Vanden Broeck (2024)` (Sage bot-blocked; core definitions verified via lab/Stage 2), `Zuboff (2019)` (HBS record).
- **ABSTRACT ONLY (verified via Europe PMC / Springer abstracts; cited strictly within abstract scope):** `Clark et al. (2025)`, `Etienne et al. (2020)`, `Gilbert et al. (2018)`, `Levy et al. (2014)`, `Li et al. (2022)`, `Pugh et al. (2018)`.
- **Unresolved print-release date for Messer (2026):** PDF abstract states 'First published online: November 2026'; Cambridge Core and Crossref record online publication December 11, 2026 and print 2027. Manuscript accurately cites online December 2026.

---

## 12. Items Needing Roger's Sign-Off

1. Replace `[Roger to state his own review and changes]` in the AI-drafting disclosure (L200).
2. Confirm how zero three-node integration endpoints at top parameter values in Waves 178, 183, 190, and 208 are framed (L93, L99, L123, L125, L190, L194).
3. Confirm retaining the naming notes for `cooption` (Wave 92) vs. `cooptation` and `idempotent integration` (Wave 190) vs. `idempotent interpretation` (L99, L121, L190).
4. Confirm keeping the adjective-to-condition alignment in the December 19, 2026 definitions marked as an unconfirmed interpretive reading (L17).
5. Confirm that the 6 `ABSTRACT ONLY` and remaining `METADATA ONLY` references are sufficient for Substack (full-text verification recommended if later submitted to a peer-reviewed journal).
6. Decide whether to split additional >115-word reconstruction paragraphs beyond the three multi-topic splits recommended in s2.
