# Citation audit: references_raw.bib

3 Dec 2026. No draft exists yet, so the in-text cross-check (skill steps 1–2) applies to
SYNTHESIS.md only. Every source named there is either in the .bib or marked as a lead in §7.

## Metadata (step 3)

Each entry was fetched as a BibTeX record from doi.org (Crossref or DataCite). I compared its title,
first author, year and venue by eye against the intended paper in notes/A–D. Fetching the record
from its DOI guarantees the fields match the record; the check that matters is that the DOI points
to the intended paper.

| Status | Entries |
|---|---|
| **Verified** (record matches the intended paper) | All 39 |
| **Mismatch** | None |
| **Not found** | None |

Notes on individual entries:

| Key (as fetched) | Note | Action |
|---|---|---|
| Salloch_2024 | Agent D could not confirm the DOI (truncated record). The DOI resolved, and the title matches. | Resolved. |
| arXiv 2312.09390 (Burns), 2310.13548 (Sharma), 2203.02155 (Ouyang) | The fetched records are arXiv preprints (2023, 2023, 2022). The notes cite the published venues (ICML 2024, ICLR 2024, NeurIPS 2022). | Roger to choose which version to cite. Not changed. |
| arXiv 2112.11471 (Lai) | Preprint. The FAccT 2023 version has a different title. | Cite the version actually read (arXiv v1). |
| arXiv 2501.07913 (Kolt) | Preprint. "Notre Dame Law Review 101, forthcoming" has no record. | Keep as preprint. |
| Hicks_2024 | A correction notice exists: 10.1007/s10676-024-09785-3 (Crossref). | Read the correction before citing. |
| arXiv keys (`https://doi.org/10.48550/...`) | DataCite uses the URL as the key. | Rename keys when the draft starts. Formatting only. |

**Not in the .bib, because they have no DOI record:** the Canada Directive, the EU AI Act, GDPR
and WP251. Add them as @misc entries from the official pages when they are cited.

## Retraction and correction check

I queried Crossref for notices updating the load-bearing sources: Schoeffer 2025, Fok & Weld 2024,
Green 2022, Omar & AlAhmad 2026, Schemmer 2023, Vasconcelos 2023, Hicks 2024, Sarkar 2024 and
Graves 2022. There were no retractions. The only notice is the Hicks 2024 correction above.

## Quotations (step 4)

| Source | Quote (start) | Copy checked | Result |
|---|---|---|---|
| Schoeffer et al. 2025 | "the human needs to adhere to AI recommendations if and only if…" | arXiv 2304.08804, p. 2 | Verbatim |
| Schoeffer et al. 2025 | "last line of defense against AI failures" | arXiv, p. 1 | Verbatim |
| Irving et al. 2018 | "A human may be unable to judge whether…" | arXiv 1805.00899, p. 2 | Verbatim |
| Irving et al. 2018 | "The winner is the agent who said the most useful true thing" | p. 3 | Verbatim |
| Irving et al. 2018 | "whether humans are sufficient judges is an empirical question" | p. 15 | Verbatim |
| Bowman et al. 2022 | "accepting only answers that the model gives consistently…" | arXiv 2211.03540, p. 3 | Verbatim; the agent gave pp. 2–3 |
| Askell et al. 2021 | "those who deploy an AI will need to take responsibility…" | arXiv 2112.00861, p. 5 | Verbatim |
| Fok & Weld 2024 | "explanations are only useful to the extent that…" | arXiv 2305.07722, p. 1 | Verbatim (arXiv copy; journal pages not checked) |
| Fok & Weld 2024 | "judgmental tasks, where no demonstrable (i.e., verifiable) solution may exist" | arXiv, p. 9 | Verbatim |
| Fok & Weld 2024 | "most tasks fundamentally do not allow easy verification" | arXiv, p. 1 | Verbatim |
| Fok & Weld 2024 | "It is impossible to know if one's reliance is…" | arXiv, p. 7 | Verbatim |
| Canada Directive | "The final decision must be made by a human…"; "Humans review the decisions or recommendations…" | tbs-sct.canada.ca, page dated 2025-06-24 | Verbatim |
| Omar & AlAhmad 2026 | "…is an epistemological requirement because…" | Europe PMC full text, § "Comparison with mainstream explainable AI approaches" | Verbatim |
| Omar & AlAhmad 2026 | "Oversight is therefore not merely a technical safeguard…" | Europe PMC full text | Verbatim |
| Omar & AlAhmad 2026 | No mention of Royce; "verify claims" step present | Europe PMC full text | Confirmed |

**Unreachable for hand-checking this session:** the EU AI Act and GDPR on EUR-Lex (bot challenge);
publisher PDFs from ACM, Wiley and Springer (blocked). Every other quotation in notes/A–D was
recorded by an agent and has not been checked by me.

---

# Run 2 (4 Dec 2026): Gemini leads, new leads, legal texts

## How Gemini's report held up (agents E–G; details in notes/E–G)

| Section | Records | Quotes and numbers | Main errors |
|---|---|---|---|
| Q1–Q3 (E) | 18 confirmed, 5 corrected, 0 not found | 20 verbatim (4 with a wrong page), 3 differ | Ferrario *does* cite Peirce (§3.1, pp. 7–8). The de Souza "verify any claim" sentence is Claude's quoted verdict, not the authors' instruction. The Stader "p. 15" quote is spliced from pp. 14–15. Grozdanovski's venue, year and DOI were all wrong. Two DOIs were wrong (Goshu & Ridwan, Papyshev). Gemini's Sheffer wording is stronger than its sources. |
| Q4–Q5 (F) | 20 confirmed, 4 corrected, 0 not found | 15 verbatim, 6 differ, 3 not checked | Athey et al.: the α = 1 point is a post-proof remark that the principal "may not prefer a better E", not Proposition 1 itself. The Lebovitz quote joins the abstract to the Discussion. Khan's p-values compare debate with consultancy, not naive. Wen's audit calls its own evidence "only partial". |
| Q6–Q7 (G) | All traced or marked | See the Paper 1 table in SYNTHESIS §6 | Gemini wrongly put r = .01 in Pyae's abstract. The "~90% retained" figure is not in any source (nearest: a 0.87 mode of a similarity index). Lee & See never use "continuum". |

Gemini fabricated no source: every lead resolved to a real record. Its errors are in locators, in
splicing quotes together, and in readings that go further than the source. **Treat every Gemini
quote as unchecked until it is matched against the text.**

## Metadata

I fetched 67 BibTeX records from doi.org (DataCite for the arXiv DOIs). All 67 resolved and none
failed. Each title, first author and year was compared against notes/E–G. I wrote 11 @misc or
@article entries by hand for works with no DOI: Wentworth 2022, Chandna et al. 2026, Crootof et
al. 2023, Huq 2020, Henderson 2025, the SEP Royce entry, the AI Act, Reg. 2026/1744, GDPR, WP251rev.01
and the Canada Directive. references_raw.bib now holds 117 entries; the run-1 copy is backed up in
the scratchpad.

**Entries needing attention:**

| Entry | Issue | Action |
|---|---|---|
| Athey 2020 (AEA and NBER w26673) | Two versions are fetched. Only the NBER copy was read; the AEA one is paywalled. | Cite the AEA version, with locators from the NBER copy marked as such, or cite NBER |
| Parrish 2022 single-turn (ACL LNLS DOI and arXiv 2204.05212) | Duplicate versions | Keep the ACL Anthology version |
| Abiri 2026 (arXiv 2607.24391 and 10.1017/cfl.2026.10044) | Preprint and published versions | Keep the published version if cited |
| Henselmans 2026 (arXiv 2609.05088 and 10.65701/…) | Duplicate versions | Not cited. Gemini's "cites Dewey" claim was not found |
| Dell'Acqua "Cybernetic Teammate" (NBER w33641 and Org Sci 2026) | Two versions | Only the NBER copy was read |
| Lewis 1916 | The title holds an HTML entity (`&#931`) for Σ | Fix the key and title when drafting |
| Langer et al. | Crossref year 2024 (online); the journal header reads (2025) 35:1 | Cite 2025, 35(1), Article 1 |
| Binns | The record year is 2020 (online); the issue is 16(1) 2022 | Cite 2022 |
| Ferrario | The record year is 2025 (online 15 Dec 2025); the issue is 36(1) 2026 | Cite 2026 |
| Crootof et al., Henderson | Page ranges unverified (blocked) | **Resolved 4 Dec (library pass):** Crootof 429–510; Henderson 415–473 (Gemini had 415–464) |
| Smith 2019, Romele 2019 | Record only; Gemini's quotes from them unchecked | Do not quote without reading |

**Retraction and correction check (Crossref `updates:` filter, 4 Dec):** none found for Langer
2024/25, Athey 2020, Lebovitz 2022, Torrecilla-Pinero 2026, Ferrario 2025/26, Scanlan 2010, Oswald
2018, Binns 2020/22, de Véricourt & Gurkan 2026 or Papyshev 2025. arXiv-only works (Pyae, Zhu,
Khan) cannot be checked this way.

## Quotations hand-checked in run 2 (✓ = I matched it against the copy named)

| Source | Quote (start) | Copy and locator | Result |
|---|---|---|---|
| Pyae 2026 | "treats trust and verification as endpoints of a single continuum…" | arXiv 2607.24761v1, §I, p. 1 | ✓ verbatim |
| Pyae 2026 | "The implicit assumption, carried into subsequent literature on user oversight…" | §II.A, p. 2 | ✓ |
| Pyae 2026 | "r = .01, 95% CI [−.15, +.17]" | §I p. 1 and §IV.B | ✓ |
| Pyae 2026 | "Creative ideas were verified by … 36.6%, and only 8.5% reported rarely verifying" | §IV.E (two-column text layer) | ✓ |
| Pyae 2026 | "M_diff = 0.88, 95% CI [0.69, 1.08], t(152) = 8.88, p < .001, Cohen's d = 0.72" | §IV.D | ✓ |
| Lee & See 2004 | "highly trusted automation may be monitored less frequently"; "a cycle of greater trust leading to less vigilant monitoring" | In-press manuscript (OSU CSEL copy), manuscript pp. 21, 24; "continuum" absent | ✓ (manuscript pages, not journal pages) |
| Dell'Acqua et al. 2023 | "The mode of average retainment is approximately 0.87" | HBS WP 24-013 (MIT Sloan copy of SSRN PDF), Appendix C | ✓ |
| Zhu et al. 2026 | "Verifiability does not follow accuracy. Post-training and model scaling…" | arXiv 2604.04418v2, §1, p. 2 | ✓ |
| Zhu et al. 2026 | "the FP score of Tulu3.1-8B drops from 0.717 at SFT to 0.602 after DPO" | §7.1, p. 6 | ✓ |
| Zhu et al. 2026 | "Neither stylistic rephrasing nor calibrated linguistic confidence improves verifiability" | §1, p. 2 | ✓ |
| Khan et al. 2024 | "judge accuracy decreases as consultants are more persuasive" | arXiv 2402.06782v4, §1, p. 2 | ✓ |
| Wentworth 2022 | "among problems for which verification is easy, verification is easier than generation"; "The verification problem is uncomputable" | Alignment Forum post | ✓ |
| Sun et al. 2024 | "the observation that evaluation is easier than generation [34, 46]" | arXiv 2403.09472v2, §1; [46] is Naor, "Evaluation may be easier than generation" | ✓ |
| Saunders et al. 2022 | "Evaluation is not always easier than generation." | arXiv 2206.05802v2, p. 19 | ✓ |
| Athey et al. 2020 | "even if α = 1 and there is goal congruence, the principal may not prefer a better E…" | NBER w26673 | ✓ (NBER, not AEA) |
| Langer et al. 2025 | "effective human oversight equals effective error detection in combination with an effective intervention" | FreiDok VoR PDF, §2 | ✓ |
| WP251rev.01 | "meaningful, rather than just a token gesture … authority and competence to change the decision" | Primary PDF, p. 21 | ✓ |
| Reg. 2026/1744 | "2 December 2027 … Article 6(2) and Annex III … 2 August 2028 … Article 6(1) and Annex I" | Publications Office text, Art. 1 amending Art. 113(c) | ✓. Every "Article 14" in it refers to Reg. 2019/1020 |
| Torrecilla-Pinero 2026 | "The system may inform, recommend, or flag; it may not decide." | Springer PDF, §4.1, p. 16 | ✓ |
| Goshu & Ridwan 2026 | "position human oversight as verification of outputs and exception handling…" | Journal PDF, p. 195 | ✓ |
| Ferrario 2026 | "an orientation rooted in the pragmatist tradition"; cites Peirce 1940 | Springer PDF, §3.1 | ✓ |
| de Souza et al. 2026 | "researchers should treat AI-3 outputs as structured finding aids…" | arXiv 2606.04152, §4; inside "Claude's verdict" | ✓ (misattributed by Gemini) |
| Scanlan 2010 | "disproves the claim of his teacher Josiah Royce that he had shown how to define an asymmetric order relation…" | Abstract (OpenAlex) | ✓ abstract only |
| SEP Royce (2026) | "His student, Henry Sheffer challenged this conclusion"; "apart from Royce's own there is currently no such treatment available" | SEP notes (note 13) and §3 | ✓ |
| Graves 2024 | "Josiah Royce's pragmatic philosophy of interpretive community" | Abstract (OpenAlex) | ✓ abstract only |

Every other quotation in notes/E–G was recorded by an agent and has not been checked by me.

### Library pass, 4 Dec (Bentley EZproxy, or open repository in the browser; notes/H)

| Source | Quote (start) | Copy and locator | Result |
|---|---|---|---|
| Li & Ma 2026 | "judges or other users of the systems will verify the outcomes of AI functions after they have independently made decisions…" | ScienceDirect HTML, §5.3 | ✓ |
| Li & Ma 2026 | "verify the AI's contribution at each stage against stage-specific criteria rather than evaluating a monolithic algorithmic output as a whole" | §5.2 | ✓ |
| Scanlan 2010 | "shows more generally that an unsymmetric order relation cannot be defined in the system of the 1905 paper based on the O-relation" | Project MUSE HTML, p. 178 | ✓ |
| Scanlan 2010 | "They only arise when an element is 'chosen' as the origin of the ordering" | p. 181 | ✓ |
| Royce 1905 | "logical relations can be indifferently stated as O-relations… In fundamental meaning all these relations spring from a common root." | AMS scan, p. 361 | ✓ (Paper 1 cites p. 379) |
| Royce 1905 | "the logical relation *par excellence*…" (Paper 1 line 79) | Not on p. 359 | ✗ not located |
| Oswald 2018 | "A public body whose staff come to rely unthinkingly upon an algorithmic result…" | Royal Society HTML, §5(a) | ✓ (was unverified) |
| Henderson 2025 | "beyond mere cursory approval, which may vary significantly" | Repository PDF, p. 418 | ✓ (Gemini: PDF p. 4) |
| Crootof et al. 2023 | Nine roles A–I; last page 510 | Repository PDF, pp. 430–431, 510 | ✓ (table of contents only) |

### Run 3 (reviews), 4 Dec: quotations new in paper2/v3/main.tex

Checked by hand. The copies are in `scratchpad/src/` (runI_A, runI_B, runI_C, runI_DE, run2, run4), except where the copy column says browser or Consensus. I then ran a script that matched each new quotation string against those local copies. It found 37 of 60; the 23 it missed are 7 search-query strings and the 16 non-local rows marked † below.

| Source | Quote (start) | Copy and locator | Result |
|---|---|---|---|
| Naor 1996 | "a class of distributions where efficient learning with an evaluator is possible…" | archive.org copy, introduction (page mapping unverified) | ✓ |
| Christiano et al. 2018 | "performing decomposition is strictly easier than solving the task without the aid of X" | arXiv v1, p. 7 | ✓ |
| Burns et al. 2023 | "about half of the performance gap between the two models" | arXiv v1, p. 3 | ✓ |
| Irving et al. 2018 | "an arbitrary polynomial time algorithm"; "DEBATE = PSPACE" | arXiv, §2.2, p. 5 | ✓ |
| Irving et al. 2018 | "judges are modeled as limited but free of error" | p. 22 | ✓ |
| Brown-Cohen et al. 2023 | "are actually false"; "by requiring that the provers compete" | arXiv v1, p. 2 (and p. 10 for "partially addresses") | ✓ |
| Kirchner et al. 2024 | "an instance of a legibility tax"; "with known ground truth answers" | arXiv v2, pp. 3, 2 | ✓ |
| Chandna et al. 2026 | "(question, answer A, answer B, argument) without the story…"; "the only setting we analyzed"; 88.6%/86.4% | ICLR blogpost HTML | ✓ |
| Bainbridge 1983 | "physical skills deteriorate…"; "develops only through use and feedback…" | scan, p. 775 | ✓ |
| Bainbridge 1983 | "riding on their skills…"; "at some meta-level"; "The human monitor has been given an impossible task" | scan, p. 776 | ✓ |
| Passi & Vorvoreanu 2022 | "Over time users get complacent"; "last line of defense" | MSR PDF, p. 13; cover | ✓ |
| de Véricourt & Gurkan | "permanently remains unsure about whether the machine is better or not" | ESMT WP 22-02, p. 4 (PDF p. 5) | ✓ |
| Sterz et al. 2024 | "(a) sufficient causal power…(d) fitting intentions for their role" | PDF p. 1 = p. 2495 | ✓ |
| Sterz et al. 2024 | "does not mention the system's input at all" | PDF p. 10 = p. 2504 | ✓ |
| Ouyang et al. 2022 | "a team of 40 contractors"; "agree with each-other 72.6 ± 1.5%" | arXiv, pp. 2, 8 | ✓ |
| Khan et al. 2024 | "experts arguing for the incorrect answer can lie more easily" | arXiv PDF p. 17 | ✓ |
| Khan et al. 2024 | "Inference-time debate is ineffective for self-improvement…" | App. C.2, PDF p. 31 | ✓ |
| Kenton et al. 2024 | "to also include mathematics, coding, logic…"; "in extractive QA tasks with information asymmetry…" | arXiv v2, p. 1 | ✓ |
| AI Act Art. 14(4) | (b) automation bias; (d) "not to use…disregard, override or reverse"; "as appropriate and proportionate" | Publications Office Cellar text | ✓ |
| CJEU C-634/21 | "where a third party…draws strongly…" (para. 40); "a preparatory act", "circumventing Article 22" (para. 61) | Curia/EUR-Lex English text | ✓ |
| Vaccaro et al. 2024 | "both the human and the AI system make a complete decision…"; ">95%"; g = −0.23, −0.27 | nature.com PDF, pp. 2295, 2297 | ✓ |
| Bucinca et al. 2021 | no-AI participants better when AI wrong (paraphrase); "update" condition | arXiv, 188:10–11, 188:7 | ✓ |
| Schemmer et al. 2023 | "the human makes a decision, then receives AI advice" | arXiv, p. 6 | ✓ |
| Horvitz 1999 | "users may often wish to complete or refine an analysis provided by an agent" | OCR scan, p. 160 | ✓ |
| Dewey 1938 | "The way in which the problem is conceived decides…" | archive.org OCR, p. 108 (header checked) | ✓ (OCR; page images not seen) |
| Zhu, Lu et al. 2026 † | "Effective oversight design must exploit situations where verification is easier"; "understand, judge, verify the AI's solution"; "not in co-owning the generative process, but in evaluating outcomes"; "authority over top-level objectives" | Consensus full text, first 57% (§§1, 3, 5) | ✓ |
| Koskinen 2024 † | "Not everything scientists do can be double-checked"; Durán & Formanek "not compatible with the necessary trust view" | Consensus full text, §§2, 6 | ✓ |
| Haselager et al. 2024 † | "An RM provides a medical expert not with suggestions…" | Cambridge Core HTML via proxy, abstract | ✓ |
| Wagner 2019 † | "as a basic rubber-stamping mechanism…"; "Amount of time which the individual human operator…" | Wiley HTML in browser (4 Dec). The section-heading locator is the agent's, not checked | ✓ |
| Rothstein Cohen 2026 † | "supervision is structured as a post-hoc review…"; "at the stages where they could actually shape outcomes"; "from problem definition" | Consensus record, abstract only | ✓ abstract |
| Baum et al. 2026 † | "exercised before the agent acts, by specifying the normative agenda…" | Consensus/PhilArchive, abstract only | ✓ abstract |
| Dorst & Cross 2001 † | "the co-evolution of problem/solution spaces" | ScienceDirect abstract via proxy | ✓ abstract |

Not used because not verified: Henderson's XAI claim (F17); Goldman (F36); "unengaged augmentation" (F30); the Leike chip example (F32); Wentworth's security point (F33); "9 of 10" (F19); Kirchner 80→60 (F23); Collins's "finished answers" (Lit3).
