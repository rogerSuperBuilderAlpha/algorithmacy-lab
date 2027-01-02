# Stage 5 Audit and Red-Team Report: Tanaka (2026), Body of Wisdom

## Verdict and Summary

- **Verdict:** REVISE
- **Counts:** 0 CRITICAL, 1 MAJOR, 3 MINOR
- **Project:** `/workspace/tanaka-body-of-wisdom-review/`
- **Mode:** Book review of Shogo Tanaka, *Body of Wisdom: The Embodied Dimensions of Life* (Cambridge University Press, online edition December 10, 2026, CC BY-NC-ND 4.0; `source/` kept local)
- **Manuscript audited:** `pipeline/04_MANUSCRIPT.md`, "Embodied Wisdom Under Algorithmacy" (SHA-256 prefix `0390506d`, confirmed)
- **Input hashes confirmed:** `00_BRIEF.md` (`5f088216`), `01_DECONSTRUCTION.md` (`26f983ba`), `02_RESEARCH_SYNTHESIS.md` (`b86f582a`), `03_ALGORITHMACY_ANALYSIS.md` (`41ab104f`), `03b_OUTLINE.md` (`a9b543db`), `HANDOFF_01.md` (`86dc61ae`), `HANDOFF_02.md` (`f33f37fe`), `HANDOFF_03.md` (`919bbd16`), `HANDOFF_04.md` (`7e38e12d`)
- **Designated text verified:** `source/tanaka_2026_body_of_wisdom.page-marked.txt` (276 page markers; offset `printed page = PDF page - 14` confirmed across PDF p. 15 = printed p. 1 through PDF p. 275 = printed p. 261)
- **Algorithmacy Lab commit verified:** `1e41b0c3` on `rogerSuperBuilderAlpha/algorithmacy-lab` (all 9 paths and all cited numerical results verified live via GitHub API)

The manuscript is substantively sound, faithful to Tanaka across all ten parts of the monograph, exact on all 53 quotations and all 9 lab studies, 33:33 in APA 7 reference parity with all 24 non-lab DOIs resolved live, compliant with Roger's December 19 theory definitions, strict on attributing every LLM claim to Tanaka with zero AI-mind or organizational-mind assertions, byte-identical to Schwitzgebel's `06_FINAL.md` disclosure, and clean on `clean_prose.py --inspect` (0 flagged). One MAJOR editing and scope-note defect at L141 (a duplicated phrase plus an omission of Limanowski 2022's metadata-only status) and three MINOR prose/punctuation/count fixes at L45, L91, and L97-L99 require revision before acceptance.

---

## Findings

### CRITICAL (0)

None. Zero fabricated citations, DOIs, or page numbers; zero substantive claims built on NOT READ or METADATA ONLY sources; zero AI-mind or organizational-mind claims.

### MAJOR (1)

#### M1: Doubled phrase and scope-note omission of Limanowski (2022) (L141, Section 4)

- **Location:** `pipeline/04_MANUSCRIPT.md`, L141, final sentence (Section "What Algorithmacy Takes, Revises, and Leaves Open").
- **Original text:**
  > One plain scope note bounds the secondary literature: while Tanaka's monograph and core cognitive, philosophical, and platform studies were read in full, sixteen secondary references rest strictly on published abstracts for sixteen secondary references and attribute to them only what those abstracts report (Chemero, 2023; Clark & Toribio, 1994; Collins, 2010; Fuchs, 2012; Gallagher, 2005; Goldman & de Vignemont, 2009; Harnad, 1990; Heyes & Catmur, 2022; Hohwy, 2016; Krueger, 2013; Mandelkern & Linzen, 2024; Montero, 2010; Pavlick, 2023; Peters et al., 2006; Stark & Pais, 2020; Watkins & Stark, 2018).
- **Why MAJOR:** First, an editing slip duplicates the phrase "sixteen secondary references" (`rest strictly on published abstracts for sixteen secondary references`). Second, the binary contrast (`read in full` versus the 16 abstract-based entries) omits Limanowski (2022), which `02_RESEARCH_SYNTHESIS.md` (S45) records as metadata-only (cited on L23 solely as the work Tanaka engages on p. 68 and on L57 to correct Tanaka's p. 248 misspelling "Limanowsky"), leaving the false implication that Limanowski (2022) was read in full.
- **Exact revision (re-verified, no dashes, no tool/access jargon):**
  > One plain scope note bounds the secondary literature: while Tanaka's monograph and core cognitive, philosophical, and platform studies were read in full, sixteen secondary references rest strictly on published abstracts and attribute to them only what those abstracts report (Chemero, 2023; Clark & Toribio, 1994; Collins, 2010; Fuchs, 2012; Gallagher, 2005; Goldman & de Vignemont, 2009; Harnad, 1990; Heyes & Catmur, 2022; Hohwy, 2016; Krueger, 2013; Mandelkern & Linzen, 2024; Montero, 2010; Pavlick, 2023; Peters et al., 2006; Stark & Pais, 2020; Watkins & Stark, 2018), and Limanowski (2022) is cited solely to record Tanaka's page 68 engagement and correct his page 248 reference spelling.

### MINOR (3)

#### m1: Choppy one-sentence micro-paragraphs forming a negation setup (L97-L99, Section 3)

- **Location:** `pipeline/04_MANUSCRIPT.md`, L97-L99 (subsection "Table 7.1, Large Language Models, and Why Algorithmacy Is Not Legibility").
- **Original text:**
  > When coworkers, clinicians, or writers coordinate through a deployed LLM, the practical governance problem is not settling whether the software possesses a living body.
  >
  > The practical problem is specifying intent under asymmetric control and interpreting variable outputs idempotently across updates.
- **Why MINOR:** Two consecutive one-sentence micro-paragraphs (24 words and 16 words, each with trailing whitespace) split a single point into a negation-setup pair (`is not settling... The practical problem is...`) inside a section whose surrounding paragraphs average 113 words. Merging both sentences into one clean sentence appended to L95 removes both the micro-paragraph break and the negation setup without changing the claim.
- **Exact revision:** Delete L97-L99 (and the blank lines around them) and append the following single sentence to the end of L95:
  > When coworkers, clinicians, or writers coordinate through a deployed LLM, the practical governance problem is specifying intent under asymmetric control and interpreting variable outputs idempotently across updates rather than settling whether the software possesses a living body.

#### m2: Quotation-mark comma placement inconsistency (L91, Section 3)

- **Location:** `pipeline/04_MANUSCRIPT.md`, L91 (subsection "Table 7.1, Large Language Models, and Why Algorithmacy Is Not Legibility").
- **Original text:**
  > Its left column, "Knowledge of objective designation", captures the symbolic, representational, deconstructive assumptions of literacy, while its right column, "Knowledge of familiarity", captures the ostensive, sensemaking assumptions of oracy (Tanaka, 2026, p. 189).
- **Why MINOR:** Places commas outside closing quotation marks (`",`), whereas the rest of the manuscript follows APA 7 American-style punctuation inside closing quotation marks (e.g., L19, L23).
- **Exact revision:**
  > Its left column, "Knowledge of objective designation," captures the symbolic, representational, deconstructive assumptions of literacy, while its right column, "Knowledge of familiarity," captures the ostensive, sensemaking assumptions of oracy (Tanaka, 2026, p. 189).

#### m3: Internal count mismatch in Section 2 opener (L45, Section 2)

- **Location:** `pipeline/04_MANUSCRIPT.md`, L45 (Section "Internal Seams, Omitted Bridges, and the LLM Grounding Slip").
- **Original text:**
  > Reading Tanaka's monograph alongside cognitive science, social phenomenology, and philosophy of physics exposes eight structural tensions that define where his arguments hold and where they fray.
- **Why MINOR:** L45 announces "eight structural tensions," but L47-L57 enumerate seven structural seams/tensions (1: representation, L47; 2: motor learning, L49; 3: DDD minimal self, L51; 4: institutional scale gap, L53; 5: LLM symbol-grounding debate, L55; 6 and 7: "Two final seams" in Chapter 8 and the Epilogue, L57, followed by one minor bibliographic slip). Replacing "eight" with "several" corrects the arithmetic and follows `STYLE_GUIDE.md` L173 against unnecessary count announcements.
- **Exact revision:**
  > Reading Tanaka's monograph alongside cognitive science, social phenomenology, and philosophy of physics exposes several structural tensions that define where his arguments hold and where they fray.

---

## Check 1: Quotation Verification (53 Total: 52 Tanaka + 1 Stark & Vanden Broeck)

All 53 double-quoted strings in the body were checked verbatim against `source/tanaka_2026_body_of_wisdom.page-marked.txt` (printed page = PDF page - 14, verified) and `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt` (L784-785, p. 16). Every quotation is **VERIFIED**. Standard APA 7 nested single-quote conversion (for double quotes inside Tanaka's text) and terminal period placement outside parenthetical citations are exact. Zero wrong pins, zero lowercase sentence starts, and zero altered quotations were found.

| # | Line | Source & Pin | Excerpt (opening words) | Status | Access |
| --- | --- | --- | --- | --- | --- |
| Q01 | L13 | Tanaka (2026, pp. 2-3) | "great reason" (p. 3) | VERIFIED | FULL TEXT |
| Q02 | L13 | Tanaka (2026, p. 2) | "This radical reevaluation challenges..." | VERIFIED | FULL TEXT |
| Q03 | L13 | Tanaka (2026, p. 3) | "The great reason is an embodied wisdom..." | VERIFIED | FULL TEXT |
| Q04 | L15 | Tanaka (2026, p. 29) | "A body image consists of a system..." | VERIFIED | FULL TEXT |
| Q05 | L15 | Tanaka (2026, p. 24) | "When a motor skill is incorporated..." | VERIFIED | FULL TEXT |
| Q06 | L15 | Tanaka (2026, p. 39) | "The more skills 'I' acquire..." | VERIFIED | FULL TEXT |
| Q07 | L19 | Tanaka (2026, p. 40) | "In contemporary phenomenology, this sense..." | VERIFIED | FULL TEXT |
| Q08 | L19 | Tanaka (2026, p. 41) | "Thus, the minimal self that is embedded..." | VERIFIED | FULL TEXT |
| Q09 | L21 | Tanaka (2026, pp. 52-63) | "floating" (pp. 54-63) | VERIFIED | FULL TEXT |
| Q10 | L21 | Tanaka (2026, p. 63) | "In contrast to the sense of agency..." | VERIFIED | FULL TEXT |
| Q11 | L21 | Tanaka (2026, p. 64) | "The last point to be added in updating..." | VERIFIED | FULL TEXT |
| Q12 | L23 | Tanaka (2026, p. 72) | "body-in-the-brain" | VERIFIED | FULL TEXT |
| Q13 | L23 | Tanaka (2026, p. 72) | "Bodily movements are always embedded..." | VERIFIED | FULL TEXT |
| Q14 | L23 | Tanaka (2026, p. 73) | "In short, being-in-the-world from..." | VERIFIED | FULL TEXT |
| Q15 | L23 | Tanaka (2026, p. 83) | "The embodied self realizes 'I think of Me'..." | VERIFIED | FULL TEXT |
| Q16 | L23 | Tanaka (2026, p. 84) | "Cartesian Cogito must also be embodied..." | VERIFIED | FULL TEXT |
| Q17 | L25 | Tanaka (2026, p. 97) | "The mark test signifies a crucial turning..." | VERIFIED | FULL TEXT |
| Q18 | L25 | Tanaka (2026, p. 98) | "Their visual perspective remains literally..." | VERIFIED | FULL TEXT |
| Q19 | L25 | Tanaka (2026, p. 106) | "This also explains why the face is the last..." | VERIFIED | FULL TEXT |
| Q20 | L27 | Tanaka (2026, p. 116) | "Whether a single person or plural persons..." | VERIFIED | FULL TEXT |
| Q21 | L29 | Tanaka (2026, p. 119) | "Therefore, understanding another person..." | VERIFIED | FULL TEXT |
| Q22 | L29 | Tanaka (2026, p. 125) | "In short, we use embodied interactions..." | VERIFIED | FULL TEXT |
| Q23 | L29 | Tanaka (2026, p. 132) | "In contrast, intercorporeality traces back..." | VERIFIED | FULL TEXT |
| Q24 | L31 | Tanaka (2026, p. 138) | "In the context of interpersonal and social..." | VERIFIED | FULL TEXT |
| Q25 | L31 | Tanaka (2026, p. 146) | "However, this mind reading is not necessarily..." | VERIFIED | FULL TEXT |
| Q26 | L33 | Tanaka (2026, p. 161) | "Extending Merleau-Ponty's view, we can say..." | VERIFIED | FULL TEXT |
| Q27 | L33 | Tanaka (2026, p. 163) | "The meaning of the narrative is co-shaped..." | VERIFIED | FULL TEXT |
| Q28 | L33 | Tanaka (2026, p. 171) | "To recognize the mutual entanglement of..." | VERIFIED | FULL TEXT |
| Q29 | L35 | Tanaka (2026, p. 173) | "Therefore, we can say that in this case..." | VERIFIED | FULL TEXT |
| Q30 | L35 | Tanaka (2026, p. 185) | "The central idea in embodied cognition is..." | VERIFIED | FULL TEXT |
| Q31 | L35 | Tanaka (2026, p. 188) | "World-enacted representation is not internal..." | VERIFIED | FULL TEXT |
| Q32 | L37 | Tanaka (2026, p. 189) | "Knowledge of objective designation" | VERIFIED | FULL TEXT |
| Q33 | L37 | Tanaka (2026, p. 189) | "Knowledge of familiarity" | VERIFIED | FULL TEXT |
| Q34 | L39 | Tanaka (2026, pp. 195-196) | "spoken speech" (p. 195) | VERIFIED | FULL TEXT |
| Q35 | L39 | Tanaka (2026, pp. 195-196) | "speaking speech" (p. 196) | VERIFIED | FULL TEXT |
| Q36 | L39 | Tanaka (2026, p. 195) | "In other words, LLMs are the sophisticated..." | VERIFIED | FULL TEXT |
| Q37 | L39 | Tanaka (2026, p. 195) | "They operate exclusively within the realm..." | VERIFIED | FULL TEXT |
| Q38 | L39 | Tanaka (2026, p. 196) | "The missing link here is the living body..." | VERIFIED | FULL TEXT |
| Q39 | L39 | Tanaka (2026, p. 196) | "When we read a text or converse with an AI..." | VERIFIED | FULL TEXT |
| Q40 | L41 | Tanaka (2026, p. 204) | "There is an embodied knowing that holds..." | VERIFIED | FULL TEXT |
| Q41 | L41 | Tanaka (2026, p. 212) | "The existential leap thus passes through..." | VERIFIED | FULL TEXT |
| Q42 | L41 | Tanaka (2026, p. 231) | "What unites quantum measurement and..." | VERIFIED | FULL TEXT |
| Q43 | L41 | Tanaka (2026, p. 236) | "It becomes what it is in the encounter..." | VERIFIED | FULL TEXT |
| Q44 | L47 | Tanaka (2026, p. 34) | "action-oriented representations" | VERIFIED | FULL TEXT |
| Q45 | L47 | Tanaka (2026, pp. 78, 184-189) | "world-enacted representation" (p. 188) | VERIFIED | FULL TEXT |
| Q46 | L49 | Tanaka (2026, p. 36) | "To reach the autonomous stage of motor..." | VERIFIED | FULL TEXT |
| Q47 | L51 | Tanaka (2026, pp. 52, 59-65) | "floating" (pp. 54-63) | VERIFIED | FULL TEXT |
| Q48 | L57 | Tanaka (2026, p. 248) | "Limanowsky" (verified printed slip) | VERIFIED | FULL TEXT |
| Q49 | L75 | Tanaka (2026, pp. 24-39, 173) | "I can" (p. 39) | VERIFIED | FULL TEXT |
| Q50 | L77 | Stark & Vanden Broeck (2024, p. 16) | "a Möbius-like topology with no inside or outside" | VERIFIED | FULL TEXT |
| Q51 | L91 | Tanaka (2026, p. 189) | "Knowledge of objective designation" | VERIFIED | FULL TEXT |
| Q52 | L91 | Tanaka (2026, p. 189) | "Knowledge of familiarity" | VERIFIED | FULL TEXT |
| Q53 | L95 | Tanaka (2026, pp. 195-196) | "spoken speech" (p. 195) | VERIFIED | FULL TEXT |

---

## Check 2: References, Parity, and Live DOI Verification

- **1:1 Parity:** 33 in-text reference keys matched to 33 reference entries in both directions (0 uncited references, 0 missing entries).
- **APA 7 §9.8 & §9.45:** Strict alphabetical order (0 order errors); full author and editor lists with 0 occurrences of "et al." in the reference list; plain hyphens in all page ranges.
- **Tanaka year ruling:** Cited consistently as `Tanaka (2026)` across all 90 in-text citations and L213, with the December 10, 2026 online edition date and the PDF copyright-page 2027 printed slip explained at L5.
- **Limanowski (2022) verification:** Corrected from Tanaka's p. 248 spelling "Limanowsky" to `Limanowski, J. (2022). Enacting proprioceptive predictions in the rubber hand illusion. *Frontiers in Human Neuroscience*, 16, Article 839890. https://doi.org/10.3389/fnhum.2022.839890` and verified live via `doi.org` CSL-JSON (HTTP 200). Cited on L23 solely as the work Tanaka engages on p. 68 and on L57 for the spelling correction (zero independent content claim built on it; scope-note wording addressed in M1).
- **Live DOI resolution:** All 24 non-lab DOIs resolved live with HTTP 200 via Crossref API or `doi.org` CSL-JSON content negotiation. Standing verified entries (Watkins & Stark 2018; Stark & Pais 2020; Reyna & Brainerd 2023; Stark & Vanden Broeck 2024; Peters et al. 2006) match verified metadata exactly.
- **Algorithmacy Lab (2026a-2026i):** Settled citation form with commit `1e41b0c3` and exact repository paths; all 9 paths verified live.

| Ref Line | Reference Key | In-Text Count | Live Verification | Stage 2 Access Depth |
| --- | --- | --- | --- | --- |
| L151 | Algorithmacy Lab (2026a) | 4 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L153 | Algorithmacy Lab (2026b) | 4 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L155 | Algorithmacy Lab (2026c) | 4 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L157 | Algorithmacy Lab (2026d) | 4 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L159 | Algorithmacy Lab (2026e) | 2 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L161 | Algorithmacy Lab (2026f) | 5 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L163 | Algorithmacy Lab (2026g) | 2 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L165 | Algorithmacy Lab (2026h) | 1 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L167 | Algorithmacy Lab (2026i) | 5 | VERIFIED (GitHub `1e41b0c3`) | FULL TEXT (lab repo) |
| L169 | Bender & Koller (2020) | 1 | VERIFIED (Crossref 200) | FULL TEXT |
| L171 | Chemero (2023) | 3 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L173 | Clark & Toribio (1994) | 2 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L175 | Coelho Mollo & Millière (2026) | 2 | VERIFIED (doi.org CSL 200) | FULL TEXT |
| L177 | Collins (2010) | 2 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L179 | Faye & Jaksland (2021) | 2 | VERIFIED (Crossref 200) | FULL TEXT |
| L181 | Fuchs (2012) | 2 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L183 | Gallagher (2005) | 2 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L185 | Goldman & de Vignemont (2009) | 2 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L187 | Harnad (1990) | 2 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L189 | Heyes & Catmur (2022) | 2 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L191 | Hohwy (2016) | 3 | VERIFIED (Crossref 200) | ABSTRACT ONLY |
| L193 | Krueger (2013) | 2 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L195 | Limanowski (2022) | 2 | VERIFIED (doi.org CSL 200) | METADATA ONLY (biblio only; see M1) |
| L197 | Mandelkern & Linzen (2024) | 2 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L199 | Montero (2010) | 5 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L201 | Overgaard & Michael (2015) | 1 | VERIFIED (doi.org CSL 200) | FULL TEXT |
| L203 | Pavlick (2023) | 3 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L205 | Peters et al. (2006) | 5 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L207 | Reyna & Brainerd (2023) | 6 | VERIFIED (doi.org CSL 200) | FULL TEXT |
| L209 | Stark & Pais (2020) | 4 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |
| L211 | Stark & Vanden Broeck (2024) | 4 | VERIFIED (doi.org CSL 200) | FULL TEXT |
| L213 | Tanaka (2026) | 90 | VERIFIED (doi.org CSL 200) | FULL TEXT |
| L215 | Watkins & Stark (2018) | 4 | VERIFIED (doi.org CSL 200) | ABSTRACT ONLY |

---

## Check 3: Coverage, Upstream Fidelity, and Lab Grounding

- **Monograph coverage:** Matches Stage 1's coverage log across all ten parts: Introduction (L13), Chapter 1 (L15-L17), Chapter 2 (L19-L21), Chapter 3 (L23), Chapter 4 (L25-L27), Chapter 5 (L29-L31), Chapter 6 (L33), Chapter 7 including Table 7.1 and LLMs (L35-L39), Chapter 8 (L41), and Epilogue (L41), plus Acknowledgments compilation history (L45).
- **Upstream fidelity:** Faithful to `01_DECONSTRUCTION.md`, `02_RESEARCH_SYNTHESIS.md`, `03_ALGORITHMACY_ANALYSIS.md`, and `03b_OUTLINE.md`. No concessions, citations, quotations, or analytical moves were dropped in restyling.
- **Lab grounding:** All 9 studies (`2026a` through `2026i`) were checked against `FINDINGS.md`, `README.md`, and `results/summary.json` at commit `1e41b0c3`. Every reported four-decimal mean, percentage, and correlation matches the repository data exactly (`2026a` means computed across 5 gates; `2026b` alpha_c <= 0.0063 and XOR 100.0% at 0.70/0.80; `2026c` legibility means; `2026d` intent-specification means; `2026e` opacity means; `2026f` XOR synchronous 90.5% vs 5.9% vs 78.2%; `2026g` 0.0% vs 35.9%; `2026h` Spearman -0.3841, RGI 0.1562 and -0.1321; `2026i` four modes and scaling runs to 24 units). All lab findings are labeled in-silico on small Boolean networks with explicit empirical validation gaps, zero wave labels, and zero triad-exit recommendations.

---

## Check 4: Theory Fidelity and LLM-Section Ruling

- **December 19 definitions (L61-L63):** Exact match to `/workspace/academia-research-pipeline/ARCHITECTURE.md` L423-L429 across all three modes (oracy, literacy, algorithmacy), their competencies, interpretive moves/stance, records of thought, and three parallel conditions (phenomenological, cognitive, coordinative), framed with people as subjects.
- **Numeracy model (L63, L83-L87, L131, L135):** Uses Peters et al. (2006) and Reyna & Brainerd (2023) rather than Ong's media-evolution theory.
- **Algorithmacy is not legibility (L9, L63, L89-L93):** Explicitly stated and operationalized against Tanaka's Table 7.1 and `Algorithmacy Lab (2026c)`.
- **Möbius citation (L63, L77, L105):** Exact three-entry form `(Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018)`, with no page pins on Stark & Pais (2020) or Watkins & Stark (2018) and all three entries present in References.
- **Cooptation framing (L105):** Explicitly framed as Roger's own theoretical proposal (`I propose organizing cooptation across four basic modalities... This four-modality framework is my own theoretical proposal`).
- **LLM-section ruling (PASS):** Closely audited L9, L39, L55, L95-L99, L133, and L135. Every position Tanaka takes on LLMs (statistical "spoken speech," lack of living body, human body providing grounding) is attributed strictly to Tanaka (`Tanaka argues`, `In his view`, `Tanaka concludes`, `Tanaka frames`). Surrounding debate positions are attributed strictly to Bender & Koller, Harnad, Chemero, Coelho Mollo & Millière, Pavlick, and Mandelkern & Linzen. Roger's voice makes zero claims that any AI understands, knows, feels, or has a mind, and L9 and L71 explicitly rule out machine consciousness, artificial sentience, and organizational minds.

---

## Check 5: Faithfulness and Adversarial Red-Team (Ranked Objections)

The exegesis is fair to Tanaka's hedges across all chapters (e.g., noting his balanced necessary-condition wording on p. 36 before flagging his p. 37 tightening, acknowledging his clinical synthesis in Chapter 2, and bounding the critique in L141 to his institutional and AI horizon). The strongest objections a critical reviewer would raise, ranked by damage:

1. **Scope-fairness objection (Medium):** A phenomenologist could object that Tanaka's monograph is a philosophy-of-mind and clinical-phenomenology study rather than an organization-theory treatise, so faulting him for lacking an institutional or platform-governance mechanism asks the book for a different project. **Answer already in text / strengthening option:** L141 already concedes this scope boundary cleanly; no change required unless Roger wants to note in Section 2 that Tanaka himself invites the institutional and AI comparison by invoking social power (Ch. 6) and LLMs (Ch. 7).
2. **Boolean-model transfer objection (Medium):** A skeptical cognitive scientist or organization theorist could argue that 3-node to 6-node Boolean networks evaluated via PyPhi are too abstracted from human sensorimotor timing (*Ma*) or real corporate platforms to support analogical claims about clock-speed mismatch or cooptation modalities. **Answer already in text:** L71, L111, and L141 explicitly flag the wide empirical validation gap, restrict `phi` strictly to causal irreducibility, and cite `Algorithmacy Lab (2026h)`'s null accountability correlations. No claim overreaches.
3. **Abstract-only secondary literature objection (Low-Medium):** Relying on published abstracts for 16 secondary references (and bibliographic metadata for Limanowski 2022) limits the depth of the counter-literature in Section 2 (e.g., Montero 2010, Collins 2010, Hohwy 2016, Krueger 2013). **Answer / fix:** Fixing M1 makes the scope note accurate and transparent without overstating what was read.

---

## Check 6: Prose Hygiene (Reported Separately)

- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`: **0 flagged** (`total_flagged: 0`, exit 0, length 55,821 chars).
- **Em dashes / en dashes / spaced hyphens:** 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes (4 `--` occurrences are markdown table separator `| --- |` on L118 only).
- **Body bold:** 0 bold spans in body prose.
- **Formulaic "not X, but Y":** 0 outside direct quotations.
- **Title subtitle:** None (`# Embodied Wisdom Under Algorithmacy`). Colons in H2 headings (`L11`, `L59`) are permitted under `STYLE_GUIDE.md` L207 and L214.
- **Doubled phrases / typos:** 1 doubled phrase at L141 (logged as **M1**); 0 lowercase sentence starts; 1 quotation-comma inconsistency at L91 (logged as **m2**).

---

## Check 7: Substack Style Match (Reported Separately)

Checked against `/workspace/review-style-corpus/STYLE_GUIDE.md`, `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8), same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`, and `score_review.py`:

- **Body word count (`score_review.py`):** **6,391 words** (target band 6,190 to 7,171; median 6,573) -> **IN BAND**.
- **Authorial "I" rate (`score_review.py`):** **2.66 per 1,000 words** (target band 0.14 to 2.75; median 1.22) -> **IN BAND**. Note that `score_review.py` includes quoted `'I'`/`my` inside Tanaka's passages and the Disclosure; Roger's actual authorial `I`/`my` appears only 6 times before Disclosure (0.94 per 1,000 words).
- **Other `score_review.py` band metrics:** `avg_sentence_words` 25.5 (band 23.8-29.7), `avg_paragraph_words` 113.4 (band 91.2-125.6), `headings` 10 (band 9-17), `citations_per_1000w` 28.79 (band 26.01-32.16), `hedges_per_1000w` 1.88 (band 1.37-4.36), `rather_than_per_1000w` 3.13 (band 1.62-3.72), `semicolons_per_1000w` 9.23 (band 4.8-11.72) -> **100.0% band score**.
- **MAJOR style checks:** 0 ordinal chains, 0 editorial "we" outside quotations, 0 praise or grading adjectives about the source, 0 process narration, 0 choppy imperative openings, 0 grading endings, 0 "Below, I" roadmaps, 0 third-person "Roger Hunt's," 0 tool/file/access/audit jargon in body or headings.
- **MINOR style checks:** 0 rhetorical questions, 0 front-loaded "Because"/"When" sentences over 40 words in Roger's voice (L27's non-quoted clause is 18 words), 0 repeated "X is the practice of" nominal definitions. Two minor style/structure items flagged above: L97-L99 split one-sentence negation setup (**m1**) and L45 mismatched count announcement (**m3**).

---

## Check 8: Disclosure

- **Result:** **PASS (byte-identical)**.
- Compared `pipeline/04_MANUSCRIPT.md` L147 against `/workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md`.
- Exact length: **312 bytes**, SHA-256 prefix **`619be834`**, zero AI-assistance prefix.

---

## Sign-Off Items for Roger (Not Defects)

1. **Disclosure paragraph:** Confirm standard 312-byte disclosure at L147.
2. **Figures 1-3:** Confirm whether original Figures 1-3 will be added before Substack publication (`score_review.py` notes missing Figure 1-3 captions; not required by `00_BRIEF.md`; `source/` stays local under CC BY-NC-ND 4.0).
3. **Cooptation framing:** Confirm four-modality cooptation proposal (threat, blackmail, inspiration, reason) at L105-L111.
4. **Secondary-source scope note:** Confirm reliance on published abstracts for 16 secondary references (plus bibliographic-only citation of Limanowski 2022) after M1 is applied.
5. **Tanaka (2026) year ruling:** Confirm citing the December 10, 2026 open-access Cambridge Core edition as 2026 while noting the PDF copyright-page 2027 printed slip at L5.

## Unverified Items

None among cited works. All 33 references (24 DOIs + 9 Algorithmacy Lab paths at commit `1e41b0c3`) and all 53 quotations were verified directly. (The three Japanese-language Kimura monographs listed as S46-S48 in Stage 2 are not cited in the manuscript.)
