# Evaluation of every review finding (Run 3, 4 Dec 2026)

Written by hand. Each row of `REVIEW_LEDGER.md` gets a verdict: **accept**, **accept-mod**
(accept with a modification), **reject**, or **Roger** (his decision). Each verdict has a one-line
reason and its source.

Notes:
- `notes/I_A_F_handchecked.md` holds my own reading.
- `notes/I_B_*`, `I_C_*` and `I_DE_*` hold the agents' reading. Every quotation from them that
  goes into v3 I matched again against the downloaded copy; those are listed in AUDIT "Run 3".

## Fact claims

| ID | Verdict | Reason and source | Action in v3 |
|---|---|---|---|
| F1–F4, F6, F7, F13–F15, F18, F35 | accept (already in v2) | Verified 4 Dec (DRAFT_NOTES, V2_CHANGES) | Keep |
| F5 | reject | Royce *Trans.* p. 361, read in the scan; p. 387 is the 1951 reprint | None |
| F8 | reject | Pyae §IV.E p. 4 has 8.5% | Footnote gets the §IV.E locator |
| F9 | accept-mod | Naor is a STOC '96 extended abstract, pp. 74–83, about *learning a distribution*: "we provide a class of distributions where efficient learning with an evaluator is possible, but coming up with a generator that approximates the given distribution is infeasible". "Evaluation" there means computing a probability, not checking an answer. | §4: say what Naor shows, and that the alignment use borrows only the title |
| F10 | accept-mod | Outside the frontier, −19 pp is confirmed. The figures are 84.5% / 60% / 70.6%, not 84.4 / 70.5 / 60.0. The 0.87 retainment index comes from one experiment. | §4: add the outside-frontier result as evidence about checking (PDF pp. 12, 17) |
| F11 | accept-mod | Crossref: online 5 Nov 2024, vol. 35, art. 1, no print date | Bib keeps 2024, art. 1 |
| F12, F16, F37 | no action | Consistent or key-only | — |
| F17 | reject (unverified) | Henderson PDF unreadable here | Not used; Henderson is cited only for the verified pp. 417–418 |
| F19 | accept-mod | Khan App. C.2: "Inference-time debate is ineffective for self-improvement in symmetric regimes with current LLMs". The weaker-judge MMLU result is confirmed but has no numbers. The phrase "9 of 10" is not in the paper. | §6: one clause on App. C, without "9 of 10" |
| F20 | accept-mod | Kenton: nine tasks confirmed. "weakly positive indication" is verbatim (p. 12) but refers only to stronger debaters raising judge accuracy. The main result (p. 1) is that debate beats direct QA only "in extractive QA tasks with information asymmetry", and elsewhere "the results are mixed". | §6: cite the p. 1 result. This strengthens the scope claim for P2.3a. |
| F21 | accept-mod | Chandna confirmed. Note it is "the only setting we analyzed". | §4: say what the bugs were (the reward model never saw the story; passages truncated) and that fixing them reversed the result in that one setting. This supports the certificate point: the evaluator was cut off from the text that settles the answer. |
| F22 | accept-mod | Vaccaro et al. 2024: g = −0.23 [−0.39, −0.07] overall (p. 2295); decision tasks g = −0.27 (p. 2295); ">95%" of systems had humans make the final decision (p. 2297). The "about 85%" decision share in the text does not match Fig. 2's counts (344 of 370 or 378); do not use the 85%. | §4: one sentence on synergy losses in decision tasks where the human holds final say; §9: the evidence base is "finished Y reaches the human" |
| F23 | accept-mod | Kirchner: legibility tax confirmed (Fig. 1, p. 2); human evaluators had 45 s per task (App. I). The 80%→60% is Kim & Lee 2026's summary of Kirchner's figure, not a measurement. The method needs ground-truth labels (§6.1). | §4: legibility tax with Kirchner's own framing; no 80/60 numbers |
| F24 | accept | Bainbridge 1983 read in full (personal-site scan): skill decay (§1.1.1–1.1.2, pp. 775–776); "riding on their skills" (p. 776); monitoring "at some meta-level" and "an impossible task" (p. 776); Ephrath via Bainbridge, "checking the computer added to his workload" (p. 777, second-hand) | §4: Premise E is dated (see L6) |
| F25 | accept-mod | Art. 14(4)(d) is verbatim, but the clause continues "or to otherwise disregard, override or reverse the output"; the duty is on the provider, "as appropriate and proportionate". 14(4)(b) names automation bias. | §7: quote (b) and (d) in full as the legal form of P3.3; note that they are enabling conditions, not a ratification rule |
| F26 | accept-mod | SCHUFA ruling confirmed, but **conditional**: "where a third party … draws strongly on that probability value". The review's "whenever" is wrong. | §9: the strongest legal support for the claim that the decision sits upstream of the human |
| F27 | accept-mod | Sterz: four conditions verbatim, stated as "if and only if" (Def. 3.5). Not called "necessary and sufficient". The authors call the definitions intentionally vague. | §5 P1.3 and §7 P3.3: cite as conditions of effective oversight; note "does not mention the system's input at all" (p. 10) for §9 |
| F28 | accept | Conveyor belt confirmed | Keep |
| F29 | accept-mod | de Véricourt WP: oscillation (Corollary 1, WP p. 16), Bernoulli convergence (Theorem 3, WP p. 17) | §5 P1.3: calibration cannot be learned from checked cases alone. Cite the WP version for the mechanism. |
| F30 | reject | "unengaged augmentation" is not in Lebovitz | Keep v2's wording |
| F31 | accept | Schemmer sequential paradigm, p. 6 | §3: one clause (the human decides first, then sees advice) |
| F32 | reject | No chip-design example in Leike | None |
| F33 | reject | The security point is in a comment of uncertain authorship, and that comment argues the *opposite* (verifying a claimed vulnerability is easy) | Keep Wentworth for the halting example only |
| F34 | accept | 40 contractors (p. 2); 72.6% agreement (p. 8) | §6 P2.1: one clause, to show how local R is |
| F36 | reject (unverified) | Goldman's book not read; the SEP entry does not support the claim | Not used |

## Logic and formal

| ID | Verdict | Reason and source | Action in v3 |
|---|---|---|---|
| L1 | accept-mod | Both review inequalities agree with direct computation on 200,000 random draws (`scratchpad/formal/sdt_check_output.txt`). The "four of five regimes" could not be tested, because no parameters were given. | New Appendix B: the cost model and the two conditions, derived by hand, credited to the expected-cost framing; P1.2* refers to it |
| L2 | accept | Done in v2 | Keep |
| L3 | accept | "Adequate" is now defined by the Appendix B condition | I* and Prop. 1(1) cite Appendix B |
| L4 | accept-mod | Computed with my own parameters: with L = 100, false-alarm loss 20, check cost 2, override cost 1, f = 0.05, checking wins at (p, s) = (0.10, 0.6) and loses at (0.05, 0.5) | §5 P1.3: state the trap with these numbers, labelled illustrative |
| L5 | accept | Done in v2 | Keep |
| L6 | accept-mod | Bainbridge gives the mechanism (skills kept up only by use). Passi & Vorvoreanu report complacency "over time" (p. 13, synthesis claim). Neither measures checking cost against generation cost, so "c_ver rises over time" is Paper 2's inference and must be labelled so. | §4: add an index t to Premise E; I* and Prop. 1 name the condition that checkers keep generating |
| L7 | accept-mod | Irving: "DEBATE = PSPACE" (§2.2, p. 5) with judges "modeled as limited but free of error" (p. 22). Brown-Cohen: IP = PSPACE and PCP are "actually false" with black-box human judgement (p. 2). | §4.3: the complexity analogy goes past NP, but only for an error-free judge; with a black-box human judge the guarantees shrink |
| L8 | reject | See F33 | None |

## Structure

| ID | Verdict | Action |
|---|---|---|
| S1, S2, S3, S5, S7, S8 | accept (in v2) | Keep |
| S4 | accept | §9: add Dewey p. 108, SCHUFA, Sterz's "input" remark, and the Haselager and Baum near cases |
| S6 | accept | §6: Kenton p. 1 and Khan App. A.6 ("can lie more easily" without quotes, p. 17) |
| S9 | accept | See F29 |
| S10 | accept | See F21 |
| S11 | reject | See F17 |

## Literature

| ID | Verdict | Action |
|---|---|---|
| Lit1 | accept-mod | Koskinen 2023 (full text read via Consensus, 4 Dec; section locators only). §2: "Not everything scientists do can be double-checked". §6: Durán & Formanek's computational reliabilism, which rests on verification and validation, "describe[s] well" current practice but "is not compatible with the necessary trust view", because it does not distinguish trust from reliance. She does **not** reject V&V outright (my earlier note overstated this). §7: in decision-making, unlike science, "the opaque processes of human minds can be the basis for generally accepted decisions" (discussing Zerilli et al. 2019). That bears on rival A. This is the closest philosophical neighbour. Simion & Kelp, Alvarado and Freiman bear only indirectly (abstract or main sections). Goldman not read. → §9 cites Koskinen only. |
| Lit2 | accept-mod | Dewey 1938 pp. 104–108 read (OCR). Schön not accessible. Dorst & Cross abstract and snippet only. → §9 cites Dewey, and Dorst & Cross for the abstract claim only. |
| Lit3 | accept-mod | In: Bainbridge, Vaccaro, Buçinca (when the AI was wrong, unaided participants did better, 188:10–11; the "update" condition has the human decide first), Wagner (quasi-automation; agency criterion), Horvitz principles (8)–(9) ("doing less"; users "complete or refine"), Passi & Vorvoreanu cover page ("last line of defense"). Collins et al.: cite only for "partners in thought"; the "finished answers" contrast is the review's gloss, not theirs. Suchman: not accessible (restricted loan), skipped per Roger's ruling. |
| Lit4 | accept-mod | Kenton, Kirchner, Brown-Cohen and Irving go in. Burns ("about half" the gap recovered, p. 3; "weak label overfitting", p. 10) and Christiano ("performing decomposition is strictly easier than solving the task", p. 7) go in §4 as cases where the premise shifts from checking to decomposing or imitating. |
| Lit5 | accept | Art. 14(4)(b), (d); SCHUFA; Sterz |
| Lit6 | accept-mod | PhilPapers (7 queries) and Consensus (2 queries) done (`notes/I_A_F`). OpenAlex failed (HTTP 429). The novelty claim holds only in a narrower form: no work found that names the verificationist account and contests the unit of a *single* judgment. Rothstein Cohen 2026 (abstract only) contests post-hoc review at the lifecycle level and is the closest case. Cite it, Baum et al. and Haselager et al. Add Zhu, Lu et al. 2026 to §3 as a proponent of Premise E. |
| Lit7 | Roger | How Royce's formal point differs from Dewey's problem-institution is his to state. v3 supplies the anchors: Dewey p. 108 and Scanlan p. 181. |

## Prose and decisions

| ID | Verdict |
|---|---|
| P1 | Roger. v3 remains Claude's prose. |
| P2 | Roger (title). v3 keeps it. |
| P3 | accept-mod. P1.1 and P2.2 are already short. No further change. |
| D1, D3, D6, D7 | Roger. They remain [NEEDS]. The DR's suggestions are listed in V3_CHANGES for him to consider, not adopted. |
| D2, D4, D5 | Applied in v2 per the reviews; reversible |
| D8 (new) | Roger. How the unit-of-judgment claim differs from Rothstein Cohen's lifecycle involvement and Baum et al.'s anticipatory oversight. v3 states the difference factually and marks [NEEDS] for his stance. |
