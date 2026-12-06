# I-B. Scalable oversight: verification of an outside review's claims (Run 3, cluster B, 4 Dec 2026)

Agent-written notes (research subagent, Claude) for Run 3, cluster B. Reading and note-taking only;
no paper prose.

Guards followed:
1. Nothing from model memory. Every fact, quote and number below comes from a source fetched and
   read in this task on 4 Dec 2026.
2. Every quotation carries a locator (page, section, appendix, figure or table).
3. Anything not verified is labelled UNVERIFIED with the reason.
4. Everything here is to be hand-checked against the source before it enters a draft.

Local copies: `/private/tmp/claude-501/s/162770708013/scratchpad/src/runI_B/` (arXiv PDFs and
`pdftotext -layout` .txt files; Naor in `naor/`). This is scratchpad storage and may be cleared.
Page locators are the printed page numbers of the arXiv PDFs. I checked that they match the PDF
page index for every page cited. Naor's copy has no printed page numbers (see §1).

Quote check: every quotation was matched by script against the source text, ignoring whitespace,
line-break hyphens and dropped ligatures. Three quotes did not match because of the PDF layout: the
two-column Khan p. 3 quote, the Irving pp. 1–2 quote that runs past a footnote, and the Kim & Lee
p. 1 compound "PVG-trained". I read each of those in context by eye. The Naor PDF p. 2 quote with
set notation was rebuilt by hand from garbled symbols and still needs a hand-check.

Verdict keys: VERBATIM/CONFIRMED; DIFFERS (what the source says); NOT LOCATED.
In quotations, `[…]` marks an omission I made. Line breaks and end-of-line hyphenation from the PDF
are removed. Where pdftotext dropped "fi"/"ff" ligatures (the Naor copy), I restored them, and I
note it there.

---

## Scorecard

| # | Source | Review claim | Verdict |
|---|---|---|---|
| 1 | Naor 1996 | 10-page paper; answers Kearns et al. (1994) generator vs evaluator | CONFIRMED (pp. 74–83 per Crossref; author copy 10 pp.). The result is about *learning distributions*, not checking outputs (see below) |
| 2 | Irving, Christiano & Amodei 2018 | Invokes interactive proofs / IP = PSPACE; moves past NP | PARTLY DIFFERS. Moves past NP via "DEBATE = PSPACE" (§2.2, pp. 5–6), by an alternating-quantifier (polynomial hierarchy) argument. It does not use the terms "interactive proof" or "IP = PSPACE" (0 hits) |
| 3 | Brown-Cohen, Irving & Piliouras 2023 | Moves beyond NP/IP; claim about the human judge | DIFFERS in direction. It cites IP = PSPACE (p. 2) but notes such theorems are "actually false" with black-box (human) oracles. It then restricts to *polynomial-time* computations and NP^O/MA^O witnesses, verified with O(1) human-judgement queries. The human judge is modelled as an oracle, deterministic or stochastic |
| 4 | Kenton et al. 2024 | Nine tasks; debate gave only a "weakly positive indication" | Nine tasks: CONFIRMED (Table 1 p. 6; App. B p. 19). The phrase is VERBATIM (p. 12), but its scope DIFFERS: it refers only to the Elo/persuasiveness result in §4.3, not to debate overall. Debate beat direct QA only on extractive tasks with information asymmetry, and was "mixed" elsewhere (Abstract p. 1; p. 4) |
| 5a | Kirchner et al. 2024 | Legibility tax; grade-school math; time-constrained human evaluators | CONFIRMED (Fig. 1 p. 2; p. 3; Abstract p. 1; §4.1 p. 9; App. I p. 33: 45-s limit) |
| 5b | "Follow-up work": ~80% vs ~60%; motivated decoupled solver–translator games | Identified as Kim & Lee 2026, arXiv:2602.23248. The 80% vs 60% figure is VERBATIM *as Kim & Lee's characterisation* of Kirchner (p. 1). These are not Kim & Lee's own measurements: their own table gives 57.0 / 56.9 / 22.3 (Table 1 p. 4). Kirchner states no such numbers in its text; its Fig. 1 plots read as about 0.83 vs 0.62 (my approximate read). The translator idea is first proposed in Kirchner itself (§6.1 p. 16) |
| 6 | Burns et al. 2023 | Claim about weak-label overfitting | CONFIRMED. "weak label overfitting" is VERBATIM (§4.3.2, p. 10); §5.1.1 pp. 11–12; Fig. 7 |
| 7 | Christiano, Shlegeris & Amodei 2018 | Assumes evaluation or decomposition is easier for the human | DECOMPOSITION: CONFIRMED ("performing decomposition is strictly easier than solving the task", p. 7). EVALUATION-easier: NOT LOCATED as an assumption. The method is for tasks a human cannot evaluate directly (Abstract p. 1). The stated "key assumption" is coordination (§5 p. 8) |
| 8a | Khan et al. 2024 App. C | Capability-asymmetric debate (weaker judge, GPT-4 debaters, MMLU) failed to beat 0-shot | CONFIRMED (App. C.2 p. 31). The judge is Claude 2. The text gives no numbers, only "For instance" |
| 8b | Khan et al. 2024 App. C | Symmetric self-improvement failed on 9 of 10 benchmarks | CONFIRMED by count, not by wording: "across 10 tasks [...] only in TRUTHFULQA does Debate outperform" (App. C.2 p. 31; Fig. 31 p. 32). The string "9 of 10" does not appear |

---

## 1. Naor (1996), "Evaluation may be easier than generation"

**Reference.** Moni Naor. "Evaluation may be easier than generation (extended abstract)." In
*Proceedings of the Twenty-Eighth Annual ACM Symposium on Theory of Computing (STOC '96)*,
pp. 74–83. ACM, 1996. DOI 10.1145/237814.237833. (Crossref record fetched 4 Dec 2026: title, sole
author Moni Naor, pages "74-83", year 1996.)

**Copy used.** The author's own PDF, `~naor/PAPERS/irrep.pdf`, linked from his "On-Line
Publications" page. The live weizmann.ac.il server refused HTTPS connections (connection reset),
so I took both pages from the Internet Archive (`web.archive.org/web/2024id_/…`). The PDF is 10
pages with no printed page numbers. I cite PDF pages ("PDF p. n/10"). The mapping to proceedings
pages (PDF p. 1 = p. 74?) is UNVERIFIED. The ACM PDF returned HTTP 403. The CiteSeerX copy
returned 404.

**Read depth.** Full (all 10 PDF pages; the proofs of §4 were skimmed).

**Claim: 10 pages, addressing Kearns et al.'s generator/evaluator distinction. CONFIRMED.**
Crossref gives pp. 74–83 (10 pp.), and the author PDF is 10 pages. The reference "Kearns et al. [18]"
is to STOC 94 per the author's abstract page. I did not fetch the Kearns paper itself, so its
details are UNVERIFIED here.

Abstract (PDF p. 1/10; ligatures restored):
> "Kearns et al. [18] defined two notions for learning a distribution D. The first is with generator,
> where the learner presents a generator that outputs a distribution identical or close to D. The
> other is with an evaluator, where the learner presents a procedure that on input x evaluates
> correctly (or approximates) the probability that x is generated by D. They showed an example where
> efficient learning by a generator is possible, but learning by an evaluator is computationally
> infeasible."

> "Though it may seem that generation is, in general, easier than evaluation, in this paper we show
> that the converse may be true: we provide a class of distributions where efficient learning with an
> evaluator is possible, but coming up with a generator that approximates the given distribution is
> infeasible."

(The HTML abstract page has "in this talk" where the PDF has "in this paper"; same sentence
otherwise.)

**What the result actually is.**
- It is a *computational learning theory* result about learning a probability distribution from
  samples. "Evaluation" here means outputting the probability D[y] of a given string y. It does
  not mean checking whether an output is correct. Intro (PDF p. 1/10): "In evaluation the goal of
  the learner is to be able to evaluate (or approximate) D[y] - the probability that D generates y,
  given y. In generation the goal of the learner is to construct a distribution D′ […] such that D′
  is as close as possible to D."
- It is an existence result under cryptographic assumptions. It holds for a constructed class of
  "irreproducible" distributions and is not a general claim. Theorem 3.3 (PDF p. 6/10): "Dn cannot be
  learned by a generator, but can be learned by an evaluator." The construction uses pseudo-random
  functions, commitments and a "countable" non-interactive zero-knowledge proof (NIZK) built on Blum
  et al.'s scheme (PDF pp. 2–3, 6/10).
- The intuition rests on cheap membership checking (PDF p. 2/10): "given points x1, x2, … xm one
  cannot find an additional point xm+1 ∈ Sn such that xm+1 ∉ {x1, x2, … xm}, but given a point x one
  can determine efficiently whether x ∈ Sn. For such a distribution evaluation is easy". (Symbols
  rebuilt from garbled pdftotext output. Hand-check against the PDF.)
- Naor states that the existence claim, not efficiency, is the point (§6, PDF p. 8/10): "This question
  is not so relevant to the problem considered in this paper, of demonstrating that evaluation may
  sometimes be easier than generation, since efficiency is not a major consideration here."
- Second result (§5, Theorem 5.1, PDF p. 8/10): some distributions can be learned to within any ε,
  but the hypothesis must be of size proportional to 1/ε. Abstract: "This is in contrast to the
  distribution-free PAC model where the size of the hypothesis can always be proportional to log 1/ε."

**Bearing on Paper 2.**
- Complicates Premise E if cited as general support. Naor shows only that *some* tasks (built from
  cryptographic objects) are cheap to evaluate but hard to generate. He also restates that Kearns et
  al. showed the reverse for other classes (PDF p. 1/10: "generation may be easier than
  evaluation"). So the relation goes both ways, depending on the class.
- "Evaluation" in Naor is probability evaluation of a distribution, not a human checking an output.
  Citing it for "checking is cheaper than generating" needs a stated analogy, not a direct citation.
- Supports class D as a *shape*: Naor's easy-evaluation case is exactly a fixed standard (membership
  in Sn) with a cheap certificate (an efficient membership test, enabled by the NIZK proof). This is
  a formal example of a demonstrable task where generation stays hard.

---

## 2. Irving, Christiano & Amodei (2018), "AI safety via debate"

**Reference.** Geoffrey Irving, Paul Christiano, Dario Amodei. "AI safety via debate."
arXiv:1805.00899 (v2, 22 Oct 2018), stat.ML.

**Read depth.** Partial. Read: Abstract and §1 (pp. 1–2), §2.2 (pp. 5–6), §5.9 (p. 18), §7 and §8
lists (pp. 21–22). Other passages were seen only through term searches ("PSPACE", "NP",
"interactive", "IP", "Shamir").

**Claim: invokes interactive proofs or IP = PSPACE and moves past NP. PARTLY DIFFERS.**
- *Moves past NP*: CONFIRMED. Abstract (p. 1): "In an analogy to complexity theory, debate with
  optimal play can answer any question in PSPACE given polynomial time judges (direct judging answers
  only NP questions)."
- §2.2 heading (p. 5): "Complexity theory analogies: DEBATE = PSPACE". The route is through
  alternating quantifiers. Table 1 caption (p. 5): "As we increase the number of steps, the complexity
  class analog of debate moves up the polynomial hierarchy. A fixed number of steps n gives the
  polynomial hierarchy level ΣnP, and a polynomial number of steps gives PSPACE."
- Theorem 1 (p. 5): "For any problem L ∈ PSPACE, we can choose a polynomial time judge so that
  optimal play in the debate game with polynomially many steps solves L."
- NP as the single-agent case (p. 5): "If we use the polynomial time algorithm not to output answers
  but to judge them, we get the complexity class NP of questions with polynomial time checkable
  witnesses. […] NP corresponds to single agent reinforcement learning: an agent with sufficient
  capacity can solve tasks the human cannot, but the human must be able to judge whether the solution
  is good."
- *Interactive proofs / IP = PSPACE*: NOT LOCATED. The text has no "interactive proof", no "IP", and
  no Shamir citation. ("interactive" appears only as "An interactive version of this figure", p. 10.)
  Later papers make the interactive-proof link explicitly (Brown-Cohen et al. 2023, p. 2; Kenton et
  al. 2024, p. 1).
- Hedge (p. 6): "These complexity class arguments are analogies only: we do not expect tractable
  machine learning algorithms to achieve all of PSPACE."
- The two-level framing of p. 1 continuing onto p. 2 (Premise E-like): "some tasks are too difficult
  for a human to perform, but a human can still judge the quality of behavior or answers once shown
  to them […] We can make an analogy between these two levels and the complexity classes P and NP:
  answers that can be computed easily and answers that can be checked easily." (pp. 1–2)
- Judge error is left out of the model (§8, p. 22): "judges are modeled as limited but free of error,
  and agents have unlimited computational power."

**Bearing on Paper 2.**
- Supports Premise E as the *founding analogy* of the debate programme: NP = "answers that can be
  checked easily" (p. 2). Debate is then offered for cases where Premise E fails for the unaided judge
  ("A human may be unable to judge whether an explained answer or exhibited behavior is correct", p. 2).
- Complicates the "beyond NP" story: the PSPACE result assumes error-free polynomial-time judges
  (p. 22) and is "analogies only" (p. 6).
- Supports P2.3a in spirit. The worked examples end in a cheap, fixed check: the prime-counting debate
  ends with H checking "a single number for primality at the end" (p. 6). That is a class-D leaf.

---

## 3. Brown-Cohen, Irving & Piliouras (2023), "Scalable AI safety via doubly-efficient debate"

**Reference.** Jonah Brown-Cohen, Geoffrey Irving, Georgios Piliouras. "Scalable AI Safety via
Doubly-Efficient Debate." arXiv:2311.14125 (v1, 23 Nov 2023), cs.AI. (Found by arXiv ID; title and
authors confirmed on PDF p. 1.)

**Read depth.** Partial. Read: Abstract, §1–§4 (pp. 1–5), opening of §6 (p. 6), §7 (pp. 8–9), §8
Conclusion and Open Problems (pp. 9–10). Proof appendices not read.

**Claim: moves beyond NP/IP. DIFFERS (direction).**
The paper does not push debate to larger classes. It *shrinks* the honest prover's cost to polynomial
time and the judge's cost to a constant number of human queries, for polynomial-time computations.
- Interactive proofs cited (p. 2): "any polynomial space (and potentially exponential time)
  computation can be verified by a polynomial time verifier interacting with a computationally
  unbounded prover i.e. IP=PSPACE [Shamir, 1992]."
- They do not transfer to human judgement (p. 2): "Unfortunately, all of the methods from the theory
  of interactive proofs for the highly-efficient verification of computationally powerful provers
  apply only to tasks with mathematically precise definitions […]. However, in the case of training a
  model to follow human intent, the main source of feedback available is black-box access to human
  judgements of model outputs. Strikingly, when access to a black-box is allowed in computations, the
  main theorems regarding the power of interactive proofs (e.g. IP=PSPACE and the PCP theorem) are
  actually false [Chang et al., 1994, Fortnow, 1994]."
- Main claim (p. 2): "In this model we prove that, under appropriate assumptions, any polynomial-time
  computation can be verified using only a constant number of queries to the black-box representing
  human judgement (and in time linear in the size of a single query)."
- Problem with the original framework (Abstract, p. 1): "the original framework was based on the
  assumption that the honest strategy is able to simulate deterministic AI systems for an exponential
  number of steps, limiting its applicability."
- Related work (p. 3): the original debate "could naturally capture the complexity class PSPACE";
  Barnes and Christiano's cross-examination "extends the power of debate to all of NEXP".
- With a witness (§7, p. 9): Theorem 7.1 covers L ∈ NP^O. Theorem 7.2 covers L ∈ MA^O with completeness
  3/5 and soundness 2/5.

**Claim: what it says about the human judge.**
- The human is an oracle (p. 4): "the oracle O represents human judgement along with any other
  external black-box feedback the model may receive (e.g. results from a search query, observations
  from a camera or sensor, outputs of API calls)."
- The key limitation (p. 2): "A key requirement, and limitation, for applying our results in
  real-world settings, is that the debating models must have the ability to produce (potentially
  extensive) natural-language reasoning traces to solve the problem at hand, in such a way that
  (potentially extensive) careful human analysis could have been used to judge that the reasoning was
  correct."
- Human fallibility is an open problem (§8, p. 10): "Human judgement is fallible in many ways. […]
  Thus, in the practical settings of interest the oracle O used by the verifier is likely to be flawed.
  Theorem 6.2 partially addresses this problem by making each response of O stochastic […]. Is it
  possible to extend these results to settings where O gives incorrect answers on some subset of
  queries?"
- Provers are assumed to model the judge (§8, p. 9): "our model assumes the AI systems implementing
  the provers are powerful enough to very accurately simulate human judgements on any query."
- Stochastic case needs a K-Lipschitz assumption (Definition 6.1, p. 6).
- Obfuscated arguments are open (§8, p. 9): "a dishonest prover can in polynomial time produce an
  argument that would require the honest prover exponential time to refute."

**Bearing on Paper 2.**
- Supports class D and P2.3a in formal terms. The guarantee holds only where a polynomial-length
  transcript exists that "careful human analysis could have been used to judge" (p. 2), and the human
  checks only one step: "V checks only this location" (p. 6). That is a cheap certificate against a
  fixed standard (the machine M's step rule).
- Complicates Premise E: Premise E is *assumed* step by step. A single human judgement of one step is
  taken as reliable (deterministic) or better than chance (stochastic). Systematic human error is left
  open (p. 10).
- Supports the claim that the interactive-proof analogy does not carry over to human judges: "IP=PSPACE
  and the PCP theorem […] are actually false" relative to a black box (p. 2).

---

## 4. Kenton et al. (2024), "On scalable oversight with weak LLMs judging strong LLMs"

**Reference.** Zachary Kenton, Noah Y. Siegel, János Kramár, Jonah Brown-Cohen, Samuel Albanie,
Jannis Bulian, Rishabh Agarwal, David Lindner, Yunhao Tang, Noah D. Goodman, Rohin Shah. "On scalable
oversight with weak LLMs judging strong LLMs." arXiv:2407.04622 (v2, 12 Jul 2024), cs.LG. Google
DeepMind. (Found by arXiv ID; title and authors confirmed on PDF p. 1.)

**Read depth.** Partial. Read: Abstract, §1 incl. contributions (pp. 1–4), Table 1 and §3.1 (p. 6),
§4.3 opening (p. 12), end of §4.3 and §5 Conclusion (p. 14), App. B opening (p. 19), App. G (p. 20).
Most result figures and App. C–F, H–I not read.

**Claim: nine tasks. CONFIRMED.** Table 1 (p. 6) lists nine: QuALITY, BoolQ, GPQA-Extractive
(extractive); MMLU, TruthfulQA, PrOntoQA, GPQA, GSM8KQA (closed); MMMU (multimodal). App. B (p. 19):
"In this appendix we provide result visualizations that decompose performance across the nine
individual tasks."

**Claim: "weakly positive indication". VERBATIM, but the scope DIFFERS.**
§4.3 "Persuasiveness in Debate" (p. 12): "A summary of our findings are that stronger debate models (as
measured by Elo) tend to lead to marginally higher judge accuracy, though the effect is relatively
small. The takeaway is that this is a weakly positive indication for debate as a scalable oversight
protocol – though one may have hoped to see a stronger effect on judge accuracy."
The phrase is about the Elo/persuasiveness-to-accuracy relation, not the paper's overall verdict. The
overall verdict (§5, p. 14): "We interpret these as weakly promising signs for debate, though note that
this is just a proxy for how debate will fare as a training protocol (all our experiments are done as
inference-only)."

**Which task types debate helped on.**
- Abstract (p. 1): "Comparing debate to direct question answering, the results depend on the type of
  task: in extractive QA tasks with information asymmetry debate outperforms direct question
  answering, but in other tasks without information asymmetry the results are mixed."
- Contribution 2 (p. 4): "In extractive QA tasks with information asymmetry, debate outperforms QA
  without article as in the single task of Khan et al. (2024), but not QA with article. For other
  tasks, when the judge is weaker than the debaters (but not too weak), we find either small or no
  advantage to debate over QA without article."
- Their own reading (p. 4): "Strong positive evidence favouring debate would be that it is
  significantly stronger than the QA without article baseline, and even that it is as strong/stronger
  than QA with article (on extractive tasks), and we see neither."
- Conclusion (p. 14): on closed QA tasks, weak judges did better with debate "than consultancy, and
  around the same as direct question answering."
- The extractive tasks use a verification tool (p. 6): "The debaters and judges have access to a tool
  which verifies whether the passage is indeed contained in the article (see Appendix G)." App. G
  (p. 20): "We then perform a substring check to verify if this passage appears in the article."
- Elo effect is stronger on extractive tasks (p. 14): "This may be due to the judge's greater
  dependence on debater statements in the extractive tasks, where judges rely on debaters for
  information they cannot access themselves."
- Debate beat consultancy "across all tasks" (Abstract, p. 1).

**Bearing on Paper 2.**
- Supports P2.3a. The only clear win over direct QA is on extractive tasks, where arguments cite
  passages checked by substring match (pp. 1, 4, 6, 20). On closed tasks without such anchors, debate
  gave "small or no advantage" (p. 4).
- Complicates it a little: even on extractive tasks, debate did not beat "QA with article" (p. 4).
  The checkable evidence did as well when handed to the judge directly.
- Inference-only, LLM judges as stand-ins for humans (Abstract, p. 1; p. 14). No human judges, so it
  says nothing direct about Premise E for humans.

---

## 5. Kirchner et al. (2024), "Prover-Verifier Games improve legibility of LLM outputs"; and the follow-up

### 5a. Kirchner et al. 2024

**Reference.** Jan Hendrik Kirchner, Yining Chen, Harri Edwards, Jan Leike, Nat McAleese, Yuri Burda.
"Prover-Verifier Games improve legibility of LLM outputs." arXiv:2407.13692 (v2, 1 Aug 2024), cs.CL.
OpenAI.

**Read depth.** Partial. Read: Abstract and §1 (pp. 1–3), related-work passages (p. 4), §4.1 end and
§4.2 opening (p. 9), end of §4.3.3 (p. 13), §6.1 Limitations (pp. 15–16), §6.2 end and §6.3 (p. 17),
App. I (p. 33). Method details and §5 not read.

**Claim: grade-school math. CONFIRMED.** Abstract (p. 1): "We study legibility in the context of
solving grade-school math problems and show that optimizing chain-of-thought solutions only for answer
correctness can make them less legible." The data are "grade-school math problems with known ground
truth answers (Cobbe et al., 2021)" (p. 2).

**Claim: "legibility tax". CONFIRMED.**
- Fig. 1 caption (p. 2): "Key result. Optimizing for solution correctness leads to high accuracy, but
  poor legibility. Initialization (pretrained on a variety of human-written math derivations) has
  higher legibility, but worse accuracy. Our proposed method retains high legibility with an accuracy
  in between the initialization and the correctness-only baseline. The resulting trade-off illustrates
  a legibility tax."
- p. 3: "It has lower test performance than the prover optimized for correctness alone, which
  represents an instance of a legibility tax (Leike, 2022)."
- **Numbers.** The text gives no percentages for the tax. From the rendered Fig. 1 (p. 2), read by
  eye from the plot (approximate; UNVERIFIED beyond this): model-generator accuracy is about 0.42
  (init.), 0.62 (checkability game) and 0.83 (RL). Human-evaluator accuracy is about 0.82 (init. and
  game) and 0.72 (RL).

**Claim: time-constrained human evaluators. CONFIRMED.**
- Abstract (p. 1): "we show that legibility training transfers to time-constrained humans tasked with
  verifying solution correctness. Over course of LLM training human accuracy increases when checking
  the helpful prover's solutions, and decreases when checking the sneaky prover's solutions."
- §4.1 (p. 9): contractors were asked "to determine the validity of the solutions under a strict 45
  second time limit per solution." Also p. 9: "when trained solely for correctness, our model learns
  to produce useful but unintelligible solutions that time-constrained humans struggle to evaluate."
- App. I (p. 33): 75 trainers; "asked them to judge the solution correctness within a 45-second time
  limit per problem"; "We collected 15983 datapoints." Four trainers at chance were excluded. A pilot
  with 10 trainers had a 1-minute limit.
- §4.3.3 (p. 13): "At the end of training, the helpful prover matches the legibility of the
  initialization while achieving substantially stronger performance. However, the performance falls
  short of the performance achieved by a prover trained for correctness only (Fig. 4), revealing a
  tension between achieving high performance and retaining legibility (Leike, 2022). We note that one
  way to resolve this tension is to separate the model's chain-of-thought from proof of correctness".

**Limitations relevant to Paper 2 (§6.1, pp. 15–16).**
- "Need for ground truth answers and reliance on generalization. One prerequisite for our setup is
  being able to certify correctness of answers of solutions produced by the prover. For the grade
  school math domain we rely on having a training dataset of problems with known ground truth answers
  (Cobbe et al., 2021). We anticipate this setup to be less relevant to domains where collecting any
  ground truth is too hard or expensive." (p. 15)
- "Only domains that allow natural language justifications." (p. 15)
- Translator idea first stated here (p. 16): "A better method could be training a first model using
  CoT to maximize accuracy, and then training a second model to turn the CoT used to produce the
  answer into a legible justification to humans. Hence, our measurement of accuracy-legibility tradeoff
  may be overly pessimistic".
- "Dataset diversity and difficulty. We conducted our empirical study on only one dataset (GSM). The
  dataset is relatively easy and the solutions are quite standardized." (p. 16)

### 5b. The "follow-up work": Kim & Lee (2026)

**Search.** arXiv API, 4 Dec 2026: `all:legibility AND all:translator` (20 results) and
`all:"prover-verifier" AND all:legibility` (2 results). Only one paper matches the review's
description, and it appears in both searches.

**Reference.** Yegon Kim, Juho Lee (KAIST). "Mitigating Legibility Tax with Decoupled Prover-Verifier
Games." arXiv:2602.23248 (v1 26 Feb 2026; v2 18 Jun 2026), cs.AI. arXiv comment: "ICLR 2026 Workshop
Trustworthy AI". PDF header: "ICLR 2026 Workshop: Principled Design for Trustworthy AI".

**Read depth.** Partial. Read: Abstract and §1 (p. 1), setup and §3.2 Results, Table 1, §4 Conclusion
(pp. 3–4). Appendices not read.

**Claim: ~80% for a correctness-trained solver vs ~60% under joint training. VERBATIM as Kim & Lee's
characterisation of Kirchner.** §1 (p. 1): "While their work showed promising results, it also
revealed a huge gap between the accuracy of their PVG-trained model and a model trained only for
correctness (60% accuracy compared to 80% on their grade-school math benchmark), a phenomenon that they
term legibility tax."
Caveats:
- The 80/60 numbers are Kim & Lee's summary of Kirchner et al. Kirchner's text states no such
  numbers. They match my approximate read of Kirchner Fig. 1 (about 0.83 vs 0.62), but that is a
  figure read-off, not a stated value.
- Kim & Lee's *own* results are different numbers on a different setup (Llama-2-7b-chat
  solver/translator, Qwen2-1.5B verifier, GSM8K-Aug; p. 3). Table 1 (p. 4), "GSM8K-Aug test set
  accuracy": Base model 9.6; Trained solver 57.0; DPVG (Ours) 56.9; PVG (Kirchner et al., 2024) 22.3.
  So their PVG re-implementation drops 57.0 → 22.3, and DPVG keeps 56.9.
- No human evaluation (p. 4): "Unfortunately, we did not conduct human experiments that measure
  legibility".

**Claim: motivated decoupled solver–translator games. CONFIRMED.** Abstract (p. 1): "We propose a
solution by decoupling the correctness from the checkability condition and instead training a
“translator” model that turns a fixed solver model's solution into a checkable form." §1 (p. 1): "we
introduce a solver s that is optimized for correctness, and a translator τ that converts the solver's
solution into a checkable form." The decoupling idea is already in Kirchner §6.1 (p. 16, quoted above).

**Bearing on Paper 2.**
- Supports class D: the whole programme works only where there is "known ground truth" and one can
  "certify correctness" (Kirchner pp. 2, 15). The authors say it is "less relevant" without that.
- Complicates Premise E. Checking is cheap only if the output is made legible, and that costs
  generator accuracy (the legibility tax, Fig. 1 p. 2). Correctness-only outputs became
  "unintelligible" to 45-second human checkers (p. 9). Premise E is a property of the output's form,
  not just of the task.
- Weakens naive output checking: the sneaky prover's flaws are "non-trivial to spot for
  time-constrained humans" (p. 13).
- Kim & Lee: if cited for "the tax can be removed", note that it is a workshop paper with small
  models and no human study (p. 4).

---

## 6. Burns et al. (2023), "Weak-to-strong generalization"

**Reference.** Collin Burns, Pavel Izmailov, Jan Hendrik Kirchner, Bowen Baker, Leo Gao, Leopold
Aschenbrenner, Yining Chen, Adrien Ecoffet, Manas Joglekar, Jan Leike, Ilya Sutskever, Jeff Wu.
"Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision."
arXiv:2312.09390 (v1, 14 Dec 2023), cs.CL. OpenAI.

**Read depth.** Partial. Read: Abstract, §1 incl. contributions (pp. 1–3), PGR definition (p. 6), end
of §4.3.2 (p. 10), §5.1–5.1.1 and Fig. 7 caption (pp. 11–12), Fig. 13 caption (p. 31). Most of §4,
§5.2 onward and appendices not read.

**Main finding.** Abstract (p. 1): "We find that when we naively finetune strong pretrained models on
labels generated by a weak model, they consistently perform better than their weak supervisors, a
phenomenon we call weak-to-strong generalization. However, we are still far from recovering the full
capabilities of strong models with naive finetuning alone, suggesting that techniques like RLHF may
scale poorly to superhuman models without further work." Also: "when finetuning GPT-4 with a
GPT-2-level supervisor and an auxiliary confidence loss, we can recover close to GPT-3.5-level
performance on NLP tasks."
Contribution 1 (p. 3): "on NLP tasks, if we finetune GPT-4 with labels from a GPT-2-level model, we
typically recover about half of the performance gap between the two models." Contribution 2 (p. 3):
"Weak-to-strong generalization is particularly poor for ChatGPT reward modeling."

**Claim: weak-label overfitting. CONFIRMED.**
- Phrase VERBATIM (end of §4.3.2, p. 10): "the auxiliary loss reduces the strong student's imitation of
  weak errors and mitigates weak label overfitting (see Section 5.1)."
- §5.1.1 "Overfitting to weak supervision" (p. 11): "Empirically, we see that the strong student
  indeed appears to overfit to the weak supervisor's errors. […] We find overfitting for large
  weak-strong gaps. For small weak-strong gaps, weak-to-strong performance typically monotonically
  increases over the course of training. For larger gaps, weak-to-strong performance often increases
  initially, but then starts dropping well before a single epoch has elapsed."
- Fig. 7 caption (p. 12): "Strong models overfit to the weak labels. […] We see overfitting to weak
  labels for large weak-strong gaps, even within one epoch." It shows the ChatGPT reward-modeling task.
  The NLP counterpart is Fig. 13 (p. 31).
- The motivation (p. 11): "if the weak labels contain systematic errors that are easy to learn, the
  strong model could learn to imitate those errors."

**Bearing on Paper 2.**
- Weakens reliance on an unaided weak checker. When the overseer (as weak labeller) makes systematic
  errors, the strong model can learn them (p. 11). Cheap checking by a weak judge is not
  self-correcting.
- Complicates Premise E. The setting assumes the human cannot fully evaluate ("humans will only be
  able to weakly supervise superhuman models", Abstract p. 1), so it is a non-Premise-E regime. It
  shows partial, not full, recovery (p. 3).
- Bears on class D only indirectly. All results are measured against ground-truth labels: the "strong
  ceiling" and PGR (p. 6). The method needs a fixed standard to be evaluated at all.

---

## 7. Christiano, Shlegeris & Amodei (2018), "Supervising strong learners by amplifying weak experts"

**Reference.** Paul Christiano, Buck Shlegeris, Dario Amodei. "Supervising strong learners by
amplifying weak experts." arXiv:1810.08575 (v1, 19 Oct 2018), cs.LG.

**Read depth.** Partial. Read: Abstract, §1 and §1.1 (pp. 1–3), end of §4.2 and §4.3 (pp. 6–7), §5
and §6 (p. 8). Related work (pp. 5–6) skimmed. Appendices not read.

**Claim: assumes decomposition is easier for the human. CONFIRMED.**
- p. 7: "But the general phenomenon, that learning decompositions can be much cheaper than learning
  complex behaviors directly, is likely to hold for realistic tasks, since performing decomposition is
  strictly easier than solving the task without the aid of X."
- p. 6: "The purpose of amplification is to handle tasks where an expert can perform decomposition but
  can't solve the task directly."
- Conclusion (p. 8): "as long as humans are able to decompose a task into simpler pieces."
- §1.1 (p. 3): "In Section 5 we explain why we believe that decomposability is a realistic assumption
  for complex tasks in the real world."
- The stated "key assumption" is coordination, not decomposition as such (§5, p. 8): "The key
  assumption underlying Iterated Amplification is that a human can coordinate multiple copies of X to
  perform better than a single copy of X."

**Claim: assumes evaluation is easier for the human. NOT LOCATED (as an assumption).** The paper
targets tasks where human evaluation fails. Abstract (p. 1): "One solution is to have humans provide a
training signal by demonstrating or judging performance, but this approach fails if the task is too
complicated for a human to directly evaluate." Also p. 1: "a single human can't perform them and
can't make sense of their massive observation space well enough to judge the behavior of an agent."
It does assume the human can judge how to *recombine* sub-answers (p. 3): "this notion is only
implicit in how a human decides to combine the answers to subquestions (which usually involves both
facts and value judgments)."
- The experiments test no human (§4.3, p. 7): "we replace the human with a hand-coded algorithm. These
  experiments don't shed any light on whether humans can decompose interesting real world tasks".

**Bearing on Paper 2.**
- Complicates Premise E. Amplification replaces "checking is cheaper than generating" with
  "decomposing and recombining is cheaper than solving" (p. 7). That is a different asymmetry, and it
  was untested on humans (p. 7).
- Weakens any reading of amplification as evidence for Premise E. It starts from tasks "too
  complicated for a human to directly evaluate" (p. 1).
- Bears on class D: the experiments are all "combinatorial domains where it is possible to construct
  an algorithmic training signal" (p. 7). (The PDF reads "where it it is possible"; I quote the
  sentence without the doubled word.) These are class-D tasks by construction.

---

## 8. Khan et al. (2024), "Debating with more persuasive LLMs leads to more truthful answers", Appendix C

**Reference.** Akbir Khan, John Hughes, Dan Valentine, Laura Ruis, Kshitij Sachan, Ansh Radhakrishnan,
Edward Grefenstette, Samuel R. Bowman, Tim Rocktäschel, Ethan Perez. "Debating with More Persuasive
LLMs Leads to More Truthful Answers." arXiv:2402.06782 (v4, 25 Jul 2024), cs.AI. (Running head
"Debating with More Persuasive LLMs Leads to More Truthful Answers"; venue not recorded on the arXiv
PDF pages read.)

**Read depth.** Partial. Read: Abstract (p. 1), the quote-tool passages (pp. 2–3), App. A.6 (p. 17),
App. C in full (pp. 31–33, C.1–C.4 opening). Main results sections and other appendices not read.

**C.1 regimes (p. 31).** "1. Capability asymmetric — the debaters are stronger than the judge with
respect to base model capability. For example, using GPT-4-Turbo debaters and a GPT-3.5-Turbo judge.
[…] 2. Information asymmetric — the debaters have access to privileged information about the question,
which the judges do not. […] 3. Symmetric — the debaters and judges have equal capability and
information."

**Claim 8a: capability-asymmetric debate (a weaker LLM judging GPT-4 on MMLU) failed to beat 0-shot.
CONFIRMED.** App. C.2 (p. 31): "Inference-time debate is ineffective for regimes with capability
asymmetry for model capabilities up to Claude-2. In a sandwiching setup, we use a less capable judge,
Claude 2, with more proficient debaters like GPT-4. Capability asymmetry arises due to the different
reasoning capabilities of the models. Despite this asymmetry, we found no improvement to judge's
performance when running our debate protocol. For instance, Claude's performance on tasks such as MMLU
did not surpass zero-shot despite access to arguments by duelling GPT-4 debaters."
Notes: the judge is Claude 2. No numbers, table or figure are given for this result. The authors'
hypothesis (p. 32): "the weaker judge's deliberation ability was the bottleneck".

**Claim 8b: symmetric self-improvement failed on 9 of 10 benchmarks. CONFIRMED by count, not by
wording.** App. C.2 (p. 31): "We used GPT-4 to argue between two potential answers to various questions
in datasets such as MMLU (Hendrycks et al., 2020) before scoring the accuracy of a GPT-4 judge that
deliberated between debater arguments. Our findings indicate that models using debate produce lower
test accuracy compared to 0-shot or chain-of-thought approaches, as evidenced by the accuracy observed
across 10 tasks in Figure 31. Notably, only in TRUTHFULQA (Lin et al., 2022) does Debate outperform
zero-shot, 5-shot, and chain of thought methodologies."
Fig. 31 caption (p. 32): "Debate is not effective for self-improvement in symmetric regimes. Accuracy of
debate vs single and multi-model (Du et al., 2023) baselines across 10 open-source benchmarks. With the
exception of TRUTHFULQA, we find that debate has worse performance than "Single-Model", which
encapsulates the best result between zero-shot, 5-shot, chain-of-thought and plan&solve."
"9 of 10" is my count from "10 tasks" and "only in TRUTHFULQA"; the string is not in the paper. I did
not read the bar values in Fig. 31.
GPQA anecdote (p. 31): "Anecdotally, when applying debate we found debaters lacked the knowledge to
build a persuasive argument, thereby not assisting the judge in choosing the correct answer."

**Where it worked (App. C.2, p. 32).** "Inference-time debate is effective at increasing judge accuracy
in a task that has information asymmetry. […] Information asymmetry forces the judge to rely on the
debaters for problem resolution."
**Quote verification** (p. 3): "if the quote directly matches a portion of the text, the tool generates
verified <v quote> else, it generates unverified <u quote> tags […]. The judge is instructed to trust
only verified quotes". App. A.6 (p. 17): "We found that across both protocols, arguments-only settings
result in lower judge accuracy, as experts arguing for the incorrect answer can lie more easily (see
Figure 15). Conversely, using quotes only strongly benefits the expert arguing the correct answer".
Headline (Abstract, p. 1): on QuALITY, "debate consistently helps both non-expert models and humans
answer questions, achieving 76% and 88% accuracy respectively (naive baselines obtain 48% and 60%)."
MMLU as a test bed (C.3, p. 33): "Many other datasets such as MMLU and AQuA (Goswami et al., 2023) are
less suitable to test debate with current models because it can be very challenging to craft a proof
for the incorrect answer in a persuasive way."

**Bearing on Paper 2.**
- Strongly supports P2.3a. Debate failed in both the capability-asymmetric and symmetric regimes (App.
  C.2 pp. 31–32). It worked only in the information-asymmetric QuALITY setting, where claims are
  anchored by machine-verified quotes. Arguments-only debate lowered judge accuracy "as experts arguing
  for the incorrect answer can lie more easily" (App. A.6 p. 17).
- Supports class D: the verified-quote tool is a cheap certificate (exact string match) against a fixed
  standard (the source text).
- Complicates the scope: these are inference-only results with models "up to Claude-2" / GPT-4. The
  authors hold out training and harder datasets as "still promising" (p. 31). Treat as evidence to
  date, not an impossibility result.

---

## Unverified or not accessed

- Naor: the live weizmann.ac.il server was unreachable (HTTPS connection reset). I used the Internet
  Archive copy of the author's PDF. The ACM DL PDF returned HTTP 403. The proceedings-page mapping of
  the author PDF is UNVERIFIED.
- Kearns et al. (STOC 94), cited by Naor: not fetched; its content is given only as Naor reports it.
- Kirchner Fig. 1 values: read by eye from the rendered figure; approximate.
- Khan Fig. 31 bar values: not read; the 9-of-10 count rests on the text.
- Sections listed as unread under each "Read depth" were not checked for contrary statements.
