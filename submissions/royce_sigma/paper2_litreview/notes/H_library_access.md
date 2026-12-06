# H. Sources read through Bentley library access (4 Dec 2026)

Written by hand. I read each source in Chrome, through Roger's logged-in Bentley EZproxy session
(`ezp.bentley.edu`) or the open repository copy. Every quotation below I matched against the copy
named. Working copies of the text are in the scratchpad (`src/run3/`: `scanlan.txt`, `oswald.txt`).
They are not kept here, because the sources are paywalled.

## Summary

| Target | Copy read | Result |
|---|---|---|
| Li & Ma 2026 | ScienceDirect HTML full text (proxy) | Read §5 in full, the rest by section headings and search. **Gap (a) holds.** Li & Ma propose a "Judge-as-Verifier" design. They do not name or critique verificationism. |
| Scanlan 2010 | Project MUSE HTML (proxy), pp. 178–199 | Read pp. 178–181 closely. The rest was searched. **F6 resolved:** "proved … cannot" is supported, but only for "the system of the 1905 paper". |
| Royce 1905 | AMS PDF scan (proxy), 63 pp. | **F7 resolved:** the quote is on *Trans.* p. **361**. The SEP's "387" is the 1951 reprint's page; Paper 1's "379" matches neither. **New F8:** the line 79 quote is not on p. 359. |
| Oswald 2018 | Royal Society HTML (open access) | "fettering" passage verbatim, §5(a) |
| Crootof et al. 2023 | Vanderbilt repository PDF (open in browser) | Pages 429–510 confirmed. Part IV lists nine roles, pp. 473–487. |
| Henderson 2025 | UBC repository PDF (open in browser) | Pages **415–473**, not 415–464; the PDF has 61 pages, not 51. Quote verbatim at p. 418, not PDF p. 4. |
| Sheffer 1908 | — | Not reached: Harvard thesis, not in the proxy databases. |
| Athey et al., AEA version | — | Not tried this pass |

## Li & Ma 2026

Li, Z., & Ma, Z. (2026). Algorithmic governance and individual justice: Navigating the tension
with the "Judge-as-Verifier" model in Chinese criminal justice. *International Journal of Law,
Crime and Justice*, 86, 100879. https://doi.org/10.1016/j.ijlcj.2026.100879

- **Method:** field research in 11 regions, with 29 practitioners (8 judges, 7 prosecutors,
  12 technical staff, 2 lawyers) (§1, methods paragraph).
- **What "verifier" means here.** The judge decides first, then checks the AI's output against
  that decision: "judges or other users of the systems will verify the outcomes of AI functions
  after they have independently made decisions on certain legal matters" (§5.3). The AI then
  generates reasoning where the two agree, or explains or "even debate[s]" where they differ
  (§5.3).
- The framework "recenters the judge as the primary reasoning agent" (§5, opening).
- It disaggregates a task into four stages: information acquisition, information analysis,
  decision selection and decision implementation. Judges "verify the AI's contribution at each
  stage against stage-specific criteria rather than evaluating a monolithic algorithmic output as
  a whole" (§5.2).
- It cites Fok & Weld (2024): explanations "do not enable verification of the proposed
  conclusion" (§5.1).
- **Bearing on Paper 2.** Li & Ma use "verifier" approvingly, as a name for a design. They neither
  name nor critique verificationism as an account of judgment. Their order is the reverse of the one
  Paper 1 attacks: the human generates and the machine's output is checked against the human's.
  That makes them a useful near case for Paper 2, not a prior statement of its thesis. It also
  shows the word "verifier" is already in use in judicial-AI design, so Paper 2 should say which
  sense it means.
- **Locators** are section numbers in the HTML version. There are no page numbers; the article is
  numbered 100879.

## Scanlan 2010

Scanlan, M. (2010). Sheffer's criticism of Royce's theory of order. *Transactions of the Charles
S. Peirce Society*, 46(2), 178–. https://doi.org/10.2979/tra.2011.46.2.178

- **MUSE metadata:** "Volume 46, Number 2, Spring 2010". Crossref gives volume 46, issue 2,
  first page 178, year 2010. The text runs past "[End Page 199]".
- p. 178: Sheffer "shows more generally that an unsymmetric order relation cannot be defined in
  the system of the 1905 paper based on the O-relation".
- p. 178: "In Sheffer's thesis we have an interesting example of a student disproving an important
  feature of his mentor's theory."
- p. 181: "Sheffer's objection is that the antecedent-consequent relations of the elements of the
  ∑-system are not uniquely determined by the principles or 'postulates' of the system. They only
  arise when an element is 'chosen' as the origin of the ordering in terms of —<."
- p. 181: Scanlan quotes Sheffer (thesis, p. 169): the assertions "introduce into the ∑-system the
  relation of asymmetry by giving to the element 'y', the modulus, a pre-eminence over the other
  terms of this triadic O-relation". This is Scanlan's quotation of Sheffer; the thesis itself was
  not read.
- **Bearing on Paper 1 line 134.**
  - "Proved … cannot" is supported, but for the 1905 Σ-system, not for "a symmetric relation" in
    general. Paper 1's "solely in terms of a symmetric relation of incompatibility" is close if it is
    read as the O-relation of that system.
  - Scanlan p. 181 supports Paper 1's next sentences: the asymmetry enters only with a chosen origin.
    This is the strongest source for Paper 1's agential reading, and is worth citing at that point.
- **Paper 1's bib entry is wrong.** `scanlan2011sheffer` in `references.bib` gives vol. 47,
  pp. 202–212, 2011. The record is vol. 46(2), Spring 2010, pp. 178–. Pages 202–220 are Pratt's
  "The Politics of Disjunction" in the same issue, per run 2. Flagged F9.
- **Not verified:** the thesis title Paper 1 gives ("A Program of Philosophy Based on Modern
  Logic"). Scanlan's reference list in my saved copy is truncated before "S".

## Royce 1905

Royce, J. (1905). The relation of the principles of logic to the foundations of geometry.
*Transactions of the American Mathematical Society*, 6(3), 353–415.
https://doi.org/10.1090/s0002-9947-1905-1500718-9. The Crossref title has "Relation"; Paper 1's
text and GEMINI_BRIEF say "Relations".

- **Line 132 quote.** Read on p. 361 (PDF p. 9):

  > "The outcome of our discussion will show that, while logical relations can be indifferently
  > stated as O-relations, or stated as F-relations, or (when once addition, multiplication, and
  > negation have been defined) can be stated in terms of equivalence, the F-relations are the only
  > natural means of expressing the geometrical ordinal relations. … In fundamental meaning all
  > these relations spring from a common root."

  - Pp. 379 and 387 of *Trans.* do not carry it: I read both, §§61–66 and §§86–89.
  - Royce's *Logical Essays* (1951) reprints the paper at pp. 379–441 (JSL review record,
    10.2307/2266272). That is an offset of 26, so *Trans.* p. 361 is reprint p. 387, the page the
    SEP cites. Paper 1's "p. 379" is the reprint's first page.
- **The ellipsis drops a contrast.** Paper 1's "…" cuts "the F-relations are the only natural means
  of expressing the geometrical ordinal relations". Royce is saying the two notations are
  interchangeable for logic but not for geometry. Paper 1's gloss ("F-relations are symmetrical
  O-relations written in another notation") holds for logical relations. The same page also says
  the F-relation "follows immediately from, and is equivalent to, an O-relation" "so long as
  'obverses' … exist".
- **Line 79 quote** ("the logical relation *par excellence*… the relation between 'yes' and
  'no'…", cited p. 359): **not on p. 359.** I read pp. 356–361 in part, and it was not there.
  Royce 1913 (*Principles of Logic*) is a candidate, not checked. Flagged F8.

## Oswald 2018

*Phil. Trans. R. Soc. A* 376(2128), 20170359. §5(a), "Fettering discretion and algorithms":

> "A public body whose staff come to rely unthinkingly upon an algorithmic result in the exercise of
> discretionary power could be illegally 'fettering its discretion' to an internal 'home-grown'
> algorithm, or be regarded as delegating decision-making illegally to an externally developed or
> externally run algorithm, or having pre-determined its decision by surrendering its judgement."

The next sentence cites Hildebrandt's "judgmental atrophy". The article is numbered 20170359, so
cite it by section, not by page.

## Crootof, Kaminski & Price 2023

*Vanderbilt Law Review* 76(2), 429–510. The last page is printed p. 510 (PDF p. 83). The table of
contents (pp. 430–431) lists Part IV, "The Role of the Human in the Loop", at p. 473, with nine
roles:

| Role | Page |
|---|---|
| A. Corrective (error, situational, bias correction) | 474 |
| B. Resilience | 478 |
| C. Justificatory | 478 |
| D. Dignitary | 480 |
| E. Accountability | 482 |
| F. Stand-In | 484 |
| G. Friction | 484 |
| H. "Warm Body" | 485 |
| I. Interface | 487 |

Part III, "What Regulators Get Wrong: The 'MABA-MABA Trap'", begins at p. 460. Only the table of
contents, abstract and last page were read; the role sections themselves were not.

## Henderson 2025

*UBC Law Review* 58(2), Article 5, pp. 415–473. Page 474 is blank, and the PDF has 61 pages.

- p. 418: "It follows that AI-assisted decisions involve some degree of human oversight or
  engagement during the decision-making process beyond mere cursory approval, which may vary
  significantly." This is footnote 17, which cites Crootof et al. 2023.
- Gemini gave "415–464" and "51 PDF pp.", which are both wrong, and placed the quote on PDF p. 4.
  It is on PDF p. 5.
