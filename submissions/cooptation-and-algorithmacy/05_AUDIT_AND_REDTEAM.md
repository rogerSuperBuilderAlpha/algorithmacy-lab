# 05 Audit and Red Team: cooptation-and-algorithmacy

- Manuscript: `04_MANUSCRIPT.md` (SHA-256 `5f7d9d43007a4b5a06122774d131c751cabea6a6b5cd9e7ea648c8a3d6c47f36`)
- Mode: essay (full Substack paper). Effort: full. Audited December 26, 2026 (ET).
- Line numbers refer to `04_MANUSCRIPT.md`.

## 1. Verdict

**REVISE** (the brief's ACCEPT / REVISE / REJECT scale: REVISE)

| Severity | Count |
|---|---:|
| CRITICAL | 0 |
| MAJOR | 10 |
| MINOR | 21 (16 content, 5 style) |

The sourcing is sound. Every reference is cited, every quotation matches its source, and every number from the phase diagram matches `results/summary.json`. The MAJOR findings concern the argument: the definition, its third condition, and Table 2 disagree with one another, blackmail fails the essay's own baseline test for a real offer, and the lab section leaves out two facts that a formal reviewer would raise at once.

## 2. MAJOR findings

### M1. The third condition contradicts the definition and Table 2
- Location: A Definition, lines 120, 122, 130; Conclusion, line 228.
- Original (122): "*Retained terms* means that someone else holds all or most of the power to say what the set contains."
- Problem: The definition (120) requires only terms "she does not set alone." Table 2 (130) calls Roman's partnership cooptation although its terms are "Shared, because she can enforce demands." Shared terms meet the definition and fail the condition. The central case is therefore excluded by the central test.
- Fix (122): "*Retained terms* means that someone else holds power over what the set contains, so that she cannot set it alone. That power may be shared with her or held almost entirely by the other side." Keep the next sentence on degrees. In line 228 change "leaves someone else holding the terms" to "leaves her unable to set the terms alone."
- Note: This follows the definition as written. Tightening the definition to match the condition would remove the film case and Selznick's informal type.

### M2. Blackmail is not a real offer under the essay's own baseline
- Location: Blackmail as the Intermediate Case, lines 112, 116; Table 2, line 129; compare line 70.
- Original (112): "The content is a threat and the form is a sale."
- Problem: Line 70 says an offer makes a person better off than the baseline. Line 116 quotes Nozick that the victims "would be as well off if the blackmailer did not exist at all." On that test silence adds no gain, so blackmail is a pure threat, and the claim that it "joins two modes" fails. "Sale" is also not one of the four modes, and the text never maps it to bribery.
- Fix, added after the quoted sentence: "A sale belongs with bribery in Table 1, since it offers something in return for compliance. By the baseline test in Part I the gain is only apparent, because silence returns the victim to where she stood before the blackmailer arrived. Blackmail therefore joins a threat to the form of a bribe, much as Dean's data joined a threat to the form of a reason." In line 129 change "Threat and sale" to "Threat in the form of an offer."
- Note: Roger's instruction lists blackmail among the ingredients of cooptation, so he should see this change.

### M3. Table 2 does not use Table 1's categories
- Location: Table 2, lines 131-132; Braiding the Modes, line 139; compare lines 23 and 76.
- Original (132): "All four, in one score". Original (131): "Reasons, standing, implied loss | Yes".
- Problem: Inspiration is defined as showing someone "an act or a self she had not considered" (23), and loss of standing is classed as a threat (76). A badge that marks rank is then an external reward, so the rating system shows three modes. For formal cooptation, "standing" is not a mode, and Selznick pp. 13-16 does not say that refusing one part costs the others. The "Yes" under Joined is the essay's reading and is not marked as one.
- Fix (132): "Reason, reward, and threat in one score, with inspiration where the badge shows the seller someone she wants to become". Fix (131): "Reason, reward of standing, loss of standing on withdrawal (my reading)". Add after Table 2: "The entries for formal cooptation are my reading of Selznick, who does not sort modes or ask what refusal would cost." In line 139, after "badge she displays with some pride", add: "The badge inspires her if it shows her the seller she wants to be, and it rewards her if it only marks her rank."

### M4. The modes move from speakers to arrangements without an argument
- Location: line 9 and line 21, against lines 139-141.
- Original (9): "these four modes exhaust the ways one person can convince another without using force." Original (141): "The boundary explains how that can happen without anyone having threatened her."
- Problem: Part I defines a mode as a lever that one person pulls on another. In the rating case the essay says that nobody pulls it. A critic will say that a penalty nobody threatens is a cost and no longer a mode of convincing.
- Fix, added at the end of line 135: "So far a mode has been something a speaker uses on a listener. From here I extend the term to arrangements, where a mode is present if the arrangement gives a person a reason, a prospect, a reward, or a penalty that moves her to act as the operator needs. The operator chose the threshold and the consequence, even when no message states them. The extension is mine."

### M5. The film's joined offer had an alternative that the essay does not weigh
- Location: Introduction, line 11; What Happens After Force Fails, line 92.
- Original (92): "Roman offers them in composition, and refusing any part means refusing the arrangement."
- Evidence: In the transcript Roman first says "Okay," then "I'll give you the $10 million. I can arrange that. However... I'd like to propose an alternative." Line 90 reports the agreement to pay, and the analysis then drops it.
- Problem: Marla could have refused the partnership and kept the ten million on offer. Refusal cost her the partnership and did not leave her with nothing, so the case shows a weaker join than the text implies.
- Fix, added after the quoted sentence: "She did have a way out, because Roman had already agreed to pay the ten million, and he presented the partnership as an alternative to it. The join held inside the partnership. It did not close every other door, which is one reason this case sits at the milder end of cooptation."

### M6. Exhaustiveness is claimed, then weakened, and authority is never tested
- Location: lines 9, 32, 76.
- Original (32): "Both axes are idealizations."
- Problem: Two crossed questions exhaust the field only if each has two exclusive answers. Line 32 concedes that they do not, yet line 9 still says "exhaust" and line 135 relies on the count. The objections test force, love, shame, and deception. They omit command, which Part II needs, since hierarchies there "command" (lines 13, 159). Grant's own figure puts "Just Law, Authority" under coercion (draft ch. 4), so a reader who knows her will raise it.
- Fix, end of line 32: "The count of four is therefore a claim about how these two questions sort levers. A single proposal may occupy more than one cell, and a fifth mode would have to be a lever that neither question can place." Fix, added to line 76 after the sentence on force: "Command is a further candidate. An order moves a person who accepts the speaker's right to give it, which makes it a reason, or it moves her because she expects a penalty for refusing, which makes it a threat."

### M7. The one-sided result follows from the model's construction and is counted twice
- Location: What a Boolean Model Can and Cannot Show, lines 214, 218.
- Original (214): "In all 16 cells where the mediator learns from only one party, no irreducible unit spanning all three nodes appears."
- Evidence: The update rule in `summary.json` multiplies the gate term by both weights, so it vanishes when either weight is zero. The eight one-sided AND rows equal the eight one-sided XOR rows, and mirror symmetry leaves four distinct cases. The lab synthesis that this essay cites as 2026a says IIT requires bidirectional coupling and calls the matching result "close to tautological by construction."
- Problem: "All 16 cells" reads as 16 independent findings. The result is mostly an analytic consequence of cutting one party's input.
- Fix, added after the quoted sentence: "The two logic gates give identical results in these cells, because the gate has no effect when either weight is zero, and symmetry between the parties reduces the 16 to four distinct cases. The exclusion also follows largely from the construction, since the measure requires each member of a unit to affect the others and be affected by them (Algorithmacy Lab, 2026a, 2026f)."
- Related repair (218): the seller who "feeds nothing back into the rule" conflicts with Table 2, where the rating system runs on agency "on both sides." Add: "A seller in that position would be excluded and would not yet be coopted in my sense, because the arrangement would not be running on what she does."

### M8. The XOR results that cut the other way are left out
- Location: line 216.
- Original: "Equal influence does not guarantee inclusion either. Under the AND gate the triad's share is 85.3 percent at weights of 0.75 and 1.00 and falls to 16.4 percent when both weights are 1.00."
- Evidence (`summary.json`, macro_triad_WSC_mass): AND (0.75, 1.00) 0.852918; AND (1.00, 1.00) 0.16375; XOR (1.00, 1.00) 0.905; XOR (0.50, 1.00) 1.0. At AND (0.75, 0.75) the coarse-grained share is 0 while the fine-grained triad holds 0.905.
- Problem: Line 212 says two gates were run, and only the AND gate is reported. The size of the drop depends on the gate.
- Fix: "Equal influence does not guarantee inclusion either. Under the AND gate the coarse-grained triad's share is 85.3 percent at weights of 0.75 and 1.00 and falls to 16.4 percent when both weights are 1.00. Under the XOR gate it is 90.5 percent when both weights are 1.00 and 100 percent at weights of 0.50 and 1.00, so the pattern depends on the rule the mediator applies (Algorithmacy Lab, 2026f)."

### M9. The lab memos disagree with the Selznick comparison, and the essay does not say so
- Location: From Absorption to Enrollment, line 108; also line 193 and Table 3, line 205.
- Original (108): "The comparison favors his formal type. [...] Platforms resemble the informal type in one respect only, which is that the arrangement is seldom announced."
- Evidence: 2026b says platform co-optation "does the reverse: it projects evaluative authority over people who never chose the platform and have no seat in it." 2026d says it "reverses the direction." The essay cites both memos twice for other points. Line 153 also reports moderators who could halt the firm, and that is the power Selznick's informal type recognizes (p. 15), so "one respect only" fails on the essay's own evidence.
- Fix: replace "in one respect only, which is that the arrangement is seldom announced" with "in that the arrangement is seldom announced, and in cases where users can enforce demands, as the moderators discussed below did." Then add: "Two AI-drafted memos in my lab press a different contrast, that Selznick's organization absorbed outsiders while a platform projects evaluative authority over people who have no seat (Algorithmacy Lab, 2026b, 2026d). I keep the comparison because formal cooptation also withholds power, and I accept that a platform often withholds even the seat."

### M10. "Feel the join" goes beyond the two studies
- Location: line 143.
- Original: "Published studies suggest that people in these systems feel the join."
- Evidence: Curchod et al. (abstract) reports anxiety about reviews and "an implicit coalition between buyers and the platform owner." Rahman (abstract) reports control through opaque criteria. Neither reports that reasons, rewards, aspirations, and penalties arrive as a set or that refusing one costs the others.
- Fix: "Published studies report parts of this experience." The last two sentences of the paragraph can stay.

## 3. MINOR content findings

| ID | Line | Original | Fix |
|---|---|---|---|
| m1 | 114 | "an official who sells a public contract turns public power to private use" | Lindgren's abstract has an official who "threatens to deny someone a public contract unless he is paid off." Write "an official who threatens to withhold a public contract unless he is paid turns public power to private use." |
| m2 | 96 | coercion "is not effective as an enduring instrument" | The source sentence begins "Coercion may be utilized at strategic points, but". Add "though it may be used at strategic points". |
| m3 | 147 | "An activist who sat on a city's committee under those terms could speak against the city on Monday" | Holdo's cases are the US civil rights movement and participatory budgeting. Begin "Suppose an activist". |
| m4 | 179 | "A moral account that asked only whether the two of them consented would have missed him." | The order that kept this man from his mother comes from the film's opening court case, before the partnership. Rest the point on the wards, and add "The order that kept him away was older than the partnership, and he stands for the people such arrangements leave out." |
| m5 | 179 | "Two parties had coopted each other" | Table 2 treats Roman as the party that coopts. Write "Two parties had joined on terms that both could defend." |
| m6 | 234 | "Several other books were read only at the passages cited." | Add what Stage 2 records: Steiner at pp. 38-41, Shaw in the opening sections of an author's draft, Scanlon in the opening pages of chapter 1, and Holdo in the introduction and concept sections. Say that the film itself was not viewed for the draft, and that the running time comes from a subtitle file. Roger can change this if he has watched it. |
| m7 | 214 | "form a pair that holds all of the probability mass" | Accurate at 0.5 and 0. The pair is coarse-grained there, and at 1.0 and 0 it is fine-grained. Write "form a coarse-grained pair". |
| m8 | 70 | "Robert Nozick's 1969 essay on coercion" | Use the APA secondary form: (Nozick, 1969, as cited in Anderson, 2023, sec. 2.3). No reference entry for 1969 is needed. |
| m9 | 240-316 | Reference details | Grant: list both publishers on the title page, "Russell Sage Foundation; Princeton University Press." 2026c: the file's title continues "(αW vs αC)." Classical works: add original dates in APA form, or say in the Note that "n.d." refers to the online editions. |
| m10 | 104 | "Stark and Ivana Pais carried the idea to platforms." | Watkins and Stark already treat Reddit. Write "made platforms the main case." |
| m11 | 108, 116, 177 | "seldom announced"; "Many people on platforms could not say that"; "is seldom told what her joining does for the operator" | Three uncited generalizations about platforms. Mark each as "I assume" or "in the cases discussed here", or cite a source. |
| m12 | 165 and throughout | "The three modes run across three parallel conditions" | "Mode" already names the four modes of convincing. Write "Oracy, literacy, and algorithmacy run across". |
| m13 | 165, 202-203 | "phenomenological, cognitive, and coordinative"; "Deconstruction"; "Record of thought" | These terms appear without a plain gloss or later use. Add one sentence each, or drop the two table rows. |
| m14 | 222 | "no case of algorithmacy has been found that is not also directive algorithmic management" | Accurate. Add that the same file defends algorithmacy as a generalization of directive algorithmic management. |
| m15 | 23, 40 | "A reason works inside her judgment and constrains it" | Scanlon's reason "counts in favor of" an act, which can open an option. Add "A reason can also recommend an act. I class it by what accepting it rules out." |
| m16 | 193 | "also AI-drafted and awaiting my ruling" | The ILPC README also records the abstract as submitted on October 26, 2026. Add "its abstract is recorded as submitted." |

## 4. Citation audit

Parity: 39 reference entries, 39 cited, 0 uncited, 0 missing. No parenthetical citation sits mid-sentence. All multi-source parentheses are in alphabetical order.

Links: all 17 DOIs resolve at doi.org. Crossref metadata matches for 15, allowing for later reprint dates on Raz and Scanlon. The two Sociologica DOIs (Watkins & Stark; Stark & Pais) are not in Crossref, and their volume, issue, and pages were matched to the article PDFs. All other listed URLs return HTTP 200. The 2020 film entry has no URL, which APA permits.

**Grant year: keep 2011.** The book's copyright page (De Gruyter front matter) reads "Copyright © 2011 by Russell Sage Foundation and Princeton University Press" and gives the call number JA74.5.G73 2011. Crossref dates print publication November 27, 2011. Princeton's product page prints "Copyright: 2012," and many reviews follow it, which explains the talk's 2012. APA 7 uses the copyright page.

**Lab entries: correct.** Titles run Committed, Co-optation, Findings, Governed, Research, wave92, which is APA order for 2026a to 2026f. Each letter points to the right file, and all six pinned URLs return 200, as does the Hunt (2026) file. Copies fetched at commit `cca0dd17c0af2223d82441377d66121b31845113` are byte-identical to the project copies. Nothing was cloned and `dissertation/` was not opened.

| Source | Support for the citing sentence | Access |
|---|---|---|
| Lab 2026a, 2026c, 2026e, 2026f | SUPPORTS (see M7, M8 for omissions) | Full files |
| Lab 2026b, 2026d | SUPPORTS (see M9) | Full files |
| Hunt, 2026 | SUPPORTS; the talk frames media change through Ong | Full file, searched |
| Anderson, 2023 | SUPPORTS; secs. 2.2 and 2.3 checked | Full text, searched |
| Aristotle a, b; Boethius; Nietzsche a, b; Plato a, c | SUPPORTS | Passages in the cited translations |
| Plato b, d | SUPPORTS by general content; no quotation | Not reread line by line |
| Blakeson, 2019 | SUPPORTS; pp. 88 and 94 checked | Full screenplay |
| Blakeson, 2020; Scraps from the Loft | SUPPORTS through the transcript | Unofficial transcript; film not viewed |
| Cameron, 2024 | SUPPORTS | Abstract |
| Curchod et al., 2020; Rahman, 2021 | SUPPORTS the specific sentences; WEAK for the paragraph's opening claim (M10) | Abstracts |
| Grant, 2011 | SUPPORTS; ch. 1 and ch. 4, including Figure 2 | Prepublication draft |
| Holdo, 2019 | SUPPORTS (m3) | Search extract of the web text; the publisher page could not be fetched |
| Lindgren, 1984 | SUPPORTS the main claim; WEAK for the contract example (m1) | Abstract |
| Nozick, 1974 | SUPPORTS, pp. 85-86 | Scan |
| Peters et al., 2006 | SUPPORTS | Abstract |
| Raz, 1986 | SUPPORTS | Chapter 14 abstract |
| Reyna & Brainerd, 2023 | SUPPORTS on Stage 2's record | Metadata checked; abstract not reread |
| Scanlon, 1998 | SUPPORTS | Chapter 1 opening, JSTOR preview |
| Selznick, 1949 | SUPPORTS; pp. 13, 14, 15, 16 checked | Scan |
| Shaw, 2012 | SUPPORTS | Author's draft |
| Stark & Pais, 2020; Watkins & Stark, 2018 | SUPPORTS; all pins checked | Full PDFs |
| Stark & Vanden Broeck, 2024 | SUPPORTS; all pins checked | Full PDF |
| Steiner, 1975 | SUPPORTS on Stage 2's record | Metadata checked; pages not reread |
| Susser et al., 2019 | SUPPORTS | Full text, searched |
| Vallas & Schor, 2020 | SUPPORTS | Abstract, reread on the publisher page |

The negative claims in line 108 hold. A text search of the three platform papers finds no "Selznick," "consent," "coerc-," or "brib-," and "black-mail" appears once, in Stark and Pais's note 22 on p. 56.

## 5. Quotations, pins, film, and numbers

No quotation is WRONG. One is SOFTENED (m2, a dropped concession).

| Item | Result |
|---|---|
| Stark & Vanden Broeck: "topologically without inside or outside" and "basic operation" p. 5; "it is in using the algorithm" p. 9; "without her acting as its agent" and "leverages rather than delegates" p. 14; "form of a score" p. 17, note 7 | VERIFIED against the published PDF, which replaces reliance on the lab reread |
| Holdo, "mutually assured autonomy" | VERIFIED wording; extract only, no page |
| Scanlon, "a consideration that counts in favor of" | VERIFIED wording at the opening of ch. 1; p. 17 rests on Stage 2's page reading |
| Nozick (1969) | Quoted only through Anderson, and disclosed. No overclaim |
| Lindgren (1984) | Not quoted, and disclosed as abstract level. One example misstated (m1) |
| Selznick, four quotations | VERIFIED. The definition breaks at a hyphen in the scan |
| Watkins & Stark pp. 66, 67, 75-76; Stark & Pais pp. 47, 51, 56, 61 | VERIFIED |
| Nozick (1974) pp. 85-86; Grant; Susser; Anderson; Curchod | VERIFIED |
| Plato, Aristotle, Boethius, Nietzsche | VERIFIED in the listed translations |
| Lab memos, two quotations | VERIFIED |
| *I Care a Lot*, office scene | VERIFIED against the transcript. Order holds: false reason, true reason, praise, veiled threat, cash, "legal duty," open threat. This corrects the talk, which omitted the veiled threat before the bribe |
| *I Care a Lot*, hospital scene and ending | VERIFIED. "Instead of me giving you ten million" follows the screenplay and is cited to it (the transcript has "$10 million... we become partners") |

Phase diagram, all recomputed from `results/summary.json`:

| Manuscript claim | JSON | Result |
|---|---|---|
| 50 cells, two gates | 50 rows, AND and XOR | VERIFIED |
| 16 of 16 one-sided cells have no three-node unit | 0 macro and 0 micro triad mass | VERIFIED (see M7) |
| At 0.5 and 0, the favored pair holds all the mass | macro dyad 1.0 | VERIFIED |
| 11 of 32 two-sided cells have no coarse-grained triad | 11 of 32 | VERIFIED |
| Some of those 11 contain a fine-grained triad | 5 of 11 | VERIFIED |
| 85.3 percent and 16.4 percent, AND | 0.852918 and 0.16375 | VERIFIED (see M8) |
| Four figures in FINDINGS.md do not match | XOR (0.50, 0.75) 75.6 against 70.9; AND captured dyad 81-97 against 51.6-85.5; XOR (0.75, 0.75) 0.0 against 20.0; XOR (0.75, 1.00) 30.8 against 35.9 | VERIFIED |

## 6. Coverage and fidelity to upstream work

- Brief: all three parts are present. The four modes, the grid, the office scene, the philosophers, and both objections carry over from the talk. The stage cues are gone.
- Corrections from Stage 2 were applied: "Miss Grayson," the order of the modes, the Ring of Gyges moved to impunity, the narrowed reply to the cynic, and the dropped claim that only force remains.
- Lab grounding: the phase diagram, the H5 register, the synthesis, both memos, and the February talk are used with pinned paths. The gap is M9.
- H5 is reported as open, with Stark and Pais (p. 51) stated fairly against the register's REFRAME verdict.
- Strength changes: M10 is stronger than its sources. M1 is stricter than Stage 3's wording. No concession from Stage 3 was lost apart from those in M7 to M9.
- Sources and audience: peer-reviewed or primary sources carry the main claims, and a general reader can follow Part I without the later theory.

## 7. Theory fidelity and disclosures

| Check | Result |
|---|---|
| December 19, 2026 definitions | PASS. The three environments and paired competencies match, with people as the subject (line 165). See m12 and m13 |
| Möbius form | PASS. Label credited to Watkins and Stark (2018), carried by Stark and Pais (2020) and Stark and Vanden Broeck (2024); cooptation is called the basic coordinative operation |
| Numeracy model, not Ong | PASS (line 169) |
| Distinct from legibility | PASS (line 191) |
| Consciousness | PASS. One mention, a denial (line 212) |
| "Coordinative cooptation" | PASS. Claimed as the author's phrase; it does not occur in Stark and Vanden Broeck |
| AI-drafted memos | PASS, disclosed at each use (see m16) |
| AI-drafting placeholder | PASS, intact at line 236 |

## 8. Red team, ranked by damage

| Rank | Reviewer | Objection | Why it hurts | What answers it |
|---:|---|---|---|---|
| 1 | Moral philosopher | The definition catches ordinary contracts, and the condition that would narrow it excludes Marla | The concept is the essay's contribution | M1, then keep the employment paragraph (151) as the hard case |
| 2 | Moral philosopher | Blackmail offers nothing above the baseline, so it is a threat and no compound | It is the bridge from four modes to cooptation | M2 |
| 3 | Moral philosopher | A penalty that nobody threatens is a cost, and no one is being convinced | Part III depends on the move from speech to systems | M4 |
| 4 | Formal methods | One-sided exclusion is built into the model, the 16 cells are four, and only one gate is reported | It looks like selective use of a decorative result | M7, M8. Cutting the section to one paragraph is a fair alternative |
| 5 | Organization theorist | Platforms reverse Selznick rather than extend his formal type, and the lab says so | The literature claim in Part II rests on the comparison | M9 |
| 6 | Moral philosopher | The grid is exhaustive only by stipulation, and authority is missing | "Exhaust" is the essay's first claim | M6 |
| 7 | Organization theorist | If "fourth logic" stays open, the essay has not said what cooptation adds to governance theory | H5 is the question this audience will ask | The answer at line 159 is adequate for an essay. Roger may choose a side |
| 8 | Formal methods | No external validity: a three-node Boolean system says nothing about platforms | Readers may take the numbers as evidence | Already answered at line 218. Keep it |
| 9 | Moral philosopher | The essay never says when cooptation is wrong | Part III promises a moral dimension | Line 230 concedes it. Grant's three standards (177) could be stated as the provisional test |

## 9. Hygiene

PASS, 0 findings.

- `clean_prose.py --inspect`: 0 flagged characters.
- Em dashes 0, en dashes 0, double hyphens 0, spaced hyphens 0. Table rules are excluded.
- Bold appears only on `**Keywords:**`.
- "Not X, but Y": 0. "Rather than": 3, all inside quotations. Banned vocabulary: 0 outside quotations and defined terms.
- Title has no subtitle. Placeholder intact.
- Length: 7,451 words of prose (8,709 in the file). The seven Substack exemplars run from 4,181 to 8,440 words by file count, so the length fits full effort.

## 10. Substack style and clarity

0 MAJOR, 5 MINOR. There are no "First, Second, Third" chains, no editorial "we," no praise adjectives, no process narration, no rhetorical questions, and no graded ending. Sentences average about 19 words, slightly below the 20 to 29 of the model. The restyling kept its concessions, citations, and quotations.

| ID | Line | Finding | Fix |
|---|---|---|---|
| s1 | 9 | Four matched sentences ("Reason says... Inspiration says... Bribery says... Threats say...") read as staccato, and three of the tags return in lines 40, 46, and 60 | Join them: "Reason says 'if only,' inspiration says 'perhaps we can,' bribery says 'just take the cash,' and threats say 'or else.'" Drop the repeat in line 60 |
| s2 | 3, 13 | "the competency of navigating" used twice as a nominal definition | In line 13 write "because in algorithmacy, as I define it, people navigate an opaque, cooptive, irreducible triadic environment" |
| s3 | 173-175, 183-187 | "the most basic... also... a different feature... the remaining feature" and "The leading diagnosis... Another... The last" repeat one list frame in two adjacent sections | Start each item with its subject in one of the two sections |
| s4 | 228 | "The argument of this essay is that" | "I have argued that" |
| s5 | 78, 143, 218, 222, 224 | Paragraphs close on the same limiting move | Keep the limits. Move one or two into the middle of the paragraph |

Clarity in Warburton's sense is good: the scene comes before the terms, each example says what it shows, and objections are met where they arise. The skipped steps are those in M2 and M4.

## 11. Unverified items

1. The film itself was not viewed. Dialogue and order rest on an unofficial transcript and a 2019 screenplay draft. The running time rests on a subtitle file read at Stage 2.
2. Holdo (2019): full text and page numbers. The publisher page could not be fetched.
3. Steiner (1975), pp. 38-41, and Reyna and Brainerd (2023): support rests on Stage 2.
4. Scanlon (1998), p. 17: the wording is verified, the page number rests on Stage 2.
5. Lindgren (1984): full text, and end page 717 (Crossref gives only 670).
6. Grant (2011): final wording. Quotations come from a draft.
7. Nozick (1969): not read. Quoted only through Anderson.
8. Cameron, Curchod et al., Peters et al., Rahman, Raz, Vallas and Schor: abstracts only.
9. Conference outcomes for the two memos after October 2026.
