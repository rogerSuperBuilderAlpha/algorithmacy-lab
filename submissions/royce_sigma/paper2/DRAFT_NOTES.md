# Paper 2 draft: notes (4 Dec 2026)

`main.tex` is a full draft of Paper 2, written by Claude at Roger's request on 4 Dec 2026: "a full
paper ... in the same style as the other royce paper; focus on premise premise conclusion and
analyzing the premises and the logic". Every sentence is Claude's. Roger's standing rule (CLAUDE.md;
Pangram test, 29 Sep 2026) is that Claude's sentences read as machine-made, so treat the draft as
material to cut and rewrite. His latest request overrode that rule's "do not draft" default for
this one task.

- **Length:** about 6,960 words of source, including markup.
- **Bibliography:** `references.bib` has 43 entries. 41 were copied from the doi.org and arXiv records
  in `../paper2_litreview/references_raw.bib`, with only the keys renamed. Two were added by hand:
  - `hunt2026customs`, which still needs its arXiv id;
  - `royce1905relations`, from Crossref.

  Every cite key resolves, and every entry is cited.
- **Not compiled:** no LaTeX is installed on this machine. Braces, environments and `\ref`/`\label`
  pairs were checked by script and balance.

## The argument in one table

| Argument | Validity finding | Repair | Steelman |
|---|---|---|---|
| I, truth gatekeeping | Invalid. Needs Premise E (checking costs the human less than producing) and P1.5 (the human is the best verifier). "Proper function" never follows. | Add P1.4 (= E) and P1.5; weaken P1.2 to expected value (P1.2*) | I*: check against a certificate, for tasks in class 𝒟 |
| II, reasonableness auditing | Valid, but C2 is an instance of P2.3, so it begs the question. P2.1 and P2.2 are idle. | Replace P2.3 with P2.3a (alignment: judge the arguments) or P2.3b (administrative law: exercise your own discretion) | II*: the clause from P2.3a is verificationist; the clause from P2.3b is not |
| III, terminal ratification | Invalid at three points: "optimal", "single best" and "solely" | An optimality premise (Athey et al.); drop compression and "solely" | III*: a human with competence and authority decides, with the AI's output as advice |

The three steelmen combine into bounded verificationism (Proposition 1). What all versions keep is
the finished candidate Y as the unit of judgment (§9). That is the hand-off to Paper 3.

## Sources by section (all hand-checked unless the draft marks `\unchecked`)

| § | Sources quoted | Where checked |
|---|---|---|
| 1 | Canada Directive App. C; WP251 p. 21; Schoeffer p. 2 | AUDIT run 1, run 2 |
| 3 (Table 1) | Schoeffer pp. 1–2; Fok & Weld arXiv p. 1; Langer §2; Irving p. 3; Bowman p. 3; Henderson p. 418; Directive; WP251; Athey (NBER) | AUDIT runs 1–2; notes/H |
| 3 text | Lee & See manuscript p. 21 | AUDIT run 2 |
| 4 | Sun §1; Wentworth (forum post); Fok & Weld pp. 1, 9; Saunders p. 19; Zhu X. §1, §7.1; Khan §1 | AUDIT runs 1–2 |
| 5 | Schoeffer p. 2; Langer; Zhu X. | as above |
| 6 | Askell p. 5; Irving pp. 2, 3, 15; Khan §1; Oswald §5(a); Henderson p. 418; Li & Ma §§5.2, 5.3 | AUDIT; notes/H |
| 7 | Athey (NBER); WP251 p. 21; Pyae §IV.D; Crootof et al. TOC pp. 430–431, abstract | AUDIT run 2; notes/H |
| 8 | Pyae §§I, II.A, IV; Dell'Acqua WP 24-013 App. C | AUDIT run 2 |
| 9 | Omar & AlAhmad; Graves 2024 abstract; Royce 1905 p. 361; Scanlan pp. 178, 181 | AUDIT runs 1–2; notes/H |

## The 12 `\unchecked` claims: all hand-checked 4 Dec 2026 (second pass)

Copies: arXiv PDFs (Leike, Ouyang, Zhu X., Schemmer, Vasconcelos), the NBER WP 26673 PDF (Athey),
Frontiers (Santoni de Sio), the ICLR blogpost page (Chandna), and the Bentley proxy (Binns via
Wiley, Salloch via T&F, de Véricourt and Lebovitz via INFORMS; abstracts only for the last two).
Working copies are in `/private/tmp/claude-501/s/162770708013/scratchpad/src/run4/`. The
pre-change draft is saved beside them as `paper2_main.pre-verify.tex`.

| # | Claim | Result | Change made |
|---|---|---|---|
| 1 | Schemmer, Vasconcelos: reliance scored against ground truth | ✓ Schemmer's metric uses ground-truth labels; Vasconcelos Fig. 1, p. 129:2 | Vasconcelos definition quoted |
| 2 | Leike: Assumption 2 | ✓ p. 3, verbatim | Quoted, with Leike's own exception (yes/no tasks) |
| 3 | Chandna reverses Wen | ✓ Fixing two bugs in one experiment "completely reverses the results"; the authors call their evidence "only partial" | **Corrected:** "preprocessing errors … main findings" became "bugs … in one experiment" |
| 4 | Zhu X.: definition of verifiability | ✓ §4, p. 4 | Quoted. **Corrected:** the draft said the result reaches human raters only "by extension"; Zhu ran a human study and found "high agreement between human raters and LLMs" (p. 2) |
| 5 | InstructGPT labellers | ✓ p. 2, verbatim | Quoted |
| 6 | Binns: individual justice | ✓ abstract and introduction | Quoted |
| 7 | Henderson: reasons as the object of review | Not found in the pages read | **Replaced** with what I read: "withstand reasonableness review, where reasons are required" (pp. 417–418) |
| 8 | Athey: decision rights raise learning | ✓ "the human's marginal benefit of learning is higher when they hold decision rights" (NBER p. 5) | Quoted, with "fall asleep at the wheel" |
| 9 | Athey: tail clause; α and E | ✓ p. 6. **Corrected:** α is the congruence between the human agent's and the principal's preferred projects, not the AI's alignment; E is the AI's capability | Gloss rewritten; the abstract's design consequence added |
| 10 | Santoni de Sio: presence not sufficient | ✓ p. 4 | Quoted |
| 11 | de Véricourt; Lebovitz | ✓ abstracts. **Corrected:** the draft said the other two departments "dismissed" AI outputs; the abstract says they "did not incorporate AI inputs". The draft also credited both findings to "two management studies"; they are now attributed separately. | Rewritten |
| 12 | Salloch & Eriksen | ✓ abstract: "fellow workers" and "epistemic partners in the interpretation of ML_CDSS outputs" | Quoted |

The draft now has no `\unchecked` tags. Braces still balance (337/337). It is still not compiled.

## `[NEEDS]` left for Roger (6)

1. §1: why the series concedes the ground in claims (i)–(iii), in your voice.
2. §2: whether the search-method section stays in the paper or moves to an appendix, depending on
   the venue.
3. §4: one case from your own work of a task that looks demonstrable but has no cheap certificate.
4. §6: whether the legal clause of II* counts as evidence against verificationism or as a separate
   position.
5. §8: whether the Paper 1 corrections (F1–F5) belong in Paper 2 at all.
6. Conclusion: the last sentence.

## Decisions taken in the draft that Roger may reverse

- **The concession.** The draft concedes I* within its scope ("Within its scope, I accept it", §5).
  That stance is Roger's to take or refuse.
- **Royce.** Royce appears only in §9, as a hypothesis for Paper 3. This follows SERIES_PLAN's rule
  that each paper cites earlier papers for their results, not their arguments.
- **Lee & See** is presented as the ancestor of the reliance literature, not as a proponent of
  Argument I. This follows SYNTHESIS §3 and flag F1.
- **The title.** The working title from SERIES_PLAN was extended to "… Reconstructed and Steelmanned".

## Also noticed (not acted on)

Paper 1's `pratt2011notice` entry gives TCSPS vol. 47(2), pp. 178–201. That is the same page range
the run-1 record gives Scanlan in vol. 46(2). It may be another mixed-up entry, like F9. It was not
checked.

## Outside review (pasted 4 Dec): logged, not acted on

Roger pasted a review of this draft. Its priority action 2 (hand-check the unchecked claims) is
done above. Its other points ask for rewriting, and CLAUDE.md rules out AI-review → AI-rewrite
loops, so they are left for Roger:

- the unit-of-judgment section (§9) is underdeveloped;
- P2.3b should be treated as a rival account, not a repair;
- qualify "common root" for Arguments II and III;
- own III*'s abandonment of the ratifier role explicitly;
- press P1.5 (the human only checks the checker inside 𝒟);
- cut the smooth transitions.

Three of the review's details are wrong:
- it counts five `[NEEDS]` items, but there are six;
- it puts the legal clause in "Section 7", but it is §6 (Argument II);
- it calls Schoeffer a recent preprint, but Schoeffer is JAIR 82 (2025), and its quotes were checked in run 1.


## Second outside review (pasted 4 Dec, longer version): facts checked, fixes applied

This review read the pre-verification draft (it counts 14 `\unchecked` tags). I checked its
factual claims against the sources. I applied fixes only where a source or a computation
contradicted the draft. The pre-change copy is at
`/private/tmp/claude-501/s/162770708013/scratchpad/paper2_main.pre-review2.tex`, and the source
copies are in `.../scratchpad/src/run4/` and `.../src/run5/`. **Every added sentence is Claude's.**

| Review claim | Checked against | Verdict | Change to `main.tex` |
|---|---|---|---|
| Zhu 0.717→0.602 is the FP cell, not v_bal | Zhu §7.1 and App. A, Table 3 | **Right** | Rewritten. The balanced score went 0.854→0.823; the FP cell went 0.717→0.602. |
| Bowman's sentence continues "though this technique is not guaranteed…" | arXiv 2211.03540 | **Right** | Table 1 now quotes the continuation, marked as a first attempt |
| "last line of defense" is Schoeffer quoting Passi & Vorvoreanu 2022 | JAIR PDF p. 1 | **Right** | Table 1 attribution added |
| Fok & Weld reject outcome-graded reliance | arXiv version, Fig. 6 | **Right** | Table 1 note added |
| Naor 1996 is a STOC paper | Crossref 10.1145/237814.237833 (extended abstract, pp. 74–83) | **Right** (the paper itself was not read) | "complexity-theory note" → "STOC 1996 extended abstract" |
| P1.2* fails when detection is imperfect | Computed. With error rate 0.1, loss 100 and check cost 5, the antecedent holds, yet checking costs 12 against 10 for not checking when detection is 0.3 | **Right** | P1.2* restated as "expected loss that checking would prevent". The computation is added, and the dependence on P1.3 is stated. |
| Table 2 omits P2.2 | `main.tex` | **Right** | Row added |
| Athey: the human searches and is not a ratifier; "Replacement AI" gives the AI authority | NBER WP pp. 4, 7–8 | **Right** | Timing sentence added; the Replacement AI condition added; Table 1 qualified "when the AI is imperfect" |
| Royce quote is on p. 387, not p. 361 | Royce *Trans.* scan (notes/H) | **Wrong.** p. 387 is the 1951 reprint's page, which is the one the SEP cites | None |
| Pyae "8.5%" not found | Pyae §IV.E p. 4 (AUDIT row 116) | **Wrong.** The figure is there. | None. The draft gives no section locator for it, so one could be added. |
| Dell'Acqua 0.87 is across inside-frontier tasks | WP 24-013 App. C (notes/G): computed on "the creative problem-solving experiment" | **Not supported.** The draft's "one task" stands | None |
| Binns is 2022; Langer is 2025 | Crossref records in `references.bib` | Partly right: the issue years are 2022 and 2025, but the bib gives the online years (2020, 2024) | Not changed. Bib metadata needs your approval. |
| Santoni key spelled "di" | `references.bib` | The key only; nothing printed is affected | None |
| Henderson rejects post-hoc XAI | Not checked: the saved "PDF" is an HTML page | Unverified | None |
| Khan: 81% of judges used the quote tool; Appendix C limits | Not checked | Unverified | None |
| Chandna details (482 tokens, 88.6%, 49%→72%) and Vaccaro et al. 2024 figures | Not checked | Unverified. Leads only. | None |
| Schoeffer's authors | JAIR PDF header | The review lists three; there are five: Schoeffer, Jakubik, Vössing, Kühl, Satzger | None |

**The review's structural points: true, but left for you, because they need new argument.**
- **Premise E as the "common root".** The abstract and §4 (line 144) say all three arguments rest
  on Premise E. §§6–7 never use it. Either narrow the claim or show where E enters II and III.
- **The regress.** Proposition 1(1) adds "check the verifier", but checking a verifier is rarely
  inside 𝒟.
- **II* and III* leave verificationism.** P2.3b and III* are non-verificationist, so §8's label
  "bounded verificationism" and §9's "every version" need splitting or qualifying.
- **Literature gaps.** Dewey/Schön, Bainbridge, Vaccaro et al., social epistemology, the EU AI Act
  Art. 14(4)(d), and SCHUFA. None was checked here. Treat them as leads.
- **Prose and placement.** The title metaphor, the method appendix, a standalone gloss of Paper 1's
  objections, and the voice.
