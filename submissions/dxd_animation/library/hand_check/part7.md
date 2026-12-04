# S7 hand-check, run 7 (`dxda-lib-2026-12e`), lead (Opus 5.5), 2026-12-04

Method, every card: `tools/quote_check.py KEY` against the held text layers (after adding pdftotext reading-order layers, `.ro.txt`, for the two-column PDFs: hur, zhou, xiao, sun, ploetzner, and the Spaces-store ACM PDF for zhu, copied in with sha256 and a provenance note); every remaining miss read by eye; the decisive loci for each direction call checked by hand with whitespace and hyphenation joined; the "What the paper uses it for" section read in full against PAPER_v3 §1, §6 (P0, P4b, P5) and §7.

## Batch 1 (S5 writer batch 1; S6 verifier: 7 corrected, 1 yes)

Quote check after reading-order layers: 218 found, 4 found-partial, 24 not-found. All 24 misses read by eye: 20 are the card's own notes in quotation marks or section headings (xiao loci note, zhu text-layer note, zacks section heading), not quotations of the source; the Hur miss ("We define choice commitment … decision over time", p. 950) is split by footnote marker "1" across the column and is verbatim; zhu's earlier misses were the two-column layout layer and all resolve against the PDF reading-order layer (3 found-nospace).

| key | read_depth | decisive loci hand-checked | verdict | note for the review |
|---|---|---|---|---|
| hur2026converting | full_text | F(1, 1198) = 0.05, p =.820 (Study 5b secondhand); d range; p. 950 definition | index | order moves commitment (behaviour) not liking; null when the search is someone else's; outcome is commitment, not choice |
| zhu2026just | full_text | "maintain correctness across all conditions"; no statistics in §5 | index | ratings/workload only; clause-boundary pauses are themselves welcomed → PAPER §7.4 clause-break control is an active treatment |
| sun2026when | full_text (arXiv v1) | "Presentation format showed no reliable effect" (p. 18, line-joined); "over-interpreted" (p. 43) | index | timing null, underpowered; content wording moves adoption not accuracy; CHI EA ≡ arXiv study [unverified] — cite the arXiv text |
| xiao2025streaming | full_text (arXiv v2) | "(Unaware of Change)"; "does not enhance" | index | operator sets stream rate for compute; untested assumption that pace above reading speed does not matter cuts against a strong R23 |
| epstein2015search | full_text (PMC HTML) | "only the order of the search results was varied"; 45.0% vs 36.3% | index | order moves stated vote preference; the bias-aware shifted more — against label-only remedies |
| zacks2009segmentation | full_text (NIH author manuscript, PMC) | "cuts, by themselves, do not cause"; 92.8; F = 42.43 | index | content changes, not cuts, make boundaries; display medium modulates segmentation; no page numbers (section loci) |
| zhou2025thoughtful | full_text (arXiv) | "We did not find statistical evidence supporting our hypothesized effects" (line-joined) | index | display style moves ratings; no acceptance outcome; speed-specific hypotheses unsupported |
| ploetzner2021when | full_text | d = 2.33; "rather limited" (attributed to earlier meta-analyses) | index | animation wins for motion, static for arrangement: display choice depends on what must be seen |

Verdicts: 8 index, 0 hold. No card text changed at S7.

## Batch 2 (S5 writer batch 2; S6 verifier: 5 corrected)

Quote check: 99 found, 0 problems. Decisive loci hand-checked with lines joined: Rayner "do not markedly undermine text understanding" (p. 27); Harvey F = 32.33, t = 4.78; Kang F = 33.48; Masson F = 5.42 and "could produce even better comprehension" (p. 273); Berney g = 0.309, −0.120, 0.226, 59.3%.

| key | read_depth | verdict | note for the review |
|---|---|---|---|
| rayner2016so | full_text | index | narrows P0: at normal rates, losing look-back and preview barely hurts understanding; costs come from rate and lost sentence-end pauses |
| harvey2018reading | full_text | index | supports the display arm on inference, but static was also reader-paced (pace and visibility confounded) |
| kang1989reading | full_text (OCR) | index | against display form (52–57%, n.s.), for rate (confounded with time); preference moved without comprehension (P5a's shape) |
| masson1983conceptual | full_text (OCR) | index | sentence-end pauses improved comprehension at equal word time; Masson's untested suggestion that clause breaks could help more bears on §7.4's clause-break control |
| berney2016does | full_text (HTML, section loci) | index | small, heterogeneous animation effect (g = 0.226); system pacing helped, learner control did not → no support for H5, between-study only |

**Schotter discrepancy, resolved by reading the primary.** Rayner et al. (2016, p. 18) retell Schotter et al. (2014) as "75% accuracy" against "around 50% accuracy—chance performance". Schotter et al.'s own text gives 84% (normal reading, with a regression) against 71% (trailing mask, no regression; b = −0.75, z = 4.03, p < .001), and, in the speculative ambiguous-sentence discussion, 84% against 56% (p. 1224). The Rayner retelling matches neither. Neither PAPER_v3 nor COURSE_v3 cites these figures (grep for "75%", "50%": no hits), so no fix is owed in the papers; cite Schotter directly, never through Rayner. Note kept on the Rayner card.

**Lead decisions on the verifier's items.** (1) Schotter: as above. (2) Berney Table A1 pacing labels: left [unverified] on the card; the review cites only the Table 3 values and the between-study limit. (3) Bétrancourt & Tversky (2000) wording: goes to the review as a check Roger owes before PAPER §3.1 quotes it (the original is not held). (4) H2 clause-break control: goes to the review as a design fix (Masson p. 273; Zhu loci 17–18).

Verdicts: 5 index, 0 hold.

## Batch 3 (S5 writer batch 3; S6 verifier: 5 corrected)

Quote check: 143 found, 3 found-partial, 15 not-found before ligature mapping. Every Inderst miss is the working paper's font encoding (… = fi, ¤ = ff, ¢ = ffi, ‡ = fl); with that map applied, 35 of 35 quotations are found, and the 3 remaining "misses" are the card's own note fragments. The one Peters miss is a card note. Decisive loci hand-checked with lines joined: Berger "no clear overall patterns" (p. 12); Marusich "Exploratory results" heading; Benk "significantly lowered their thresholds" (text, contradicted by Fig. 3 per S6); Peters "small tendency to worsen" (p. 10); Inderst "crucially depends" (p. 21).

| key | read_depth | verdict | note for the review |
|---|---|---|---|
| berger2026beyond | full_text (arXiv v2) | index | low d′ across 10 datasets; the gain came from a procedure (independent judgment first), not a display; explanations gave no clear d′ pattern → raises the bar for P5b |
| marusich2026human | full_text (arXiv v1) | index | explanations raised reliance without accuracy; discrimination result exploratory; explanation arms also streamed (display confound) |
| benk2026same | full_text (arXiv v1) | index | design moves c with d′ fixed → supports scoring c; do not cite the over-time threshold claim (text and Fig. 3 disagree) |
| peters2025interacting | full_text (corrected version) | index | one-time scepticism instruction did not help; a 90→75% accuracy drop went unnoticed in self-reported trust → supports passive notices adding nothing; does not test P4a's staged cue |
| inderst2012competition | full_text (2011 working paper; WP pages) | index | rival formal account of the triad; disclosure lowers commissions but can lower efficiency and the adviser's information investment (Prop. 7) even with symmetric sellers; customer is a rational Bayesian, so opacity is assumed away |

**Lead decisions on the verifier's items.** Marusich second-author form stays [unverified] on the card (not cited in either paper yet). Peters correction date rests on the PDF; acceptable for a card, check the publisher page before any citation. Benk over-time claim: not to be cited. Index rebuild: S8.

Verdicts: 5 index, 0 hold.

## Batch 4 (F27; S6 verifier: 4 corrected)

Quote check: 98 found, 3 found-nospace, 3 found-partial, 12 not-found. Every miss read: Yildirim's 9 are ligature renderings (U+FFFD; with ligatures mapped, 27 of 27 found); Erlei's and Biswas's are the cards' own notes on line-end hyphens and page breaks, or quotations split across a page break whose halves the verifier found on each page. Numbers hand-checked: Erlei 12.5% (Table 2 layout line 478); Hale "The buyer was AI." (p. 4); Biswas Table 9 β = 0.041, "n.s. effect: 𝑝 = .414" (p. 18, per-page layer; the italic-maths characters defeat a plain grep on the full layer).

| key | read_depth | verdict | note for the review |
|---|---|---|---|
| hale2026ai | full_text (arXiv v1) | index | not a test of P6: one human per dispute (buyer always GPT-4o); joint gains marginal (p = .056), impasse unchanged |
| erlei2022for | full_text (ACM, CC BY) | index | shapes the P6 design, not its direction: measure acceptance first (12.5% chose the AI delegate), count failed deals, do not assign counterparts |
| yildirim2023investigating | full_text (arXiv copy, version [unverified]) | index | P7 premise narrowed: guidelines used after testing and for teaching and persuasion; no comparison condition |
| biswas2026belief | full_text main text (arXiv v1) | index | supports P4c's premise (updating at 0.52 of the Bayesian step) but tests neither announced nor unannounced within-task change; within-person carry-over not detected (p = .414) |

**Lead decisions.** (1) Biswas instructions on OSF: leave [unverified]; the review cites Biswas only for the updating rate. (2) Erlei: the review uses it for P6's design, not as counter-evidence to P6's direction. (3) Hale and Biswas versions: cite as arXiv preprints, or check the published text first.

Verdicts: 4 index, 0 hold.

## Batch 5 (F29; S6 verifier: 2 corrected)

Quote check: 70 found, 2 not-found; both misses are the Lachman card's own note on decoded punctuation (· for ’; ´ and µ for quotation marks), not quotations. Decisive loci hand-checked: Lachman PDF p. 27 "scale presence to match importance", p. 36 "negotiates with the site-based agent" and "how much it wanted to reveal about its user", p. 45 citation of Gonzalez 1996 (decoded layer, lines joined; S6 also checked against page images); Jaiswal "it is good or bad for a particular decision, task and reader" (Conclusion).

| key | read_depth | verdict | note for the review |
|---|---|---|---|
| lachman1997animist | full_text (this copy; one page, "Overview of Thesis", apparently missing) | index | narrows PAPER l. 115 and both precedent lists; no user study or decision measure; GuardDog a proposed study only; a person set sender priorities by hand in the Genie sketch (p. 34) |
| jaiswal2026decision | full_text | index | static charts only, a framework with no data; the reader appears as an input and a test of fit, so the final novelty clause survives with less margin: it holds on "competencies a person needs to decide" and "intermediary" |

Verdicts: 2 index, 0 hold. Review §5 amended for both S6 points.
