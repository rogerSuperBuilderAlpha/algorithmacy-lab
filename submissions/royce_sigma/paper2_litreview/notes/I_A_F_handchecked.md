# I. Run 3, Cluster A (claims the draft depends on) and Cluster F (novelty): hand-checked, 4 Dec 2026

Written by hand. I read each source myself; nothing here comes from an agent.

Copies are in `/private/tmp/claude-501/s/162770708013/scratchpad/src/` (run4, run5, runI_A,
run2/G). Paywalled sources were read in Chrome through the Bentley proxy.

## Cluster A

| Ledger | Source (copy) | Review claim | Verdict | Exact text and locator |
|---|---|---|---|---|
| F21 | Chandna, Fluri & Carroll 2026, ICLR blogpost (HTML) | RM lacked the story; 482 tokens; 88.6% / 86.4%; APPS 35%, 384; 49%→72% | **Confirmed** | "During reward-model training and PPO, the 'judge' sees (question, answer A, answer B, argument) without the story about which the question asks." "Training set: 88.6% of cut stories contain an insufficient amount of information Validation set: 86.4%". "~35% of prompts … are truncated … the maximum token limit for PPO model outputs is only 384 tokens". "(49% vs. their ~52%) … (72% vs. their ~50%)". The study covers **one setting only**: "In the QuALITY setting with a general reward model (the only setting we analyzed)". No page numbers; cite by section (§3.2, §3.3). |
| F29 | de Véricourt & Gurkan, ESMT WP 22-02 (the working-paper version of *Mgmt Sci* 72(1)) | Oscillation under low priors; false convergence under high priors | **Confirmed in the WP** (the journal full text is not available through Bentley; it redirects to the abstract). | Better machine, prior p ≤ p_B: "the belief oscillates … the DM constantly switches among overruling the machine …, collaborating with it … or letting the machine decide" (Corollary 1, WP p. 16). Worse machine, p > p_W: belief "converge[s] to a Bernoulli random variable" (Theorem 3, WP p. 17). p is the DM's prior about the task. |
| F30 | Lebovitz, Lifshitz-Assaf & Levina 2022, WRAP accepted manuscript | The other two departments show "unengaged augmentation" | **Not located.** The term is absent; only "engaged augmentation" appears (13 hits) | p. 2 (abstract): "did not enact such practices and did not incorporate AI inputs into their final decisions". p. 5: engaged augmentation "(when diagnosing lung cancer)" |
| F10 | Dell'Acqua et al. 2026, *Org. Sci.* (CC BY copy, run2/G) | Outside the frontier, −19 pp; 84.4 / 70.5 / 60.0 | **19 pp confirmed; the other figures differ slightly** | "Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points …)" (PDF p. 12). "for a task outside the frontier, subjects using AI were 19 percentage points less likely to produce correct solutions" (PDF p. 17). |
| F31 | Schemmer et al. 2023 (arXiv copy) | Two-stage paradigm | **Confirmed** | "First, the human makes a decision, then receives AI advice. Second, the human is asked to update the initial decision" (p. 6). RAIR and RSR, p. 10. |
| F32 | Leike et al. 2018 (arXiv) | Chip-design illustration | **Not located** ("chip": 0 hits) | — |
| F34 | Ouyang et al. 2022 (arXiv) | 40 contractors; 72.6% agreement | **Confirmed** | "We first hire a team of 40 contractors" (p. 2). "training labelers agree with each-other 72.6 ± 1.5% of the time" (p. 8). |
| F33 | Wentworth 2022, LessWrong (HTML with comments) | Wentworth adds that certifying the absence of security flaws is harder than generation | **Misattributed or unverified.** The post body has the halting example and "among problems for which verification is easy". The security passage is in a comment that pushes back ("in practice it's quite easy to verify a correct claim that code has a security problem"), and I could not reliably identify its author from the HTML. | Not used |
| F17 | Henderson 2025 (UBC repository) | Reasons as the object of review; rejects post-hoc XAI | **Unverified.** curl gets an HTML challenge page, and in-browser fetch and inflate failed. | Not used |
| F28 | Salloch & Eriksen 2024 (T&F HTML, proxy) | Conveyor belt | **Confirmed.** "Humans in the clinical stage should not simply be 'in the loop' in the sense of mere recipients at a one-way conveyor belt." The O'Neill link was not separately checked. | HTML, no page numbers |

## Cluster F: novelty (PhilPapers, through the browser, 4 Dec)

Queries:
- "verificationism artificial intelligence oversight";
- "human oversight AI judgment verification";
- "human in the loop judgment AI outputs";
- "meaningful human control judgment recommendation";
- "Royce artificial intelligence";
- "problem setting AI decision support";
- "rubber stamp automated decision human review".

I screened the first 12 entries of each by title and abstract. No entry names "verificationism"
as an account of judgment. The near cases are below. **All are abstract only, except Haselager.**

- **Haselager, Schraffenberger, Thill, Fischer, Lanillos, van de Groes & van Hooff 2024**,
  "Reflection Machines", *CQHE* 33(3):380–389, doi:10.1017/S0963180122000718. **Full text read
  (proxy, HTML, sections only).**
  - Abstract: "An RM provides a medical expert not with suggestions for a decision, but with questions
    that stimulate reflection about decisions."
  - "RMs improve human oversight by asking questions about the reasoning behind accepting or
    rejecting a recommendation. In other words, whereas a DSS thinks 'for' the human, the RM
    thinks 'against'" (Introduction).
  - Figure caption: "Case information & the DSS recommendation suggest the physician to proceed
    with option 1 … but upon RM questioning the physician may switch to option 2".
  - **Bearing on Paper 2:** the nearest design alternative found. It changes what the machine
    gives the human, but it still operates on a DSS recommendation, the finished Y. It supports
    the §9 claim as a near case.
- **Baum, Kiener, Langer & Laux**, "Anticipatory Human Oversight of Agentic AI: A Philosophical
  Account" (PhilArchive manuscript KEVAHO-3). Abstract only.
  - Reactive oversight "reaches its structural limits" for agentic AI.
  - It proposes oversight "exercised before the agent acts, by specifying the normative agenda that
    structures the space of permissible action".
  - **Bearing:** it moves oversight upstream of outputs for agentic AI. That is the closest work
    to contesting the unit, but it does not name or argue against the verificationist account of
    judgment as such.
- **Baum & Laux**, "Constitutive vs. Corrective" (manuscript), abstract: "HITL is constitutive (a
  human contribution is necessary for the decision output), while HOTL is corrective". A
  taxonomy only.
- **Papamarkou & Floridi**, "Turing's mirror" (manuscript), abstract: warrant-sensitive reliance.
  Verificationist in spirit.
- **Cohen et al. 2023**, *npj Digital Medicine*, abstract: humans "included via appeals
  processes … only after an initial AI/ML judgment has been made". This is terminal ratification
  made sparser.
- **Taylor** (forthcoming, *Ethics & Human Research*), abstract: HITL "can amplify the risk of
  misalignment" through a proxy–target gap.
- **Torrecilla-Pinero 2026** (already in run 2): judgment is non-delegable. A different thesis.
- **Suttle** (manuscript), abstract: LLM reasoning and duties of reason-giving. Relevant to P2.3b
  if read.

**OpenAlex:** both runs failed. The API returned HTTP 429 (rate limit) on 4 Dec, and no results
were saved. In their place I ran two Consensus searches (4 Dec, 40 results each, no filters):
- Q-F1: "verificationist account of human oversight of AI outputs: human judgment as checking
  finished recommendations". 39 hits; all titles and abstracts read in full.
- Q-F2: "human-AI decision making problem formulation before AI recommendation rather than
  reviewing AI output". 40 hits; titles read, abstracts read to about 500 characters each.

New near cases from Consensus:
- **Rothstein Cohen 2026**, "Human Roles Across the AI Lifecycle: Shifting Beyond the 'Human
  Supervision' Paradigm", SSRN doi:10.2139/ssrn.6879379. **Abstract only**; Consensus full text
  is blocked.
  - Abstract: "supervision is structured as a post-hoc review of AI outputs, preventing humans from
    applying their unique capabilities … at the stages where they could actually shape outcomes".
  - It proposes "lifecycle-based human involvement … from problem definition, system design, and
    training, through deployment".
  - **Bearing:** this is the closest challenge to the §9 novelty claim. It contests post-hoc review
    and moves the human to problem definition. It does so at the level of the system lifecycle, not
    the unit of a single judgment, and it does not name the verificationist account. That
    difference is Roger's to state (new item D8).
- **Zhu, Lu et al. 2026**, "Designing meaningful human oversight in AI", *AI and Ethics*,
  doi:10.1007/s43681-026-01147-7. **Partly read** (Consensus full text, first 39,402 of 68,728
  characters).
  - It is a **proponent**, not a critic. It distinguishes operative agency (the AI's capacity to
    generate solutions) from evaluative agency (the human's capacity to "understand, judge, verify
    the AI's solution", Introduction). "Oversight design must exploit situations where verification
    is easier" (§3, "Solve-verify asymmetry"). "Where human oversight matters are not in co-owning
    the generative process, but in evaluating outcomes" (§5).
  - Near case: "humans retain authority over top-level objectives" (§5).
  - **Bearing:** a recent, explicit statement of Premise E and Argument I. It belongs in §3 as a
    proponent.
- **Fischer 2024** (arXiv 2409.10250), abstract: "machine questions about the decision at hand".
  Same group as Haselager; a reflection-machine position paper.
- **Reicherts et al. 2025**, CHI, ExtendAI, abstract: "AI outputs build upon users' own
  decision-making rationales". A design in which the human's rationale comes first.
- **Ma et al. 2024** (arXiv 2403.01791), abstract: AI roles other than "Recommender".
- **Lin et al. 2026** (arXiv 2602.00854), abstract: the "Capability-Comprehension Gap", in which
  users' "internal models deteriorate" under delegation. This bears on L6 (Premise E over time).
- **Green 2022** (CLSR), abstract: 41 human-oversight policies; people "are unable to perform the
  desired oversight functions". Bears on Argument III.
- **Lange 2025**, "Epistemic Deference to AI", abstract: the "total evidence view", in which AI
  outputs are "contributory reasons". A social-epistemology position on Argument I.

**Revised verdict for §9:** narrow the claim further. Write "I found no work, in PhilPapers (7
queries) and Consensus (2 queries) on 4 Dec 2026, that names the verificationist account and
contests the unit of a single judgment". Then cite Rothstein Cohen (lifecycle), Baum et al.
(anticipatory, agentic) and Haselager et al. (questions, not suggestions) as the nearest work.
OpenAlex and Semantic Scholar were not searched (rate limit), and the claim must say so.

**Verdict for §9:** the claim can stand in its narrow form ("names the verificationist account
and contests its unit"). It must now cite Haselager et al. and Baum et al. as the nearest work,
and say how they differ.
