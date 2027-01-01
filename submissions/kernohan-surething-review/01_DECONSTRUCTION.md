# Stage 1 Deconstruction: Kernohan (2026), Reasoning about risk and the Sure-thing Postulate

Project: /workspace/kernohan-surething-review/
Mode: book-review (a single journal article reviewed for a Substack audience), full effort
Stage: 1 (Deep Reader)
Prepared: December 31, 2026 (ET)

Label key: QUOTE marks verbatim source wording with its page. SOURCE marks a statement drawn from the source or its metadata. LAB marks material read from rogerSuperBuilderAlpha/algorithmacy-lab. INFERENCE marks a reading or computation by Stage 1. PROPOSAL marks a suggestion for later stages.

Formatting note: The article prints en dashes in page ranges and in the running header, and curly quotation marks. To keep this file free of dashes, every quotation below is taken from a span that contains no dash, and curly quotation marks and apostrophes inside quoted spans are rendered as straight ones. Formulas and table contents are transcribed from the rendered PDF page images and labeled VISUAL TRANSCRIPTION. Quotations are checked by script against the page-marked text, with whitespace and line-break hyphenation normalized, and confirmed on the page images where the extracted text mangles symbols.

Method note: Structural reading came first, then interpretive reading. This file stops before criticism. Evaluation belongs to Stage 2 (Research) and Stage 3 (Algorithmacy Theorist).

## 1. Bibliographic Record

SOURCE: Kernohan, A. (2026). Reasoning about risk and the Sure-thing Postulate. *Economics & Philosophy*, 1-19. Advance online publication. https://doi.org/10.1017/S0266267126100868

- SOURCE: Author: Andrew Kernohan, Dalhousie University, Canada (p. 1). ORCID 0000-0001-5330-6183 in Crossref. The biography on p. 19 describes him as an independent scholar affiliated with the Department of Philosophy at Dalhousie University.
- SOURCE: Journal: Economics & Philosophy, Cambridge University Press, First View, pp. 1-19, published online November 20, 2026. No volume or issue is assigned. ISSN 0266-2671 (print), 1474-0028 (electronic).
- SOURCE: Dates printed on p. 1: received September 25, 2025; revised August 7, 2026; accepted August 24, 2026.
- SOURCE: License: Creative Commons Attribution 4.0 International (CC BY 4.0), stated on p. 1.
- SOURCE: Keywords (p. 1): decision theory; defeasible reasons; subjective preferences; rational choice; Allais paradox.
- SOURCE: Reviewed version: the complete First View version of record, 19 PDF pages. PDF page equals printed page for pp. 1-19.
- SOURCE: Crossref record and the Cambridge landing page agree on title, author, pages 1-19, date November 20, 2026, and license.

### Source File Hash Checks

| File | SHA-256 | Role |
| --- | --- | --- |
| source/kernohan_2026_surething.pdf | f3d26725114f37b22ed2cf61c8f67e980bb163829819a4ef26879f0204c8ed79 | Primary source; all 19 pages rendered with pdftoppm and viewed |
| source/kernohan_2026_surething.page-marked.txt | 85ca08d31feb696fdf566dea754e6b5e72e71712aa2a4d8f174be25992e80b77 | Page locator and quotation base |
| source/cambridge_fulltext.txt | b26cf77073e78e63e4cbd082814d9aa76872d8b672c998adb5fb452a64885bc3 | Supplied text copy; table descriptions checked and found unreliable |
| source/cambridge_landing.html | ec33d26dc7bf74fb08ba81ab3b16a8b26a0cad3c0226c31c79ef3aefad1e1233 | Metadata |
| source/crossref_10.1017_s0266267126100868.json | 8ca01130d61acb52415a8f895de17a6d92960b2cc78e891b5a69ad44f27f3174 | Metadata |
| pipeline/00_BRIEF.md | f2873567c4377e2ce5cecfeba45b3640aed7f29a09e13cf08e24b16cbc20f1c8 | Brief |

### Known Issues

- SOURCE: The page-marked text renders the union sign as "[" in several places (p. 7, p. 14, p. 15, p. 16, p. 17, p. 18) and the membership sign as "2" in Table 1 (p. 3). The images show ∪ and ∈.
- SOURCE: Grey shading that carries information in the tables is absent from the extracted text.
- SOURCE: cambridge_fulltext.txt replaces each table with an accessibility description. Section 7 records where those descriptions are wrong.
- INFERENCE: All 19 pages were rendered at 130 dpi for reading and at 300 dpi for table crops. Shading was also checked by sampling pixel colors in the 300 dpi renders.

## 2. Coverage Log

| Unit | Pages | Read |
| --- | --- | --- |
| Title, author, dates, abstract, keywords | p. 1 | yes |
| Opening introduction (unnumbered) | pp. 1-2 | yes |
| Section 1. Independence, the Allais gambles and the sure-thing assumption | pp. 2-4 | yes |
| Section 2. Contemporary financial analysts examine the Allais gambles | pp. 4-8 | yes |
| Section 3. Choices between lotteries and preferences between possible outcomes | pp. 8-12 | yes |
| Section 4. Defeasible reasons and lotteries over preference-ranked outcomes | pp. 12-14 | yes |
| Section 5. Summary statistics and Savage's Sure-thing Postulate | pp. 14-19 | yes |
| Section 6. Conclusion | p. 19 | yes |
| Acknowledgements (with funding statement) | p. 19 | yes |
| References | p. 19 | yes |
| Author biography and citation line | p. 19 | yes |
| Tables 1-15 | pp. 3, 5, 8, 9, 11, 12, 13, 15, 16, 17, 18 | yes, from images |
| Footnotes 1-4 | pp. 6, 7-8, 17, 18 | yes |

Counts: 19 of 19 pages; 6 of 6 numbered sections plus the unnumbered introduction; 15 of 15 tables; 4 of 4 footnotes; 10 of 10 references. No figures appear in the article.

## 3. Structural Reading and Outline

### 3.1 Classification

SOURCE: A peer-reviewed journal article in decision theory and philosophy, single authored, argumentative rather than empirical. It uses constructed lottery examples and summary statistics computed from them.

### 3.2 What the work is about as a whole

SOURCE: The abstract states that Savage's normative model is deficient because the Sure-thing Postulate ignores information in lotteries, that modes and medians are available as defeasible reasons, and that cases where appeals to modes and medians conflict with the postulate show it to be implausible and undermine Savage's arguments for subjective expected utility theory and for Bayesian subjective probabilism (p. 1).

QUOTE: "My aim in this paper is to tease out the role of the Sure-thing Postulate in preventing the weighing of statistical features of distributions in rational choice and to show why Savage's overly strong postulate is implausible." (p. 2)

### 3.3 Outline in order

1. SOURCE: Introduction (pp. 1-2). Financial analysts weigh means, standard deviations and correlations. Modern decision theory instead treats expected subjective utility as the single statistic that decides choices between gambles. Kernohan quotes Savage's question about why the range, variance and skewness should not join the expected value, and Savage's answer that the sure-thing principle yields a function whose expected value controls choices (p. 2).
2. SOURCE: Section 1 (pp. 2-4). Independence assumptions in axiomatic models, citing Hausman (2011) on choices between sure outcomes. The Allais gambles G1 to G4 and the 1952 choices of G1 over G2 and G4 over G3. Savage's normative reading and his lottery realization with 100 tickets, Table 1, with area B (tickets 1 to 11) and area not-B (tickets 12 to 100). Savage's quoted reasoning that reverses his preference between G3 and G4 (pp. 3-4). The Sure-thing Postulate read as an undercutting reason rather than a defeasible one (p. 4). The lottery framework adopted for the rest of the article (p. 4).
3. SOURCE: Section 2 (pp. 4-8). A thought experiment in which contemporary financial analysts compute expected financial value, standard deviation and coefficient of variation for the Allais gambles, Table 2 (p. 5). Analysts weigh expectation risk against variability risk (pp. 5-6). Savage's reasoning begs the question against such agents because the statistics use the tickets in not-B (p. 6). Carnap's Principle of Total Evidence quoted (pp. 6-7), applied to the expected value of G3 (p. 7). Footnote 1 on interval scales and coefficients of variation (p. 6). Footnote 2, the candy bowl illustration (pp. 7-8). Transition to ordinal lotteries (p. 8).
4. SOURCE: Section 3 (pp. 8-12). The Allais lotteries rewritten on an ordinal scale, Table 3 (p. 8). An objection that preferences are matters of taste and so lottery choices cannot be rationally criticized (pp. 8-9), and a reply that relative frequencies make criticism possible (p. 9). Lotteries X and Y, Table 4 (p. 9), with reasons from minimum, maximum, mode and median (pp. 9-10). Repeated choice over 50 draws (p. 10). Lottery choices as second-order preferences over distributions (pp. 10-11). Completeness and Savage's act functions (p. 11). A defender's objection that Savage's theory has no preference relation between consequences, answered with degenerate one-ticket lotteries, Table 5 (p. 11).
5. SOURCE: Section 4 (pp. 12-14). Complex gambles A and B realized as 11-ticket lotteries, Table 6 (p. 12). Definitions of maximum, minimum, mode and median, Table 7 (p. 13). Lotteries E and F, Table 8, where a higher median and a higher mode favor different lotteries (p. 13). Announcement that Section 5 gives cases where the postulate rules out mode and median comparisons as reasons (p. 14).
6. SOURCE: Section 5 (pp. 14-19). Savage's route from qualitative to quantitative probability (p. 14). The Sure-thing Postulate stated with three conditions (p. 14). Table 9 rewrites Table 1, and the Allais choices are checked against the conditions (p. 15). The mode counterexample, Tables 10, 11 and 12 (pp. 15-17). The median counterexample, Tables 13, 14 and 15 (pp. 17-18). Footnote 3 on risk-averse and risk-seeking agents (p. 17). Footnote 4, a recipe for median counterexamples (p. 18). The dilemma for the postulate (pp. 18-19).
7. SOURCE: Section 6 (p. 19). If the postulate is not suitable, maximizing expected utility ceases to be a mathematical fact and a requirement of rationality, and the rationality of Bayesian subjective probabilism is also not a mathematical fact.
8. SOURCE: Acknowledgements, references, biography (p. 19).

### 3.4 Problems the work tries to solve

- SOURCE: Whether rational choice between gambles may weigh summary statistics other than expected utility (p. 2).
- SOURCE: What kind of reason the Sure-thing Postulate is, and how it interacts with other reasons (p. 4).
- SOURCE: Whether choices between lotteries can be rationally criticized when preferences between outcomes are subjective (pp. 8-9).
- SOURCE: Whether a normative model of lottery choice must include the agent's preference ranking of outcomes (p. 11).
- SOURCE: Whether the Sure-thing Postulate is consistent with using modes and medians as reasons (pp. 14-18).

## 4. Interpretive Reading: Key Terms in Kernohan's Own Definitions

| Term | Kernohan's usage or definition | Page |
| --- | --- | --- |
| Gamble | SOURCE: A choice with uncertain outcomes, described with probabilities. Contrasted with lotteries. | pp. 2, 14 |
| Lottery | SOURCE: A realization of a gamble by relative frequencies of inscriptions on lottery tickets. In Savage's system, a function from possible states of the world to ordinally ranked outcomes. | pp. 3, 4, 14 |
| Act function | QUOTE: "Act functions are functions from states of the world (lottery tickets) to possible outcomes (preference-ranked prizes)." | p. 11 |
| Sure-thing Postulate | SOURCE: Savage's formulation of the independence assumption; stated formally on p. 14 (see Section 5). | pp. 3, 14 |
| Independence assumption | QUOTE, quoting Hausman: "preferences among pairs of alternatives never depend on what other alternatives are available" | p. 2 |
| Defeasible reason | SOURCE: A good reason that is not decisive and can be outweighed. | pp. 6, 10 |
| Undercutting reason | QUOTE: "Rather than being the type of reason that directly counts in favour of, or against, a conclusion, it is a type of reason that indirectly blocks the connection between another reason and a conclusion." | p. 4 |
| Summary statistics | SOURCE: For ratio-scale prizes, expected financial value, standard deviation and coefficient of variation; for ordinal outcomes, minimum, maximum, mode and median. Described as holistic properties of lotteries. | pp. 1, 5, 8, 14 |
| Coefficient of variation | QUOTE: "The coefficient of variation is the ratio of the size of the standard deviation to the expected value of gambles" | p. 5 |
| Expectation risk and variability risk | SOURCE: Risk tied to expected value and risk tied to variability about the mean, weighed against each other through coefficients of variation. | p. 5 |
| Principle of Total Evidence | SOURCE: Carnap's principle that rational agents must use all available information; an item may be omitted only if it does not change the confirmation value. | pp. 6-7 |
| Mode | QUOTE: "Modes are the ranks that have the highest number of tickets." | p. 13 |
| Maximum and minimum | QUOTE: "The Maximum and the Minimum of a lottery are the highest and lowest ranks that occur on tickets." | p. 13 |
| Median | QUOTE: "The Median, or balance point of Lottery X (the point where half the outcomes rank lower and half rank higher) is 3rd." Also found as the outcome of the central ticket after ordering tickets by rank. | pp. 10, 13 |
| Second-order preferences | QUOTE: "They are a species of second-order preferences whose objects are the distributions of relative frequencies for" occurrences of possible preference-ranked outcomes. | pp. 10-11 |
| Degenerate lottery | QUOTE: "degenerate lotteries where the domain of the act function is just one state of the world that will occur with certainty." | p. 11 |
| Completeness | QUOTE: "Completeness means that the relation must hold for all lotteries, no matter how large and complex they are." | p. 14 |
| Area B and area not-B | SOURCE: In Table 1, B holds tickets 1 to 11 (light grey) and not-B holds tickets 12 to 100 (dark grey). | p. 3 |

## 5. Register of Formal Statements and Postulates

All items below are VISUAL TRANSCRIPTION from the page images.

- F1 (p. 2). Hausman's independence assumption, quoted by Kernohan: for all agents A and alternatives x and y, A's preference ranking of x and y is independent of what other alternatives A can choose among.
- F2 (p. 5). Table 2 caption: c.v. = s.d. ÷ e.v.
- F3 (p. 7). Carnap, quoted: c(h, e) = q; an item i is irrelevant for h with respect to e when c(h, e and i) = c(h, e).
- F4 (p. 7). Expected value of G3 using all data points s ∈ (B ∪ not-B) is $55,000; using only s ∈ B it is $500,000.
- F5 (p. 11). Preference notation: f ≾ g means either that g is preferred to f or that g and f are equally preferred; f is strictly preferred to g when it is not the case that f ≾ g.
- F6 (p. 11). Degenerate lottery: the act f is not preferred to the act g if, and only if, the consequence Apple pie is not preferred to the consequence Blueberry pie. The relations are extensionally but not intensionally equivalent, since h = {(s0, Cherry pie)}.
- F7 (p. 13). Median(A) = 4th; Median(B) = 3rd; Mode(A) = 4th; Mode(B) = 3rd.
- F8 (p. 14). Savage's first postulate: the is-not-preferred-to relation, ≾, is complete and transitive.
- F9 (p. 14). The Sure-thing Postulate, as Kernohan states it from Savage (1972, p. 23). If f, g and f′, g′ are such that (1) f(s) = g(s) and f′(s) = g′(s) for all s ∈ not-B, (2) f(s) = f′(s) and g(s) = g′(s) for all s ∈ B, (3) and f ≾ g for all s ∈ (B ∪ not-B), then f′ ≾ g′ for all s ∈ (B ∪ not-B).
- F10 (p. 16). Mode(f in B ∪ not-B) < Mode(g in B ∪ not-B), with Mode of g 1st and Mode of f 4th. See tension T4 on the direction of "<".
- F11 (p. 18). Median(f) = 4th and Median(g) = 3rd; Median(f′) = 4th and Median(g′) = 5th.
- F12 (p. 18, footnote 4). Recipe: assume Median(f) < Median(g), Median(f) = Median(f′) and Median(g) = Median(g′) in B; add 2n tickets in not-B, with n lowest and n highest ranked outcomes for f and g, and 2n lowest ranked outcomes for f′ and g′. Conclusion printed: Median(f) = Median(g), and Median(f ') < Median(g') for all tickets in B ∪ not-B. See tension T5.

## 6. Table Register (transcribed visually from the page images)

Shading key: LG light grey, DG dark grey, none no shading. Header rows carry the pale green header tint used throughout and are not counted as data shading.

### Table 1 (p. 3). An embellished version of Savage's Table 1

| Row | #1 | #2, #3, ... #11 | #12, #13, ... #100 |
| --- | --- | --- | --- |
| Sets | B = {1, 2, 3, ... , 11}; s ∈ B | | not-B = {12, 13, ... , 100}; s ∈ not-B |
| S1, G1 | $500,000 (LG) | $500,000 (LG) | $500,000 (DG) |
| S1, G2 | $0 (LG) | $2,500,000 (LG) | $500,000 (DG) |
| S2, G3 | $500,000 (LG) | $500,000 (LG) | $0 (DG) |
| S2, G4 | $0 (LG) | $2,500,000 (LG) | $0 (DG) |

SOURCE: The left label cell reads S = {si: si is a ticket #} and S = {1, 2, 3, ... . 100}. The B columns are light grey and the not-B column is dark grey, matching Savage's quoted description of the light grey area and the dark grey area (p. 3).

### Table 2 (p. 5). The Allais Question showing expected financial value e.v., standard deviation s.d. and coefficient of variation c.v. (c.v. = s.d. ÷ e.v.)

| Row | 0.01 | 0.1 | 0.89 | e.v. | s.d. | c.v. |
| --- | --- | --- | --- | --- | --- | --- |
| S1, G1 | $500,000 | $500,000 | $500,000 | $500,000 | $0 | 0.0 |
| S1, G2 | $0 | $2,500,000 | $500,000 | $695,000 | $603,718 | 0.869 |
| S2, G3 | $500,000 | $500,000 | $0 | $55,000 | $156,445 | 2.844 |
| S2, G4 | $0 | $2,500,000 | $0 | $250,000 | $750,000 | 3.000 |

SOURCE: No data shading. INFERENCE: Recomputation with the population standard deviation reproduces all four expected values, standard deviations and coefficients of variation.

### Table 3 (p. 8). The Allais gambles converted to an ordinal scale with descriptive statistics

| Row | #1 (B) | #2-11 (B) | #12-100 (not-B) | Minimum | Maximum | Mode | Median |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1, G1 | 2nd (LG) | 2nd (LG) | 2nd (DG) | 2nd | 2nd | 2nd | 2nd |
| S1, G2 | 3rd (LG) | 1st (LG) | 2nd (DG) | 3rd | 1st | 2nd | 2nd |
| S2, G3 | 2nd (LG) | 2nd (LG) | 3rd (DG) | 3rd | 2nd | 3rd | 3rd |
| S2, G4 | 3rd (LG) | 1st (LG) | 3rd (DG) | 3rd | 1st | 3rd | 3rd |

### Table 4 (p. 9). A visualization of lotteries X and Y with grey cells representing lottery tickets

SOURCE: Two grids of three columns labeled 3rd, 2nd, 1st, with X on the left and Y on the right, separated by a blank column. Grey cells are stacked from the bottom. X: 3rd has 3 grey cells, 2nd has 1, 1st has 1. Y: 3rd has 1, 2nd has 1, 1st has 3. Each lottery has 5 tickets, matching the text (p. 9).

### Table 5 (p. 11). Three degenerate lotteries with one ticket each

| Act | s0 |
| --- | --- |
| f | Apple pie |
| g | Blueberry pie |
| h | Cherry pie |

SOURCE: No shading.

### Table 6 (p. 12). A visualization of lotteries A and B

SOURCE: Two grids with columns 7th to 1st, Lottery A left and Lottery B right. Grey cells stacked from the bottom. Lottery A: 7th 1, 6th 1, 5th 1, 4th 3, 3rd 2, 2nd 2, 1st 1 (11 tickets). Lottery B: 7th 1, 6th 1, 5th 2, 4th 1, 3rd 3, 2nd 2, 1st 1 (11 tickets). These counts match the text on p. 12.

### Table 7 (p. 13). A calculation of the medians of lotteries A and B

| Lottery | #1 | #2 | #3 | #4 | #5 | *#6* | #7 | #8 | #9 | #10 | #11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A rank | 7th | 6th | 5th | 4th | 4th | 4th (DG) | 3rd | 3rd | 2nd | 2nd | 1st |
| B rank | 7th | 6th | 5th | 5th | 4th | 3rd (DG) | 3rd | 3rd | 2nd | 2nd | 1st |

SOURCE: Only the central ticket *#6* cell is shaded, in dark grey, in each lottery.

### Table 8 (p. 13). A visualization of lotteries E and F

SOURCE: Two grids with columns 7th to 1st. Lottery E: 7th 2, 6th 1, 5th 1, 4th 1, 3rd 3, 2nd 2, 1st 1 (11 tickets). Lottery F: 7th 2, 6th 2, 5th 1, 4th 1, 3rd 1, 2nd 1, 1st 3 (11 tickets). INFERENCE: Ordering from 7th to 1st, the sixth ticket of E is 3rd and the sixth ticket of F is 4th; the most frequent rank in E is 3rd and in F is 1st. This matches the text: E has the higher median (3rd vs. 4th) and F the higher mode (1st vs. 3rd) (p. 13).

### Table 9 (p. 15). A rewritten version of Table 1

| Row | #1 | #2, #3, ... #11 | #12, #13, ... #100 |
| --- | --- | --- | --- |
| Sets | B ∪ not-B = {1, 2, 3, ... . 100} | B = {1, 2, 3, ... , 11} | not-B = {12, 13, ... , 100} |
| S1, g(s) ← G1 | $500,000 (LG) | $500,000 (LG) | $500,000 (DG) |
| S1, f(s) ← G2 | $0 (LG) | $2,500,000 (LG) | $500,000 (DG) |
| S2, g′(s) ← G3 | $500,000 (LG) | $500,000 (LG) | $0 (DG) |
| S2, f′(s) ← G4 | $0 (LG) | $2,500,000 (LG) | $0 (DG) |

### Table 10 (p. 16). A tabular representation of four lotteries in which choosing the highest mode violates the Sure-Thing Postulate

| ticket = s | #1 | #2 | #3 | #4 | #5 | #6 | #7 | #8 | #9 | #10 | #11 | #12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Region | s ∈ B (#1 to #8) | | | | | | | | s ∈ not-B (#9 to #12), grey | | | |
| f(s) | 4th | 4th | 4th | 3rd | 2nd | 2nd | 1st | 1st | 4th | 3rd | 2nd | 1st |
| g(s) | 4th | 4th | 3rd | 3rd | 2nd | 1st | 1st | 1st | 4th | 3rd | 2nd | 1st |
| f′(s) | 4th | 4th | 4th | 3rd | 2nd | 2nd | 1st | 1st | 3rd | 3rd | 2nd | 2nd |
| g′(s) | 4th | 4th | 3rd | 3rd | 2nd | 1st | 1st | 1st | 3rd | 3rd | 2nd | 2nd |

SOURCE: Columns #9 to #12 are shaded grey in all four rows; columns #1 to #8 are unshaded. INFERENCE: In not-B, f equals g and f′ equals g′. In B, f equals f′ and g equals g′. Counts over all 12 tickets: f has 4th four times (mode 4th); g has 1st four times (mode 1st); f′ has 2nd four times (mode 2nd); g′ has 3rd four times (mode 3rd). This matches pp. 16-17.

### Table 11 (p. 16). A visualization showing that clause (3) holds

SOURCE: Two grids with columns 4th, 3rd, 2nd, 1st, labeled "f in B ∪ not-B" and "g in B ∪ not-B". f: 4th 4, 3rd 3, 2nd 3, 1st 2. g: 4th 3, 3rd 3, 2nd 2, 1st 4. Grey cells stacked from the bottom. Matches Table 10 counts.

### Table 12 (p. 17). A visualization showing that the consequent does not hold

SOURCE: Two grids with columns 4th, 3rd, 2nd, 1st, labeled "f ' in B ∪ not-B" and "g' in B ∪ not-B". f′: 4th 3, 3rd 3, 2nd 4, 1st 2. g′: 4th 2, 3rd 4, 2nd 3, 1st 3. Matches the text: mode of g′ is 3rd and mode of f′ is 2nd (p. 16).

### Table 13 (p. 17). A tabular representation of four lotteries in which choosing the highest median violates the Sure-Thing Postulate

| ticket = s | #1 | #2 | #3 | #4 | #5 | #6 | #7 | #8 | #9 | #10 | #11 | #12 | #13 | #14 | #15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Region | B = {1, 2, 3, ... , 11} | | | | | | | | | | | not-B = {12, ... , 15}, grey | | | |
| f | 7th | 6th | 5th | 4th | 4th | 4th | 3rd | 3rd | 2nd | 2nd | 1st | 7th | 7th | 1st | 1st |
| g | 7th | 6th | 5th | 5th | 4th | 3rd | 3rd | 3rd | 2nd | 2nd | 1st | 7th | 7th | 1st | 1st |
| f′ | 7th | 6th | 5th | 4th | 4th | 4th | 3rd | 3rd | 2nd | 2nd | 1st | 7th | 7th | 7th | 7th |
| g′ | 7th | 6th | 5th | 5th | 4th | 3rd | 3rd | 3rd | 2nd | 2nd | 1st | 7th | 7th | 7th | 7th |

SOURCE: Columns #12 to #15 are shaded grey in all four rows.

### Table 14 (p. 18). A calculation of the Medians of f and g

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | * 8* | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ticket = s | #1 | #12 | #13 | #2 | #3 | #4 | #5 | #6 | #7 | #8 | #9 | #10 | #14 | #15 | #11 |
| f | 7th | 7th | 7th | 6th | 5th | 4th | 4th | 4th | 3rd | 3rd | 2nd | 2nd | 1st | 1st | 1st |
| g | 7th | 7th | 7th | 6th | 5th | 5th | 4th | 3rd | 3rd | 3rd | 2nd | 2nd | 1st | 1st | 1st |

SOURCE: Shading, confirmed by pixel sampling: positions 1 and 2 are light grey in both rows; position 8 is dark grey in both rows; positions 14 and 15 are light grey in both rows. The text discusses only the middle position (p. 18) and does not explain the light grey cells.

### Table 15 (p. 18). A calculation of the medians of f′ and g′

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | * 8* | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ticket = s | #1 | #12 | #13 | #14 | #15 | #2 | #3 | #4 | #5 | #6 | #7 | #8 | #9 | #10 | #11 |
| f′ | 7th | 7th | 7th | 7th | 7th | 6th | 5th | 4th | 4th | 4th | 3rd | 3rd | 2nd | 2nd | 1st |
| g′ | 7th | 7th | 7th | 7th | 7th | 6th | 5th | 5th | 4th | 3rd | 3rd | 3rd | 2nd | 2nd | 1st |

SOURCE: Shading, confirmed by pixel sampling: positions 1 to 5 are light grey in both rows; position 8 is dark grey in both rows. INFERENCE: The light grey cells in Tables 14 and 15 mark the 7th ranked outcomes at the low end and, in Table 14, the 1st ranked outcomes at positions 14 and 15. The article does not state this.

## 7. cambridge_fulltext.txt Table Descriptions Compared with the Images

SOURCE: Each table in cambridge_fulltext.txt is followed by a "Long description". The descriptions were compared with the page images.

| Table | What the description says | What the image shows | Status |
| --- | --- | --- | --- |
| 1 | "#2, #2, ..., #11"; "4 rows and 4 columns"; no shading | "#2, #3, ... #11"; B columns light grey, not-B dark grey | WRONG in part |
| 2 | Column headers listed as "Probability, S1, G1, S2, G2, G3, G4"; row labels listed as the probabilities; prize columns not given | Headers are Probability, 0.01, 0.1, 0.89, e.v., s.d., c.v.; rows are G1 to G4 | WRONG |
| 3 | G2 row lists eight ranks ending "2nd, 2nd, 2nd" | G2 has seven rank entries | WRONG in part |
| 4 | Horizontal bar graphs in two panels | Shaded cell grids; the counts given happen to match | WRONG form |
| 5 | Bar graphs comparing Lottery A and Lottery B | Three one-ticket lotteries: Apple pie, Blueberry pie, Cherry pie | WRONG |
| 6 | Counts for A and B, which match; "3 rows and 3 columns" | Shaded cell grids | WRONG form, counts right |
| 7 | Describes four lotteries f(s), g(s), f′(s), g′(s) with 12 tickets | Lotteries A and B ordered by rank, 11 tickets | WRONG, describes Table 10 |
| 8 | Venn diagrams for E and F | Shaded cell grids | WRONG |
| 9 | Bar charts of f′ and g′ | Rewritten Table 1 with dollar prizes | WRONG |
| 10 | 15 tickets; says rankings for f and g are identical in not-B | 12 tickets; f and g identical in not-B, which is right, but ticket count wrong | WRONG in part |
| 11 | Lotteries A and B with ranks by ticket | Shaded cell grids for f and g | WRONG, describes Table 7 |
| 12 | Bar graphs for E and F with frequencies | Shaded cell grids for f′ and g′ | WRONG |
| 13 | Table with dollar prizes and G1 to G4 labels | Four ordinal lotteries with 15 tickets | WRONG, describes Table 9 |
| 14 | g row gives position 6 as 4th and position 7 as 3rd | g has 5th at position 6 and 4th at position 7 | WRONG |
| 15 | g′ row gives position 8 as 4th | g′ has 5th at position 8 | WRONG |

INFERENCE: None of the 15 descriptions is fully reliable, and several describe a different table. No table content in this file is taken from cambridge_fulltext.txt.

## 8. Argument Structure

1. SOURCE: Premise from practice: investors and analysts weigh several statistics, and this weighing is highly rational (pp. 1-2).
2. SOURCE: Target: decision theory makes expected subjective utility the single decisive statistic, a conclusion Kernohan traces to Savage and to the sure-thing principle (p. 2).
3. SOURCE: The Allais pattern conflicts with independence read empirically, but Savage treated the postulates as normative and criticized his own choice using a lottery realization (p. 3).
4. SOURCE: On the strong normative reading, the Sure-thing Postulate is an undercutting reason that disables other reasons, because a defeasible axiom would not support the derivation (p. 4).
5. SOURCE: Financial analysts computing statistics for the Allais gambles must use the tickets in not-B, so Savage's reasoning begs the question against them (pp. 5-6). Carnap's principle supports using all the data (pp. 6-7).
6. SOURCE: Because Savage meant the postulate for ordinal outcomes, the argument moves to ordinal lotteries, where minimum, maximum, mode and median remain available (p. 8).
7. SOURCE: The objection from subjective taste is answered by the relative frequencies in lotteries, shown with X and Y (pp. 8-10). Lottery choices are second-order preferences (pp. 10-11).
8. SOURCE: The objection that Savage's theory lacks preferences between consequences is answered by degenerate lotteries (p. 11).
9. SOURCE: Modes and medians give defeasible reasons in complex lotteries, and they can pull in different directions (pp. 12-13).
10. SOURCE: Two constructed sets of four lotteries meet conditions (1) to (3) of the postulate, yet choosing by highest mode or highest median reverses the preference between f′ and g′, so the consequent fails (pp. 15-18).
11. SOURCE: Dilemma: read as a defeasible reason the postulate is too weak for the derivation; read as an undercutting defeater it is too strong for ordinal lotteries (pp. 18-19).
12. SOURCE: Conclusion: maximizing expected utility and Bayesian subjective probabilism lose their status as mathematical facts if the postulate is unsuitable (p. 19).

## 9. Claim Table

Solved or unsolved records whether Kernohan treats the issue as settled in the article.

| id | Claim | Verbatim quotation | Page | Evidence | Warrant | Qualifier | Solved or unsolved |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Savage's model is deficient because the postulate ignores information in lotteries. | "Savage's normative model of rational decision-making is deficient because the Sure-thing Postulate systematically ignores important information contained in lotteries." | p. 1 | Abstract statement; argued through Sections 2 and 5 | Modes and medians are holistic | Stated as the thesis | Treated as solved by the counterexamples |
| C2 | Modes and medians are defeasible reasons for choosing between lotteries. | "Useful statistical facts about lotteries, such as their modes and medians, are available as defeasible reasons for reasoned choices between lotteries." | p. 1 | Tables 4, 6, 7, 8 | Relative frequencies bear on rational criticism | "defeasible" | Treated as solved |
| C3 | Conflicts with mode and median reasoning undermine two of Savage's arguments. | "Such cases show the Sure-thing Postulate to be implausible and undermine both Savage's argument for subjective expected utility theory and his argument for Bayesian subjective probabilism." | p. 1 | Sections 5 and 6 | Both derivations use the postulate | Conditional on the cases | Treated as solved |
| C4 | Decision theory replaced weighing of statistics with one overriding reason. | "Decision theory has abandoned weighing the statistical pros and cons of each gamble and replaced this defeasible reasoning with reasoning in which one big reason undercuts all the other contributory reasons." | p. 2 | Contrast with analysts' practice | Undercutting reasons block other reasons | none | Interpretive claim |
| C5 | The Allais choice pattern was inconsistent with independence. | "This pattern of choice turned out to be inconsistent with the postulate of independence." | p. 3 | Allais survey, 1952 | Independence | none | Reported as history |
| C6 | Savage read the postulates as normative requirements. | "Savage, however, argued that the postulates were not empirical descriptions, but instead were normative requirements of rationality" | p. 3 | Savage (1972, pp. 20-21, 97) | Normative interpretation | none | Reported |
| C7 | Savage did not intend the postulate as one defeasible reason among many. | "Savage did not intend the postulate as just one defeasible reason among many." | p. 4 | Role of the postulate in the derivation | An outweighable consideration would not be an adequate axiom | "strong normative interpretation" | Interpretive claim |
| C8 | The postulate is an undercutting reason. | "the Sure-thing Postulate is a normative reason that fully undercuts or disables any other reasons that might contravene it" | p. 4 | Dancy (2004), Pollock and Cruz (1999), Schroeder (2011) | Distinction between rebutting and undercutting | none | Interpretive claim |
| C9 | The 1952 choosers of G1 over G2 preferred a lower expected financial value. | "appear to have preferred a lower expected financial value." | p. 5 | Table 2: G1 e.v. $500,000, G2 e.v. $695,000 | Expected financial value differs from expected utility | "appear to" | Reported |
| C10 | The coefficient of variation is meaningful only for ratio-scale prizes. | "it is only meaningful for gambles with ratio-scale prizes such as the dollar-valued prizes in the Allais gambles." | p. 5 | Stevens (1946) in footnote 1 | Ratios need a ratio scale | none | Treated as solved |
| C11 | A lower coefficient of variation is a good but not decisive reason. | "The fact G1 has a lower coefficient of variation than G2 is a good reason for choosing G1 over G2, but it is not a decisive reason." | p. 6 | Table 2 c.v. values | Defeasible weighing | none | Treated as solved |
| C12 | Analysts with different assets may weigh risk differently. | "another analyst, perhaps one with less financial assets than the first, might have a good and stronger reason for choosing the lower risk of G3 over G4." | p. 6 | Hypothetical analysts | Reasons depend on circumstances | "perhaps" | Illustrative |
| C13 | Savage's reasoning begs the question against agents who weigh standard deviations. | "Savage's reasoning about the Allais lotteries begs the question against agents who weigh standard deviations against expectation values in their decisions because it totally prevents the proper calculation of summary statistics in the first place." | p. 6 | Statistics use the 89 tickets in not-B | Total evidence | none | Treated as solved |
| C14 | Analysts accept something like Carnap's Principle of Total Evidence. | "The financial analysts accept, as a principle of rationality, something like Carnap's Principle of Total Evidence" | p. 6 | Carnap (1947, pp. 138-139) | Use all available information | "something like" | Interpretive claim |
| C15 | The not-B tickets are relevant to the expected value of G3. | "Clearly, the data points s ∈ not-B are relevant to a calculation of the expectation value of G3." | p. 7 | $55,000 with all tickets, $500,000 with B only | Carnap's irrelevance condition | none | Treated as solved |
| C16 | Removing matched evidence can reverse a rational preference, as in the candy bowls. | "This conclusion is just incorrect; B3 is clearly the rationally preferable choice." | p. 7, footnote 2 | B3 has 4 green and 1 red; B1 has 7 green and 3 red | Proportion of preferred outcomes | none | Treated as solved |
| C17 | Moving from ratio to ordinal scales loses information but leaves some statistics. | "When we transform the lotteries from a ratio scale to an ordinal scale, we lose information." | p. 8 | Table 3 | Ordinal scales lack intervals | none | Treated as solved |
| C18 | Relative frequencies make lottery choices open to rational criticism. | "The introduction of lottery tickets introduces the possibility of criticizing agents for failing to understand the implications of the relative frequencies with which these preference-ranked outcomes occur." | p. 9 | Lotteries X and Y, Table 4 | Savage's "subtle sense" | none | Treated as solved |
| C19 | It is rational to choose Y over X. | "It is obvious that it is rational for an agent to choose lottery Y over lottery X." | p. 9 | Table 4 | Minimum, maximum, mode, median favor Y | none | Treated as solved |
| C20 | All four ordinal summary statistics are normatively relevant. | "all the basic summary statistics for a distribution over ordinal outcomes" | p. 10 | X and Y reasons | Weighing all reasons | none | Treated as solved |
| C21 | A person who chooses X may lack preferences altogether. | "Such a person could not be said to have preferences at all." | p. 10 | 50 repeated choices | Understanding lotteries and ranks | none | Treated as solved |
| C22 | Lottery choices are second-order preferences over distributions. | "They are a species of second-order preferences whose objects are the distributions of relative frequencies for" | p. 10 | Distinction from preferences over outcomes | Objects of preference differ | none | Treated as solved |
| C23 | A model of lottery choice must include preference rankings of outcomes. | "a normative model of the decision-making of rational agents regarding lotteries must include information about the agents' preference rankings of the possible outcomes of a draw in the lottery." | p. 11 | Table 5 | Degenerate lotteries | "I claim" | Treated as solved |
| C24 | In degenerate lotteries, act preferences and consequence preferences are extensionally equivalent. | "In degenerate lotteries, the preference relation between acts is extensionally equivalent to the preference relation between consequences." | p. 11 | Table 5 | One certain state | none | Treated as solved |
| C25 | Higher mode and higher median give two reasons to choose B over A. | "give an agent two good reasons counting in favour of choosing B over A." | p. 12 | Tables 6 and 7 | Summary statistics as reasons | "Very plausibly" in the next sentence | Treated as solved |
| C26 | A higher median can be outweighed by a higher mode. | "the fact that one lottery has a higher Medians can be outweighed for choosing it by the fact that the other lottery has a higher Mode." | p. 13 | Table 8, lotteries E and F | Defeasible weighing | "quite possible" | Treated as solved |
| C27 | The postulate rules out comparisons by totally undercutting them. | "The Sure-thing Principle rules out the comparison of these statistics, not in the sense of outweighing them, but in the sense of totally undercutting or disabling the comparison of such statistics as any reason at all for choosing between lotteries." | p. 14 | Section 5 cases | Undercutting | none | Announced, then argued |
| C28 | One unreasonable lottery case suffices to show the postulate too strong. | "we need only find one case of a lottery where the Sure-thing Postulate issues an unreasonable prescription to show that it is itself too strong a claim." | p. 14 | Universal scope of the postulate | Universal claims fail on one counterexample | none | Method claim |
| C29 | Holistic statistics make seemingly irrelevant alternatives relevant. | "These holistic statistical features of lotteries are what make seemingly irrelevant alternatives relevant." | p. 14 | Tables 2 and 3 | Statistics use all tickets | none | Treated as solved |
| C30 | The postulate precisely restates Savage's post-conference reasoning. | "The Sure-thing Postulate is a precise restatement of Savage's post-conference reasoning about the Allais gambles." | p. 15 | Table 9 | Conditions (1) to (3) | none | Interpretive claim |
| C31 | Choosing by highest mode violates the postulate. | "and reasoning by comparison of Modes violates the Sure-thing Postulate." | p. 17 | Tables 10, 11, 12 | Conditions hold, consequent fails | none | Treated as solved |
| C32 | Choosing by highest median violates the postulate. | "and the postulate is violated." | p. 18 | Tables 13, 14, 15 | Medians 4th and 3rd, then 4th and 5th | none | Treated as solved |
| C33 | Mode and median choice is more certain to be reasonable than the postulate. | "we should be more certain that choosing on the basis of the Mode or the Median is reasonable than we are that the Sure-thing Postulate, whose status is in question, is plausible." | p. 18 | Counterexamples | Comparative plausibility | none | Treated as solved |
| C34 | The postulate faces a dilemma between being too weak and too strong. | "This poses a dilemma for the Sure-thing Postulate." | p. 18 | Two interpretations | Role in derivation | none | Treated as solved |
| C35 | Read as a defeasible reason, the postulate is too weak for the derivation. | "then it is too weak to serve as a postulate in the derivation of subjective expected utility with subjective probabilities." | p. 18 | Derivation needs an overriding postulate | Same as C7 | Conditional | Treated as solved |
| C36 | Read as an undercutting defeater, it is too strong for ordinal lotteries. | "then the Sure-thing Postulate is too strong when applied to lotteries over preference-ranked alternatives." | p. 19 | Counterexamples | Mode and median reasons are reasonable | Conditional | Treated as solved |
| C37 | Maximizing expected utility ceases to be a mathematical fact and a rational requirement. | "then the claim that agents should always maximize expected utility ceases to be both a mathematical fact and a requirement of rational decision-making." | p. 19 | Dependence on the postulate | Savage's derivation | "If I am right" | Treated as solved |
| C38 | Bayesian subjective probabilism also loses its status as a mathematical fact. | "then the rationality of Bayesian subjective probabilism is also not a mathematical fact." | p. 19 | Savage (1972, pp. 25-46) | Derivation employed the postulate | "If I am right" | Treated as solved |
| C39 | Footnote 3 conjectures that risk-averse choice by least preferred outcome cannot yield a counterexample. | "I conjecture that it is not possible to create an example where a risk-averse agent chooses by focusing only on her least preferred outcome" | p. 17, footnote 3 | Tickets in not-B must match for f′ and g′ | Equal lowering | Conjecture | Left as a conjecture |
| C40 | Footnote 4 conjectures a general recipe for median counterexamples. | "I conjecture that this result is not a lucky accident." | p. 18, footnote 4 | Recipe | Construction | Conjecture | Left as a conjecture |

Counts: 40 claims (C1-C40).

## 10. Footnote Register

| Footnote | Page | Content |
| --- | --- | --- |
| 1 | p. 6 | SOURCE: Savage's representation theorem proved only that utility can be measured on an interval scale, not a ratio scale; interval scales do not allow coefficients of variation (Stevens 1946). Subjective expected utility theory offers a decisive reason, but human reasoning more often weighs pros and cons. |
| 2 | pp. 7-8 | SOURCE: Candy bowl illustration. B1 has 7 green and 3 red, B2 has 6 green and 4 red. Removing matched pairs leaves one green in B1 and one red in B2. With B3 (4 green, 1 red) in place of B2, removing matched evidence would make B1 appear preferable, which Kernohan calls incorrect. |
| 3 | p. 17 | SOURCE: Conjecture that a risk-averse agent who picks the lottery with the fewest tickets on her least preferred outcome cannot yield a counterexample, because the not-B tickets of f′ and g′ must be the same. A similar point applies to a risk-seeking agent focused on the highest ranked outcome. |
| 4 | p. 18 | SOURCE: Conjectured recipe for constructing median counterexamples in larger lotteries (F12). |

## 11. Full Reference List with Verification Status

SOURCE: The reference list on p. 19 has 10 entries. Each was checked against Crossref, and books without DOIs against Open Library.

| # | Entry as printed (p. 19) | Check | Status |
| --- | --- | --- | --- |
| R1 | Carnap R. 1947. On the application of inductive logic. Philosophy and Phenomenological Research 8, 133-148. | Crossref 10.2307/2102920: Rudolf Carnap, Philosophy and Phenomenological Research 8(1), 133, 1947 | VERIFIED |
| R2 | Dancy J. 2004. Ethics without Principles. Oxford: Oxford University Press. | Crossref 10.1093/0199270023.001.0001: Jonathan Dancy, Ethics Without Principles, Oxford University Press, 2004 | VERIFIED |
| R3 | Dietrich F., A. Staras and R. Sugden 2020. Savage's response to Allais as Broomean reasoning. Journal of Economic Methodology, 28, 143-164. | Crossref 10.1080/1350178X.2020.1857424: Franz Dietrich, Antonios Staras, Robert Sugden, 28(2), 143-164, 2020 | VERIFIED |
| R4 | Hausman D. 2011. Mistakes about preferences in the social sciences. Philosophy of the Social Sciences 4, 3-25. | Crossref 10.1177/0048393110387885 and OpenAlex: Daniel M. Hausman, Philosophy of the Social Sciences 41(1), 3-25, 2011 | CORRECTED: volume is 41, not 4; issue 1 |
| R5 | Mongin P. 2019. The Allais paradox: What it became, what it really was, what it now suggests to us. Economics and Philosophy 35, 423-459. | Crossref 10.1017/S0266267118000469: Philippe Mongin, 35(3), 423-459 | VERIFIED |
| R6 | Pollock J. and J. Cruz 1999. Contemporary Theories of Knowledge, 2nd ed. Lanham: Rowman & Littlefield. | Open Library: John L. Pollock and Joseph Cruz, Contemporary Theories of Knowledge, 1999, Rowman & Littlefield | VERIFIED |
| R7 | Savage L. 1972. The Foundations of Statistics: Second Revised Edition. New York: Dover Publications. | Open Library: Leonard J. Savage, The Foundations of Statistics, Dover Publications, 1972; Crossref review records describe the 1972 Dover second edition | VERIFIED |
| R8 | Schroeder M. 2011. Holism, weight, and undercutting. Nous 45, 328-344. | Crossref 10.1111/j.1468-0068.2010.00767.x: Mark Schroeder, Noûs 45(2), 328-344 | VERIFIED |
| R9 | Stevens S. S. 1946. On the theory of scales of measurement. Science 103, 677-680. | Crossref 10.1126/science.103.2684.677: Science 103(2684), 677-680, 1946 | VERIFIED |
| R10 | Von Neumann J. and O. Morgenstern 2007. Theory of Games and Economic Behavior: Sixtieth-Anniversary Edition. Princeton: Princeton University Press. | Crossref 10.1515/9781400829460: John von Neumann and Oskar Morgenstern, 60th Anniversary Commemorative Edition, Princeton University Press, 2007 | VERIFIED |

Counts: 10 of 10 entries checked; 9 VERIFIED, 1 CORRECTED, 0 UNVERIFIED.

### 11.1 Hausman (2011)

- SOURCE: Kernohan cites "Hausman 2011: 8" on p. 2 for an independence assumption about choices between sure outcomes, and the reference list gives "Mistakes about preferences in the social sciences. Philosophy of the Social Sciences 4, 3-25."
- SOURCE: The DOI 10.1177/0048393110387885, printed in the brief's inventory from the article's metadata, resolves in Crossref to Daniel M. Hausman, "Mistakes about Preferences in the Social Sciences", Philosophy of the Social Sciences, volume 41, issue 1, pp. 3-25, 2011. OpenAlex gives the same volume, issue and pages.
- INFERENCE: The work cited is the journal article, not Hausman's book Preference, Value, Choice, and Welfare (Cambridge University Press, Crossref date 2011, with a 2012 review in Economics and Philosophy). The title in Kernohan's list matches the article.
- CORRECTED form: Hausman, D. M. (2011). Mistakes about preferences in the social sciences. *Philosophy of the Social Sciences, 41*(1), 3-25. https://doi.org/10.1177/0048393110387885
- SOURCE: The article is closed access according to OpenAlex and Semantic Scholar. The quotation Kernohan attributes to Hausman 2011, p. 8 was not checked against Hausman's text. UNVERIFIED as to page content.

## 12. Stage 2 Candidates

| Candidate | As cited by Kernohan | Pages where Kernohan uses it | Access note |
| --- | --- | --- | --- |
| Savage, The Foundations of Statistics, Second Revised Edition, Dover, 1972 | Savage 1972 | pp. 2, 3, 4, 8, 9, 11, 14, 19; quoted at pp. 2, 3-4 | Not held locally; Stage 2 to obtain |
| Allais gambles, through Mongin (2019) and Dietrich, Staras and Sugden (2020) | Mongin 2019; Dietrich et al. 2020 | Allais named pp. 1, 2, 3, 4, 5, 6, 8, 15; Mongin p. 3; Dietrich et al. p. 4 | Journal articles with DOIs |
| Hausman (2011), Mistakes about preferences in the social sciences | Hausman 2011: 8 | p. 2 | Closed; volume corrected to 41(1) |
| von Neumann and Morgenstern (2007) | von Neumann and Morgenstern 2007 | p. 3 | Book |
| Carnap (1947) | Carnap 1947: 138-139 | pp. 6-7, footnote 2 | DOI verified |
| Dancy (2004) | Dancy 2004 | p. 4 | Book |
| Pollock and Cruz (1999) | Pollock and Cruz 1999 | p. 4 | Book |
| Schroeder (2011) | Schroeder 2011 | p. 4 | DOI verified |
| Stevens (1946) | Stevens 1946 | footnote 1, p. 6 | DOI verified |
| Ellsberg | Not cited by Kernohan | none | PROPOSAL: named by the coordinator as a candidate on ambiguity; Stage 2 decides relevance |
| Buchak | Not cited by Kernohan | none | PROPOSAL: named by the coordinator as a candidate on risk-weighted expected utility; Stage 2 decides relevance |
| Numeracy literature: Peters et al. (2006), Reyna and Brainerd (2023) | Not cited by Kernohan | none | SOURCE: standing theory files named in the brief; a lab audit note records that Reyna and Brainerd (2023) report numeracy and gist predicted the Allais paradox |

## 13. Quotation Register

The register lists every quoted span in this file that comes from Kernohan (2026), with its page and verification status. Status values: VERIFIED-TEXT+IMAGE means the span matches the page-marked text after normalization and agrees with the page image; VERIFIED-IMAGE means the span was confirmed on the page image because the extracted text mangles a symbol; UNVERIFIED means neither check confirmed it.

| Q | Quotation | Page | Status |
| --- | --- | --- | --- |
| Q1 | "My aim in this paper is to tease out the role of the Sure-thing Postulate in preventing the weighing of statistical features of distributions in rational choice and to show why Savage's overly strong postulate is implausible." | p. 2 | VERIFIED-TEXT+IMAGE |
| Q2 | "Act functions are functions from states of the world (lottery tickets) to possible outcomes (preference-ranked prizes)." | p. 11 | VERIFIED-TEXT+IMAGE |
| Q3 | "preferences among pairs of alternatives never depend on what other alternatives are available" | p. 2 | VERIFIED-TEXT+IMAGE |
| Q4 | "Rather than being the type of reason that directly counts in favour of, or against, a conclusion, it is a type of reason that indirectly blocks the connection between another reason and a conclusion." | p. 4 | VERIFIED-TEXT+IMAGE |
| Q5 | "The coefficient of variation is the ratio of the size of the standard deviation to the expected value of gambles" | p. 5 | VERIFIED-TEXT+IMAGE |
| Q6 | "Modes are the ranks that have the highest number of tickets." | p. 13 | VERIFIED-TEXT+IMAGE |
| Q7 | "The Maximum and the Minimum of a lottery are the highest and lowest ranks that occur on tickets." | p. 13 | VERIFIED-TEXT+IMAGE |
| Q8 | "The Median, or balance point of Lottery X (the point where half the outcomes rank lower and half rank higher) is 3rd." | p. 10 | VERIFIED-TEXT+IMAGE |
| Q9 | "They are a species of second-order preferences whose objects are the distributions of relative frequencies for" | p. 10 | VERIFIED-TEXT+IMAGE |
| Q10 | "degenerate lotteries where the domain of the act function is just one state of the world that will occur with certainty." | p. 11 | VERIFIED-TEXT+IMAGE |
| Q11 | "Completeness means that the relation must hold for all lotteries, no matter how large and complex they are." | p. 14 | VERIFIED-TEXT+IMAGE |
| Q12 | "<" | p. 16, 18 | VERIFIED-TEXT+IMAGE |
| Q13 | "f in B ∪ not-B" | p. 16 | VERIFIED-IMAGE |
| Q14 | "g in B ∪ not-B" | p. 16 | VERIFIED-IMAGE |
| Q15 | "f ' in B ∪ not-B" | p. 16, 17 | VERIFIED-IMAGE |
| Q16 | "g' in B ∪ not-B" | p. 17 | VERIFIED-IMAGE |
| Q17 | "Savage's normative model of rational decision-making is deficient because the Sure-thing Postulate systematically ignores important information contained in lotteries." | p. 1 | VERIFIED-TEXT+IMAGE |
| Q18 | "Useful statistical facts about lotteries, such as their modes and medians, are available as defeasible reasons for reasoned choices between lotteries." | p. 1 | VERIFIED-TEXT+IMAGE |
| Q19 | "defeasible" | p. 1, 2, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 17, 18, 19 | VERIFIED-TEXT+IMAGE |
| Q20 | "Such cases show the Sure-thing Postulate to be implausible and undermine both Savage's argument for subjective expected utility theory and his argument for Bayesian subjective probabilism." | p. 1 | VERIFIED-TEXT+IMAGE |
| Q21 | "Decision theory has abandoned weighing the statistical pros and cons of each gamble and replaced this defeasible reasoning with reasoning in which one big reason undercuts all the other contributory reasons." | p. 2 | VERIFIED-TEXT+IMAGE |
| Q22 | "This pattern of choice turned out to be inconsistent with the postulate of independence." | p. 3 | VERIFIED-TEXT+IMAGE |
| Q23 | "Savage, however, argued that the postulates were not empirical descriptions, but instead were normative requirements of rationality" | p. 3 | VERIFIED-TEXT+IMAGE |
| Q24 | "Savage did not intend the postulate as just one defeasible reason among many." | p. 4 | VERIFIED-TEXT+IMAGE |
| Q25 | "strong normative interpretation" | p. 4 | VERIFIED-TEXT+IMAGE |
| Q26 | "the Sure-thing Postulate is a normative reason that fully undercuts or disables any other reasons that might contravene it" | p. 4 | VERIFIED-TEXT+IMAGE |
| Q27 | "appear to have preferred a lower expected financial value." | p. 5 | VERIFIED-TEXT+IMAGE |
| Q28 | "appear to" | p. 5, 7 | VERIFIED-TEXT+IMAGE |
| Q29 | "it is only meaningful for gambles with ratio-scale prizes such as the dollar-valued prizes in the Allais gambles." | p. 5 | VERIFIED-TEXT+IMAGE |
| Q30 | "The fact G1 has a lower coefficient of variation than G2 is a good reason for choosing G1 over G2, but it is not a decisive reason." | p. 6 | VERIFIED-TEXT+IMAGE |
| Q31 | "another analyst, perhaps one with less financial assets than the first, might have a good and stronger reason for choosing the lower risk of G3 over G4." | p. 6 | VERIFIED-TEXT+IMAGE |
| Q32 | "perhaps" | p. 6 | VERIFIED-TEXT+IMAGE |
| Q33 | "Savage's reasoning about the Allais lotteries begs the question against agents who weigh standard deviations against expectation values in their decisions because it totally prevents the proper calculation of summary statistics in the first place." | p. 6 | VERIFIED-TEXT+IMAGE |
| Q34 | "The financial analysts accept, as a principle of rationality, something like Carnap's Principle of Total Evidence" | p. 6 | VERIFIED-TEXT+IMAGE |
| Q35 | "something like" | p. 6 | VERIFIED-TEXT+IMAGE |
| Q36 | "Clearly, the data points s ∈ not-B are relevant to a calculation of the expectation value of G3." | p. 7 | VERIFIED-TEXT+IMAGE |
| Q37 | "This conclusion is just incorrect; B3 is clearly the rationally preferable choice." | p. 7 | VERIFIED-TEXT+IMAGE |
| Q38 | "When we transform the lotteries from a ratio scale to an ordinal scale, we lose information." | p. 8 | VERIFIED-TEXT+IMAGE |
| Q39 | "The introduction of lottery tickets introduces the possibility of criticizing agents for failing to understand the implications of the relative frequencies with which these preference-ranked outcomes occur." | p. 9 | VERIFIED-TEXT+IMAGE |
| Q40 | "subtle sense" | p. 4, 9 | VERIFIED-TEXT+IMAGE |
| Q41 | "It is obvious that it is rational for an agent to choose lottery Y over lottery X." | p. 9 | VERIFIED-TEXT+IMAGE |
| Q42 | "all the basic summary statistics for a distribution over ordinal outcomes" | p. 10 | VERIFIED-TEXT+IMAGE |
| Q43 | "Such a person could not be said to have preferences at all." | p. 10 | VERIFIED-TEXT+IMAGE |
| Q44 | "a normative model of the decision-making of rational agents regarding lotteries must include information about the agents' preference rankings of the possible outcomes of a draw in the lottery." | p. 11 | VERIFIED-TEXT+IMAGE |
| Q45 | "I claim" | p. 11 | VERIFIED-TEXT+IMAGE |
| Q46 | "In degenerate lotteries, the preference relation between acts is extensionally equivalent to the preference relation between consequences." | p. 11 | VERIFIED-TEXT+IMAGE |
| Q47 | "give an agent two good reasons counting in favour of choosing B over A." | p. 12 | VERIFIED-TEXT+IMAGE |
| Q48 | "Very plausibly" | p. 12 | VERIFIED-TEXT+IMAGE |
| Q49 | "the fact that one lottery has a higher Medians can be outweighed for choosing it by the fact that the other lottery has a higher Mode." | p. 13 | VERIFIED-TEXT+IMAGE |
| Q50 | "quite possible" | p. 13 | VERIFIED-TEXT+IMAGE |
| Q51 | "The Sure-thing Principle rules out the comparison of these statistics, not in the sense of outweighing them, but in the sense of totally undercutting or disabling the comparison of such statistics as any reason at all for choosing between lotteries." | p. 14 | VERIFIED-TEXT+IMAGE |
| Q52 | "we need only find one case of a lottery where the Sure-thing Postulate issues an unreasonable prescription to show that it is itself too strong a claim." | p. 14 | VERIFIED-TEXT+IMAGE |
| Q53 | "These holistic statistical features of lotteries are what make seemingly irrelevant alternatives relevant." | p. 14 | VERIFIED-TEXT+IMAGE |
| Q54 | "The Sure-thing Postulate is a precise restatement of Savage's post-conference reasoning about the Allais gambles." | p. 15 | VERIFIED-TEXT+IMAGE |
| Q55 | "and reasoning by comparison of Modes violates the Sure-thing Postulate." | p. 17 | VERIFIED-TEXT+IMAGE |
| Q56 | "and the postulate is violated." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q57 | "we should be more certain that choosing on the basis of the Mode or the Median is reasonable than we are that the Sure-thing Postulate, whose status is in question, is plausible." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q58 | "This poses a dilemma for the Sure-thing Postulate." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q59 | "then it is too weak to serve as a postulate in the derivation of subjective expected utility with subjective probabilities." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q60 | "then the Sure-thing Postulate is too strong when applied to lotteries over preference-ranked alternatives." | p. 19 | VERIFIED-TEXT+IMAGE |
| Q61 | "then the claim that agents should always maximize expected utility ceases to be both a mathematical fact and a requirement of rational decision-making." | p. 19 | VERIFIED-TEXT+IMAGE |
| Q62 | "If I am right" | p. 19 | VERIFIED-TEXT+IMAGE |
| Q63 | "then the rationality of Bayesian subjective probabilism is also not a mathematical fact." | p. 19 | VERIFIED-TEXT+IMAGE |
| Q64 | "I conjecture that it is not possible to create an example where a risk-averse agent chooses by focusing only on her least preferred outcome" | p. 17 | VERIFIED-TEXT+IMAGE |
| Q65 | "I conjecture that this result is not a lucky accident." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q66 | "These statistical facts give the analyst a good reason for choosing G2 because choosing G1 would be a very risky way of attaining the higher expected value of G2." | p. 6 | VERIFIED-TEXT+IMAGE |
| Q67 | "might choose G1 over G2" | p. 6 | VERIFIED-TEXT+IMAGE |
| Q68 | "A risk-seeking agent might choose G2 over G1 and G4 over G2 because G2 and G4 each have a maximum payout of 1st." | p. 8 | VERIFIED-TEXT+IMAGE |
| Q69 | "using Table 5, which is a rewritten version of our earlier Table 1 (see Table 9)." | p. 15 | VERIFIED-TEXT+IMAGE |
| Q70 | "Mode(f in B ∪ not-B) < Mode(g in B ∪ not-B)" | p. 16 | VERIFIED-IMAGE |
| Q71 | "Median(f ) < Median(g)" | p. 18 | VERIFIED-TEXT+IMAGE |
| Q72 | "Now Median(f) = Median(g), and Median(f ') < Median(g') for all tickets in B ∪ not-B." | p. 18 | VERIFIED-IMAGE |
| Q73 | "the smaller lottery" | p. 18 | VERIFIED-TEXT+IMAGE |
| Q74 | "G2 would not be not preferred to G1" | p. 15 | VERIFIED-TEXT+IMAGE |
| Q75 | "The conclusion would correctly describe the preference of the majority of decision theorists (originally not including Savage) for whom G4 was not preferred to G3" | p. 15 | VERIFIED-TEXT+IMAGE |
| Q76 | "if the agent reasons by comparing the Medians of lotteries and choosing the lottery with the highest Mode" | p. 17 | VERIFIED-TEXT+IMAGE |
| Q77 | "Mode" | p. 8, 9, 10, 12, 13, 14, 15, 16, 17, 18 | VERIFIED-TEXT+IMAGE |
| Q78 | "g' in area not-B ∪ not-B" | p. 17 | VERIFIED-IMAGE |
| Q79 | "f' in area B ∪ not-B" | p. 17 | VERIFIED-IMAGE |
| Q80 | "They are facts about the whole lottery, not just the part of it, not just facts about the part in area B." | p. 5 | VERIFIED-TEXT+IMAGE |
| Q81 | "Sure-thing Postulate" | p. 1, 2, 3, 4, 8, 9, 10, 14, 15, 16, 17, 18, 19 | VERIFIED-TEXT+IMAGE |
| Q82 | "Sure-thing Principle" | p. 14 | VERIFIED-TEXT+IMAGE |
| Q83 | "Sure-Thing Postulate" | p. 16, 17, 18 | VERIFIED-TEXT+IMAGE |
| Q84 | "higher in B1 than it B2" | p. 7 | VERIFIED-TEXT+IMAGE |
| Q85 | "then B1would be left" | p. 7 | VERIFIED-TEXT+IMAGE |
| Q86 | "the paired candies ware relevant" | p. 7 | VERIFIED-TEXT+IMAGE |
| Q87 | "would appear to be preferrable to B3" | p. 7 | VERIFIED-TEXT+IMAGE |
| Q88 | "to rationally criticize agent's choices over lotteries" | p. 9 | VERIFIED-TEXT+IMAGE |
| Q89 | "a critique of the Savage's axiomatic model" | p. 11 | VERIFIED-TEXT+IMAGE |
| Q90 | "less tickets over the lower-ranking outcomes" | p. 12 | VERIFIED-TEXT+IMAGE |
| Q91 | "one lottery has a higher Medians" | p. 13 | VERIFIED-TEXT+IMAGE |
| Q92 | "implicit in all the elements the set B ∪ not-B" | p. 15 | VERIFIED-IMAGE |
| Q93 | "This is the first and second rows of the original table reordered." | p. 18 | VERIFIED-TEXT+IMAGE |
| Q94 | "risk" | p. 1, 2, 5, 6, 8, 9, 13, 17, 19 | VERIFIED-TEXT+IMAGE |
| Q95 | "sure-thing" | p. 2, 4, 7, 8 | VERIFIED-TEXT+IMAGE |
| Q96 | "Allais" | p. 1, 2, 3, 4, 5, 6, 8, 15, 19 | VERIFIED-TEXT+IMAGE |

Counts: 96 quoted spans checked; 96 confirmed; 87 VERIFIED-TEXT+IMAGE; 9 VERIFIED-IMAGE (spans containing the union sign, which the extracted text renders as "[", confirmed on the page images); 0 UNVERIFIED. Spans quoted from cambridge_fulltext.txt descriptions and from reference metadata are excluded from this register and are recorded in Sections 7 and 11.


## 14. Tensions, Passages to Test, and Printed Slips

### 14.1 Tensions and passages to test

- T1 (p. 6). QUOTE: "These statistical facts give the analyst a good reason for choosing G2 because choosing G1 would be a very risky way of attaining the higher expected value of G2." The paragraph opens with an analyst who "might choose G1 over G2". Passage to test: which gamble the sentence supports.
- T2 (p. 8). QUOTE: "A risk-seeking agent might choose G2 over G1 and G4 over G2 because G2 and G4 each have a maximum payout of 1st." Passage to test: the second comparison names G2 where the pair under discussion is G3 and G4.
- T3 (p. 15). QUOTE: "using Table 5, which is a rewritten version of our earlier Table 1 (see Table 9)." Table 5 (p. 11) shows degenerate pie lotteries; Table 9 is the rewritten Table 1. Passage to test: the table number.
- T4 (p. 16). VISUAL TRANSCRIPTION: "Mode(f in B ∪ not-B) < Mode(g in B ∪ not-B)", where the mode of g is 1st and the mode of f is 4th. Footnote 4 (p. 18) uses "<" in "Median(f ) < Median(g)". Passage to test: whether "<" compares rank labels or preference order.
- T5 (p. 18, footnote 4). The recipe ends: VISUAL TRANSCRIPTION: "Now Median(f) = Median(g), and Median(f ') < Median(g') for all tickets in B ∪ not-B." On p. 18 the text says the median of f′ is higher than the median of g′ when f′ is preferred to g′. Passage to test: the direction of the final inequality in the recipe, and the phrase "the smaller lottery".
- T6 (p. 15). QUOTE: "G2 would not be not preferred to G1". Passage to test: the doubled negation against condition (3), which reads f ≾ g with f assigned to G2 in Table 9.
- T7 (p. 15). QUOTE: "The conclusion would correctly describe the preference of the majority of decision theorists (originally not including Savage) for whom G4 was not preferred to G3". Passage to test: the assignment of majority and minority relative to p. 3, where many participants chose G4 over G3.
- T8 (p. 17). QUOTE: "if the agent reasons by comparing the Medians of lotteries and choosing the lottery with the highest Mode". Passage to test: "Mode" in the median counterexample.
- T9 (p. 17, footnote 3). The footnote prints "g' in area not-B ∪ not-B" and "f' in area B ∪ not-B" in the same sentence. Passage to test: the set named.
- T10 (p. 5). QUOTE: "They are facts about the whole lottery, not just the part of it, not just facts about the part in area B." Passage to test: the repeated phrase.
- T11 (p. 14). The section uses both "Sure-thing Postulate" and "Sure-thing Principle" (p. 14) and "Sure-Thing Postulate" in table captions (pp. 16, 17). Passage to test: whether these name the same postulate.
- T12 (pp. 3, 15). Table 9 assigns g(s) to G1 and f(s) to G2, and condition (3) reads f ≾ g. Passage to test: the mapping of letters to gambles when checking the Allais choices.
- T13 (p. 18). Tables 14 and 15 shade some cells light grey besides the dark grey middle position, and the text does not explain the light grey cells. Passage to test: the meaning of the shading.

### 14.2 Printed slips and notation points

- P1 (p. 7, footnote 2). Prints "higher in B1 than it B2".
- P2 (p. 7, footnote 2). Prints "then B1would be left".
- P3 (p. 7, footnote 2). Prints "the paired candies ware relevant".
- P4 (p. 7, footnote 2). Prints "would appear to be preferrable to B3".
- P5 (p. 9). Prints "to rationally criticize agent's choices over lotteries".
- P6 (p. 11). Prints "a critique of the Savage's axiomatic model".
- P7 (p. 12). Prints "less tickets over the lower-ranking outcomes".
- P8 (p. 13). Prints "one lottery has a higher Medians".
- P9 (p. 15). Prints "implicit in all the elements the set B ∪ not-B".
- P10 (p. 18). Prints "This is the first and second rows of the original table reordered."
- P11 (p. 19). Hausman entry prints volume 4; Crossref gives volume 41, issue 1.

## 15. Scope Flags

- S1: Kernohan's claims about Savage are reported as Kernohan's readings. Savage's own wording is quoted by Kernohan at pp. 2 and 3-4 and was not checked against Savage (1972).
- S2: The Hausman quotation on p. 2 is secondary and unchecked against Hausman (2011).
- S3: The Carnap quotation on pp. 6-7 is secondary and unchecked against Carnap (1947).
- S4: The Allais survey results are reported by Kernohan (p. 3) and not checked against Allais or Mongin.
- S5: The financial analysts in Section 2 are hypothetical (p. 5). No data on analysts are presented.
- S6: The counterexamples are constructed lotteries (pp. 16-18). They are formal examples, not empirical findings.
- S7: Footnotes 3 and 4 are conjectures (pp. 17, 18).
- S8: The article concerns human choice and reasoning. It makes no claims about AI, and this file makes no consciousness, sentience or mind claims about AI.
- S9: Kernohan's use of "risk" covers variability and expectation in lotteries (p. 5). Later stages should keep this usage separate from algorithmacy terms.
- S10: cambridge_fulltext.txt is not reliable for table content (Section 7).
- S11: Table shading in Tables 14 and 15 is recorded from the images; its meaning is not stated in the article.
- S12: Unmerged pull requests in the lab are consistency leads only and are not cited as published sources.

## 16. Algorithmacy Leads (Page Pins Only; No Stage 3 Analysis)

Roger's December 19, 2026 definitions, used exactly: oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Algorithmacy is not legibility.

- L1: pp. 1-2, financial analysts weighing means, standard deviations and correlations.
- L2: p. 2, decisions made purely on expected subjective utility.
- L3: p. 4, the postulate as an undercutting reason.
- L4: pp. 5-6, summary statistics computed from the whole lottery, including not-B.
- L5: pp. 6-7, the Principle of Total Evidence.
- L6: pp. 8-10, ordinal rankings and modes and medians as reasons.
- L7: pp. 10-11, lottery choices as second-order preferences.
- L8: p. 14, holistic statistics and seemingly irrelevant alternatives.
- L9: pp. 16-18, the mode and median counterexamples.
- L10: pp. 18-19, the dilemma and the conclusion on expected utility and Bayesian probabilism.

## 17. Lab Context (rogerSuperBuilderAlpha/algorithmacy-lab)

LAB: Read through the GitHub connector (cursor-github get_file_contents, get_git_tree, get_commit and search_code) at contrib 1e41b0c3669844f88dad537db72a54a21f74d71d. Not cloned. dissertation/ not touched. Connections are leads, not verdicts. Code search runs against the default branch, so every hit used below was reread at the pinned ref.

| Path | Ref | What was read |
| --- | --- | --- |
| MAP.md | 1e41b0c3 | Entry documents and directory index |
| llms.txt | 1e41b0c3 | Token-light brief |
| OVERVIEW.md | 1e41b0c3 | Orientation to the argument |
| CLAUDE.md | 1e41b0c3 | House style and dissertation spine |
| org_frontier/essays/literacy_or_algorithmacy.md | 1e41b0c3 | Literacy and algorithmacy framing; no decision theory terms found |
| org_frontier/essays/studying_algorithmacy.md | 1e41b0c3 | Method for deciding which competence a form demands |
| org_frontier/essays/committed_determination_synthesis.md | 1e41b0c3 | Synthesis across exact Phi studies |
| org_frontier/STRUCTURAL_FINDINGS.md | 1e41b0c3 | Structural findings |
| org_frontier/essays/the_variance_problem.md | 1e41b0c3 | Variance of language model outputs; different sense of variance |
| org_frontier/ergodicity/THEORIES.md | 1e41b0c3 | Expected utility and ergodicity; cooption map |
| foundations/intent_specification_and_idempotent_integration_in_triads/README.md | 1e41b0c3 | Competencies of algorithmacy |
| foundations/asymmetric_cooption_phase_diagram/README.md | 1e41b0c3 | Cooption phase diagram |
| foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md | 1e41b0c3 | Algorithmacy is not legibility as a research question |
| foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md | 1e41b0c3 | Legibility regimes in triads |
| foundations/transparency_legibility_audit/README.md | 1e41b0c3 | Transparency and legibility audit |
| foundations/transparency_legibility_audit/FINDINGS.md | 1e41b0c3 | Passive explainer results |
| foundations/counterfactual_accountability/FINDINGS.md | 1e41b0c3 | Accountability frameworks on canonical triads |
| foundations/human_calibration_and_automation_bias/FINDINGS.md | 1e41b0c3 | Automation bias regimes |
| foundations/literacy_to_algorithmacy_transition/FINDINGS.md | 1e41b0c3 | Transition dial |
| foundations/ai_preference_learning_and_rlhf_feedback_loops_in_triads/FINDINGS.md | 1e41b0c3 | Preference learning in triads |
| submissions/decision_experience_design/README.md | 1e41b0c3 | Decision experience design literature review |
| submissions/decision_experience_design/literature/facets/F7_numeracy_framing.md | 1e41b0c3 | Numeracy model for the literacy to algorithmacy move |
| submissions/decision_experience_design/part3_prediction_markets/literature/facets/C_probability_display_numeracy.md | 1e41b0c3 | Probability display and numeracy facet, agent drafted |
| submissions/decision_experience_design/part2_ethics/literature/audit/AUDIT_03.md | 1e41b0c3 | Audit note on Reyna and Brainerd (2023) and the Allais paradox |
| submissions/cooptation-and-algorithmacy/06_FINAL.md | 1e41b0c3 | Prior merged review on cooptation, consistency lead |
| submissions/organizing-intelligence-review/06_FINAL.md | 1e41b0c3 | Prior merged review, consistency lead |

Directory and tree listings consulted at the same ref: the full recursive tree, from which org_frontier/essays, org_frontier/reviews, org_frontier/thinkers, submissions and foundations were listed.

Counts: 26 lab paths read, plus the recursive tree listing.

### 17.1 Leads

- LAB: A code search for "sure-thing" returned 0 matches. A search for "Allais" returned 3 matches, one of which, submissions/decision_experience_design/part2_ethics/literature/audit/AUDIT_03.md, records that Reyna and Brainerd (2023) report that numeracy and gist predicted the Allais paradox. Lead for the numeracy model.
- LAB: submissions/decision_experience_design/literature/facets/F7_numeracy_framing.md frames the literacy to algorithmacy move on the numeracy model rather than Ong. Lead for how statistical reasoning relates to numeracy.
- LAB: foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md poses Roger's thesis that algorithmacy is not legibility. Lead for keeping statistical transparency distinct from algorithmacy.
- LAB: No thinker directory in org_frontier/thinkers is devoted to Savage or decision theory. The thinkers listed are blau, bowen, burt, caplow, coleman, davis, emerson, girard, granovetter, hegel, heider, latour, ostrom, peirce, serres and simmel.
- LAB: Lab simulations are in-silico evidence about small Boolean models, with a validation gap to real organizations.

## 18. Standing Theory Files

SOURCE: Named in the brief and not reread at Stage 1. For Stage 2 and Stage 3:
- Stark and Vanden Broeck (2024), Principles of Algorithmic Management, full text.
- Reyna and Brainerd (2023), Numeracy, gist, literal thinking and the value of nothing in decision making, full text XML.
- Peters et al. (2006), Numeracy and Decision Making, abstract only.

## 19. Verification Notes

- INFERENCE: Every page image (pp. 1-19) was viewed. All 15 tables were transcribed from 300 dpi crops, and shading was confirmed by pixel color sampling for Tables 1, 3, 7, 9, 10, 13, 14 and 15 and by viewing for the cell grid tables.
- INFERENCE: Quotation checks normalized whitespace, curly quotation marks and apostrophes, and line-break hyphenation, and mapped the extracted "[" to the union sign. Spans containing the union sign were confirmed on the page images.
- INFERENCE: Table 2 values were recomputed and match.
- SOURCE: No source file was modified. Scratch renders and lab copies are removed after the checks.
