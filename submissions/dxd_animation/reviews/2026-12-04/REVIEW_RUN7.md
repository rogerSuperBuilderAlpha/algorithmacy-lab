# Review of COURSE_v3 and PAPER_v3 against library run 7

Written by Claude (Opus 5.5) by hand, 4 Dec 2026, from the run-7 cards (`dxda-lib-2026-12e`) and the cards and
held texts they point to. Every factual claim is in the verification table (§8) with a card key and locus. This
review edits neither paper. The fixes in §6 are for Roger to apply, change or decline.

Card status: 24 run-7 cards written, verified by an independent S6 agent and hand-checked by me
(`library/hand_check/part7.md`). 28 more
approved works were not fetched: most wait on one save in Roger's browser, three need interlibrary loan
(`library/BROWSER_LIST.md`). Where a point
rests on an abstract only, it says so.

## 1. In brief

The R23 thesis survives, but its evidence now sits unevenly across its three terms. Order and content
selection change what people choose: three new studies show it on behaviour, not ratings. Display timing and
display form mostly do not change understanding at normal reading rates: five studies find no effect or a
ratings-only effect, and the effects that do appear come from rate exceeding the reader or from taking control
away from the reader. The paper's §3.4 sentence that the evidence "shows effects on understanding and
decisions, not only on ratings" for "all three properties" is now too broad for display.

Three findings need action before submission. (1) P3b's fail condition, that the counterpart "can infer the
private limits", has been observed in agent-to-agent settings in three held texts; "Support: untested" is no
longer accurate. (2) PAPER l. 97, "Gonzalez (1996) supplies the one test against decisions", is wrong as
worded; González and Kasper (1997) and Henz Luehrmann and Byrkett (1989) also test animation against decision
quality, and González and Kasper's abstract reports that for one of two tasks "decision quality did not vary by
transition effect". (3) Lachman (1997), read in full, proposed a user agent that negotiates with a site agent
and decides how much to reveal about its user. The "adds the counterpart" and "private keys" sentences narrow,
and both precedent lists must name him. The final novelty clause survives.

The §7.4 study needs two design changes: its clause-break condition is an active treatment, not a neutral
control, and H5 (reader-paced over system-paced) has no support in the animation literature and some against
it.

## 2. Verdict per topic group

### F23. Dynamic and generated text as display (13 cards)

**Order and content selection: supported, on behaviour.**
- Epstein and Robertson (2015) held search results and pages constant and varied only their order; the order
  moved stated voting preference. People who noticed the bias shifted more, not less (45.0%, against 36.3% for
  those who did not). This is the nearest existing study to "content becomes a frame choice" by an interested
  intermediary, and it is also a rival precedent (§4).
- Hur et al. (2026) varied only the position of an option; position changed incentive-compatible commitment,
  not liking. Two limits matter for an agent: the outcome is commitment to an option already chosen, and when
  people watched someone else search, order had no effect (F(1, 1198) = 0.05, p = .820). An agent's reply is
  closer to someone else's search than to one's own (my reading). The firsthand–secondhand contrast itself rests on an
  interaction of p = .052.
- Sun et al. (2026): with the display fixed, what an LLM's rationale said (correct or flawed, certain or not)
  moved trust and advice adoption. It did not move accuracy, and the answer was always correct, so lower
  adoption after a flawed rationale is unwarranted doubt as much as detection.

**Display timing and form: mostly null at normal rates.**
- Sun et al. (2026): when the rationale appeared (with the answer, after a delay, on demand) had "no reliable
  presentation-format effects". Underpowered (about 22–23 per group) and the authors say not to
  over-interpret it, but it is the nearest test of P0's display arm on generated text, and it is null.
- Kang and Muter (1989): four display-paced formats with content, order and total time held constant gave
  comprehension of 56, 57, 56 and 52%, no reliable difference; readers clearly preferred smooth scrolling.
- Rayner et al. (2016), reviewing RSVP: at normal rates and equal time, losing look-back and preview "do not
  markedly undermine text understanding"; the costs come from running faster than the reader and from removing
  pauses at sentence ends.
- Zhou et al. (2025) and Zhu et al. (2026): pace and pausing moved ratings and felt workload only; Zhou found
  no statistical support for speed-specific effects, and Zhu's participants kept correctness across all
  conditions in simple tasks.
- Zacks et al. (2009): film cuts "by themselves" did not make people perceive event boundaries; changes in
  the content did.

**Display effects that do appear: rate and reader control.**
- Harvey et al. (2018): static text beat scrolling text on inference (t(29) = 4.78 and 4.14). Static text was
  also reader-paced, so pace and visibility are confounded.
- Masson (1983): a pause after each sentence improved comprehension with word time held equal
  (F(1,30) = 5.42).
- Kang and Muter (1989): raising the display rate lowered comprehension, but rate is confounded with
  exposure time.
- Xiao et al. (2025) document the operator's side: the stream's rate is set by the service to free compute,
  with the user "(Unaware of Change)". This supports §3.4's premise that one system sets the display. But the
  authors assume, without testing, that pace above reading speed makes no difference to the reader.

**Animation as such.** Berney and Bétrancourt's (2016) meta-analysis gives animation over static graphics
g = 0.226 (95% CI 0.12–0.33), with 59.3% of comparisons showing no difference. Ploetzner et al. (2021): animation
won for learning motions and a single picture won for arrangements. Both bear on the model's selection rule:
the field's own evidence is that animation helps conditionally, and which display helps depends on what must
be seen. That fits the paper's claim that the rule decides, not animation wholesale.

**Verdict:** P0's support column ("partial") stands but should name its parts: for on order and content
(choice, commitment, adoption); against or null on display timing and form at normal rates; display effects
only when rate exceeds the reader or control is removed. Detection, the P0 outcome the study measures, is
still untested by any held study.

### F24. Rival accounts (1 card; 7 approved works await Roger's browser)

- Inderst and Ottaviani (2012; working-paper copy) model the triad's structure in full: a customer who must
  buy through an adviser, private information, sellers paying to steer. Disclosure of commissions lowers them,
  but can lower efficiency, and "disclosure reduces the adviser's incentives to acquire information in
  advance", even when sellers are symmetric. Its benefit to the customer "crucially depends" on the customer
  inferring rationally. This is a formal rival to P2a and to the "co-optive, triadic" framing: economics
  already has the triad as common agency with conflicted advice, and it predicts that disclosure can backfire.
  What it leaves out is the paper's ground: its customer is a rational Bayesian, so opacity is assumed away,
  and nothing in it concerns display, staging or keys.
- Salvi et al. (2026; held in full in the research library, cited in neither paper): conversational steering
  nearly tripled selection of sponsored products (61.2% against 22.4%), and "Explicit 'Sponsored' labels do not
  significantly reduce persuasion". This is direct evidence against a bare disclosure label, which is P2a's
  comparison arm. P2a predicts the disclosing label beats a bare one; Salvi shows the bare one does little, so
  P2a's bar is set by a label that fails.
- Not carded (browser list): Cain et al. 2005 and 2011, Loewenstein et al. 2011, Sah et al. 2019,
  Ben-Shahar and Schneider 2014, Bernheim and Whinston 1986, Luguri and Strahilevitz 2021, Qin 2026. The review
  makes no claim from them.

**Verdict:** §7.1's third point (labels can reassure, the labeler is interested) is right but omits the two
strongest rivals: disclosure can backfire in equilibrium (Inderst & Ottaviani) and sponsored labels did not
reduce LLM persuasion (Salvi et al.).

### F25. Human factors foundations (4 cards; 5 approved works await Roger's browser)

- Berger et al. (2026) re-analyse ten datasets: "people cannot discriminate well enough between correct and
  incorrect AI advice"; explanations showed "no clear overall patterns" of better discrimination; the gain
  came from a procedure (an independent human judgment first), not a display. This raises the bar for P5b:
  decision craft must beat a procedural fix, and explanation, the nearest existing "decision content", did
  not raise d′.
- Marusich et al. (2026): narratives "increased reliance on AI, but both when the AI prediction was correct
  and incorrect", the shape P5a predicts. The discrimination result is exploratory with no test reported, and
  every explanation condition streamed word by word while prediction-only did not, so display and
  explanation are confounded.
- Benk and Miller (2026): recommendation designs shifted the evidence threshold while performance and d′ did
  not differ. Support for scoring c beside d′ in §7.4, which the paper already does. Do not cite their claim
  that thresholds fell over time: the text and Figure 3 disagree.
- Peters and Scharlau (2025): an instruction to stay sceptical "led to no change in performance, with a small
  tendency to worsen"; a drop in AI accuracy from 90% to 75% did not register in self-reported trust. This
  supports §7.1's fifth point (being told helps less than experiencing) and the paper's preference for
  bounding over a notice. It does not test P4a's staged cue.

**Verdict:** P5a's "mixed" can add Marusich et al. (with its confound) and Kang and Muter (preference moved,
comprehension did not). P5b stays untested, with a higher bar. The Sarter and Woods, Endsley and Stanislaw and
Todorov texts are on the browser list; the paper's Table 1 row citing Endsley 2017 and Mumaw et al. 2001 stands
as is.

### F26. Primary craft and theory sources (Lachman carded; rest on the browser list)

- Note 3 is now confirmed against held texts, not abstracts alone: Stark and Vanden Broeck (2024) write "actors,
  assets, and activities"; Burrell (2016) names "opacity as technical illiteracy". Both papers' §1 say
  "behaviors" and "technical specialization". These are wrong words in paraphrase, not misquotations, but a
  reviewer who knows the sources will notice.
- Silvio: the papers cite Silvio (2019, p. 52) for the definition of animation. Crossref's chapter records put
  p. 52 on the last page of chapter 1 (pp. 18–52); neither the book's records nor the 2010 article's abstract
  contain the definition's words. L. Stark (2024) cites 2019, p. 52; Maeda and L. Stark (2025) cite 2010. Until
  one is read, cite the definition "as quoted in L. Stark, 2024" (Note 4 stands).
- Thomas and Johnston: ruling D5 stands (cited only through Lasseter and Chang & Ungar).
- Rayner, Fischer and Pollatsek (1998) and Saenger (1997): still unread (Note 9 stands).

### F27. Gaps in the model (4 cards plus held pointers)

- **P3b (traceable intent).** Its fail condition is that the counterpart "can infer the private limits". Three
  held texts report this in agent-to-agent settings:
  - Alavi and Nozari (2026): "seller-side inference from dialogue alone recovers willingness to pay nearly
    one-for-one", and the leakage "cannot be mitigated at the prompt level".
  - Liu (2026): models "disclose the principal's reservation value in 2-80% of episodes"; one disclosing
    sentence erased the surplus.
  - Zhu et al. (2025): buyer agents "reveal their budget easily", sellers anchor on it, buyers accept.
  None tests people, and none tests the paper's split of private keys from shared notes. But each shows the
  leak the split is meant to stop. "Support: untested" should become "against in agent-only settings;
  untested in people", and the paragraph introducing private keys (PAPER l. 115) can cite the risk it answers.
- **P6 (boundary).** Hale and Gratch (2026) is not a test: the buyer was always GPT-4o, so each dispute had one
  person, and joint gains were only marginal (p = .056). Erlei et al. (2022) shape the test instead: only 12.5%
  of counterparts chose to bargain with an autonomous AI delegate, and those who did demanded more (228
  against 190 coins). A P6 study must measure whether the counterpart accepts the agent before measuring
  gains, must count failed deals, and must not assign counterparts to the triad. The second study in §7.4's
  last paragraph needs this.
- **P4c (bounding).** Biswas et al. (2026): people updated beliefs about AI accuracy at about half the Bayesian
  step (σ̂ = 0.52). That supports the premise that a person tracks an unannounced change slowly, which is why
  bounding should help. The paper does not test announced or unannounced change within a task, and its
  carry-over across tasks was not detected within persons (p = .414).
- **P7 (designers).** Yildirim et al. (2023): practitioners used the People + AI Guidebook mostly after
  testing or launch, and for education and cross-functional communication. P7's comparison arm (designers
  given a list of principles) should expect guidelines to be used late and as persuasion, not for placement.

### F28. Scope (2 approved works await Roger's browser; held pointers)

- R23 says the stream is a sequence of "pixelated images". Jones (2026, held in full) applies Silvio's
  animation to voice interfaces, and Choi and Fischer (2026; abstract only, approved, browser list) report
  that for screen-reader and voice users, system output and screen-reader speech "compete for the auditory
  channel". The sound case is a scope question for Roger (§7).
- Agent-to-agent: Zhu et al. (2025) is the case §7.5 sets aside; see P3b above.
- Culture: neither paper's limits paragraph names its sample or culture.

### F29. Novelty

See §5.

## 3. Does the R23 thesis survive?

Yes, in a narrower form. R23 claims that content, order and display are the animation, and §3.4 argues that the
animation reading fits better than the text reading because in a stream one system sets all three. Three
readings of the new evidence compete.

**Reading 1: the thesis holds as drafted.** For it: order and content changed behaviour (Epstein & Robertson;
Hur et al.; Sun et al.); the operator sets the display rate for its own reasons (Xiao et al.); display effects
appear when the reader loses control (Harvey et al.; Masson). Against it: the nulls on display at normal rates
(Sun et al.; Kang & Muter; Rayner et al.; Zhou et al.; Zhu et al.).

**Reading 2: only content and order matter; "display" is idle.** For it: the same nulls, and Zacks et al.'s
finding that content changes, not cuts, make event boundaries. Against it: display effects that depend on
control and rate (Harvey et al.; Masson; Rayner et al.'s costs above reading speed) and Ploetzner et al.'s
task-dependent advantage. A display that is idle at normal rates is still a lever the operator holds, and
Xiao et al. show it being pulled.

**Reading 3: the text reading suffices.** For it: Rayner et al. and Masson are reading research, and they
already locate the display effects in control and pacing, as §3.2 says. Against it: the content and order
effects are not effects on how fixed words are read; they are effects of which words, in what order, a party
chose. That is §3.4's own argument, and the new evidence strengthens it.

The evidence favours a thesis that leans on content and order as frame choices and treats display as the
weakest of the three: a lever that matters when it takes control from the reader or outruns them. §3.4's
claim that the evidence shows effects "for all three properties" should be narrowed accordingly (fix P2).

## 4. New contrasts and rival accounts

For §7.1 (PAPER) and "What Cuts Against the Model" (COURSE), in order of weight:

1. **Display nulls.** Sun et al. 2026; Kang & Muter 1989; Rayner et al. 2016 (above).
2. **The leak P3b would prevent has been observed** (agents only): Alavi & Nozari 2026; Liu 2026; Zhu et al. 2025.
3. **Disclosure can backfire or fail:** Inderst & Ottaviani 2012 (in equilibrium); Salvi et al. 2026 (LLM
   persuasion, labels).
4. **Explanation did not raise discrimination:** Berger et al. 2026; Marusich et al. 2026.
5. **Order effects vanish for someone else's search:** Hur et al. 2026.

Rival accounts a reviewer may name: the search engine manipulation effect (Epstein & Robertson 2015) as prior
evidence that an interested ranking changes choice; common agency and conflicted advice (Inderst & Ottaviani
2012); and the RSVP literature (Rayner et al. 2016) as the text reading's own account of display effects. The
paper names none of the three.

## 5. The novelty sentence

Sources searched and dates are in `library/triage/RUN7_G.md` ("Gap search record"): Crossref, arXiv and
Semantic Scholar through `tools/search.py`; four Consensus searches; the MIT Media Lab thesis page; the run-3
gap check of 3 Dec; and OpenAlex, rerun after its quota reset on 5 Dec (167 new F29 hits, all titles read, the
five nearest abstracts read; `RUN7_G.md`, addendum). The OpenAlex leg changed no verdict. It adds one precedent
PAPER l. 133 could name: a taxonomy of functional interface animation built from communication functions and
platform guidelines (Ávila Muñoz et al., 2021; abstract only), which selects animation by function but not by
decision competencies and has no intermediary.

| Sentence | Verdict | Basis |
|---|---|---|
| PAPER l. 97 "Gonzalez (1996) supplies the one test against decisions" | **Wrong as worded** | González & Kasper 1997 and Henz Luehrmann & Byrkett 1989 also test animation against decision quality (abstracts; both on the browser list) |
| PAPER l. 85 and COURSE l. 63 (González 1996 transition result) | Stands, with a flag | González & Kasper (1997, abstract): for one task "decision quality did not vary by transition effect"; for the other, gradual transitions beat abrupt ones. Whether 1997 reports the 1996 data is [unverified] |
| PAPER l. 113 (perception move: label whose interest) | Stands | Lachman's animation shows how strong a recommendation is, not whose interest produced it |
| PAPER l. 115 (keys; counterpart; shared notes) | **Narrows** | Lachman's user agent "negotiates with the site-based agent" and chooses "how much it wanted to reveal about its user" (PDF p. 36). What stays new: the person, not the agent, sets the keys. A caution: in Lachman's email sketch the author wrote the sender priorities by hand (p. 34), so a person setting an agent's inputs is not new either; what is new is keys split into private and shared |
| PAPER l. 133 precedent list; COURSE equivalent | **Narrows** | Must add Lachman 1997 (agent animation with a counterpart) and González & Kasper 1997 (a framework of animation properties judged by decision quality) |
| PAPER l. 205 final clause | **Survives, with less margin than it looks** | Needs all three terms: animation craft, decision competencies, an interested intermediary that binds a counterpart. Jaiswal 2026 selects chart types by the decision and calls a chart "good or bad for a particular decision, task and reader" (static, no intermediary, no data); a referee could read that as selection by the reader, and the defence is that Jaiswal never makes the reader's competencies the selection rule. Lachman selects prominence by message importance (no decision competencies); his p. 36 "how much it wanted to reveal" implies a site agent whose interests differ, so do not claim he has no interested counterpart |
| COURSE l. 172 final clause | Survives, thinner | It lacks "binds a counterpart"; Lachman's negotiating agent comes closer to it than to PAPER's |

A safe form (a note for Roger, not manuscript prose): "I found no work that selects animation techniques by the
competencies a person needs to decide through an intermediary that serves another party, in Crossref, arXiv,
Semantic Scholar and Consensus searches (3–4 Dec 2026) and Lachman (1997)."

Notes 11 (PAPER) and 12 (COURSE) can close: the thesis has been read in full and its card verified. One page ("Overview of Thesis") is missing from the copy held; the MIT DSpace copy would close that.

## 6. Ranked fixes

Length: PAPER stands at 9,997 of 10,000 words with references (CHANGES_v3 §I), so every addition needs an equal
cut. COURSE stands at 4,092 body words, about 14.9 pages at 275 words a page; about 30 words remain under 15
pages (my computation: 15 × 275 = 4,125). Word costs below are my estimates of the smallest edit.

### PAPER

| # | Fix | Where | Cost | Suggested cut |
|---|---|---|---|---|
| P1 | P3b support: "untested" → against in agent-only settings, untested in people; cite Alavi & Nozari 2026, Liu 2026 or Zhu et al. 2025 (one is enough) | l. 150 | +20 and 1 reference (about 25) | §7.3's Hoerl analogy (l. 189, about 70 words) |
| P2 | §3.4 "The evidence bears on all three properties": narrow display to "when it outruns the reader or takes away control"; add one display null (Sun et al. 2026 or Kang & Muter 1989) | l. 85 | +25 and 1 reference | same |
| P3 | "Gonzalez (1996) supplies the one test" → "an early test"; optionally add González & Kasper's mixed transition result | l. 97 | −1 to +20 | none for the minimum |
| P4 | Name Lachman 1997 in the precedent list and narrow "adds … the counterpart" to "a counterpart the person keys" | l. 133 | +20 and 1 reference | §7.2 second sentence (Tan et al. quotation) |
| P5 | §7.4: add the continuous stream as a second baseline for H2, since clause breaks are themselves an active treatment (Masson 1983, p. 273; Zhu et al. 2026) | l. 195 | +15 | none if H5's sentence is cut (P6) |
| P6 | §7.4 H5: state that animation evidence favours system pacing (Berney & Bétrancourt 2016), or drop H5 and keep reader pacing as a check | l. 195 | −15 to +15 | — |
| P7 | §7.1 third point: add that disclosure can backfire (Inderst & Ottaviani 2012) and that "Sponsored" labels did not reduce LLM persuasion (Salvi et al. 2026) | l. 176 | +30 and 2 references | §3.3 García García sentence (it repeats Bhat's point) |
| P8 | §1: "behaviors" → "activities"; "technical specialization" → "technical illiteracy" (Note 3) | l. 41 | 0 | — |
| P9 | Silvio: cite the definition "as quoted in L. Stark, 2024" until Silvio is read (Note 4) | §1 | +5 | — |
| P10 | §7.4 last paragraph: the second study must measure counterpart acceptance first (Erlei et al. 2022) | l. 197 | +15 and 1 reference | — |

P1–P4 and P8 are corrections; the rest strengthen the paper. If only 3 words are free, do P3 and P8 (no net
cost) and choose the others against cuts.

### COURSE

| # | Fix | Cost | Suggested cut |
|---|---|---|---|
| C1 | Same as P8 (Note 4 there) | 0 | — |
| C2 | Precedent list and final novelty clause: add Lachman 1997; consider adding "that binds a counterpart" as in PAPER | +15 | one sentence of the Perception, Attention and Cognition section |
| C3 | "What Cuts Against the Model": add the display nulls (one citation) and the P3b leak (one citation) | +40 | the Statement on Generative AI Use, if the venue does not count it; otherwise a Table 1 note |

## 7. Decisions only Roger can make

1. **R23 and sound.** Either add a scope limit (the model covers visual streams) or widen "pixelated images" to
   cover speech (Jones 2026 already reads voice interfaces as animation). Note 5's "pixelated" question joins
   this one.
2. **The weight of "display".** Keep display as an equal third term, or say in the thesis that content and
   order carry the evidence and display matters when it takes control from the reader (§3).
3. **P3b.** Restate it so that it can still fail in people, given that it already fails for agents; or move the
   agent result into the proposition's support column and keep the wording.
4. **H5.** Keep, invert, or drop.
5. **Which rivals to name** within the word cap: SEME (Epstein & Robertson), common agency (Inderst &
   Ottaviani), RSVP (Rayner et al.).
6. **Browser list.** 28 approved works are unfetched (three need interlibrary loan): the four that matter most for the papers are González &
   Kasper 1997, Henz Luehrmann & Byrkett 1989 (both bear on l. 97), Silvio 2019 chapter 1 and Silvio 2010 (the
   definition).

## 8. Verification table

Card loci are numbered as in each card's `## Loci` section. "Body" means the card's text, checked by S6 and S7.
Pointer cards outside this library are named by path.

| Claim in this review | Source | Locus |
|---|---|---|
| Epstein & Robertson varied only order | `epstein2015search` | locus 3 (Study 1, para 4) |
| aware subjects shifted more, 45.0% vs 36.3% | `epstein2015search` | locus 18 (Study 2, para 9); 36.3% in body |
| Hur: order effect null for secondhand search, F(1, 1198) = 0.05, p = .820 | `hur2026converting` | locus 25 (p. 960) |
| Hur: interaction p = .052; commitment not choice | `hur2026converting` | locus 24; body, limits (1) |
| Sun: "no reliable presentation-format effects"; content moved adoption, not accuracy | `sun2026when` | loci 1, 13, 14, 17 |
| Sun: about 22–23 per group; "should not be over-interpreted" | `sun2026when` | body (Figure 1 text); locus 33 (p. 43) |
| Kang & Muter: 56, 57, 56, 52% | `kang1989reading` | locus 7 (p. 36) |
| Kang & Muter: preference for smooth scrolling; rate lowered comprehension | `kang1989reading` | locus 2 (p. 33); body, locus 11 |
| Rayner et al.: "do not markedly undermine text understanding" | `rayner2016so` | locus 18 (p. 27) |
| Rayner's 75%/50% retelling vs Schotter's 84%/71% | `rayner2016so` locus 8; Schotter text p. 1224 | `hand_check/part7.md`, batch 2 |
| Zhou: no support for speed effects | `zhou2025thoughtful` | locus 14 (p. 11) |
| Zhu: correctness held across conditions; clause pauses welcomed as "thinking time" | `zhu2026just` | loci 16, 18 |
| Zacks: cuts "by themselves" do not cause boundaries | `zacks2009segmentation` | locus 10 |
| Harvey: F(2, 58) = 32.33; t(29) = 4.78 and 4.14; static also reader-paced | `harvey2018reading` | loci 9, 11; body (confound) |
| Masson: F(1,30) = 5.42; "could produce even better comprehension" | `masson1983conceptual` | loci 16, 19 (pp. 272–273) |
| Xiao: "(Unaware of Change)"; pace above reading speed assumed irrelevant | `xiao2025streaming` | locus 19; loci 5, 6 |
| Berney: g = 0.226 (0.12–0.33); 59.3% no difference; system-paced g = 0.309 | `berney2016does` | loci 1, 9, 2 |
| Ploetzner: animation for motions, picture for arrangements | `ploetzner2021when` | locus 11 (d = 2.33); body |
| Inderst & Ottaviani: disclosure lowers commissions; can lower efficiency | `inderst2012competition` | body, §§3–4 (WP pp. 3–4; S6 notes) |
| "disclosure reduces the adviser's incentives to acquire information in advance" | `inderst2012competition` | locus 16 (WP p. 29) |
| "crucially depends" on rational inference | `inderst2012competition` | locus 10 (WP p. 21) |
| Salvi: 61.2% vs 22.4%; "Sponsored" labels do not significantly reduce persuasion | `~/iit-playground/pyphi-experiments/dissertation/research/library/salvi2026.md` | abstract, quoted verbatim in that card (l. 12) |
| Berger: "cannot discriminate well enough"; "no clear overall patterns" | `berger2026beyond` | loci 1, 14 |
| Marusich: reliance rose "both when the AI prediction was correct and incorrect"; discrimination exploratory; streaming confound | `marusich2026human` | loci 2, 3; body (S6 confirmed) |
| Benk: threshold shifted with performance identical; Fig. 3 vs text | `benk2026same` | locus 1; S6 notes |
| Peters: "no change in performance, with a small tendency to worsen" | `peters2025interacting` | locus 8 (p. 10) |
| Peters: 90%→75% not seen in self-reported trust | `peters2025interacting` | body (p. 12; S6 confirmed) |
| Stark & Vanden Broeck: "actors, assets, and activities" | `stark2024principles` (monograph library) | p. 1 abstract locus (card l. 75) |
| Burrell: "opacity as technical illiteracy" | `burrell2016how` (monograph library) | p. 1 abstract locus (card l. 74) |
| Silvio p. 52 is the last page of ch. 1 (pp. 18–52) | Crossref chapter records | `triage/RUN7_D.md` |
| Alavi & Nozari: "recovers willingness to pay nearly one-for-one"; "cannot be mitigated at the prompt level" | `~/iit-playground/monograph_library_local/pdfs/alavi2026when/alavi2026when_arxiv.txt` | abstract; I matched both strings in the text today |
| Liu: "disclose the principal's reservation value in 2-80% of episodes" | arXiv 2607.02814 abstract | fetched and read today |
| Zhu et al. 2025: buyer agents "reveal their budget easily" | `zhu2025automated` | locus 11 (p. 7) |
| Hale: buyer always GPT-4o; joint points p = .056 | `hale2026ai` | loci 4, 14 |
| Erlei: 12.5% chose the AI; 228 vs 190 coins | `erlei2022for` | body (Table 2, pp. 7–8; S6 confirmed); locus 2 |
| Biswas: σ̂ = 0.52; carry-over within persons p = .414 | `biswas2026belief` | loci 14, 19 |
| Yildirim: use for education and communication | `yildirim2023investigating` | locus 2 |
| Lachman: user agent "negotiates with the site-based agent"; "how much it wanted to reveal about its user" | `lachman1997animist` | PDF p. 36; I matched both in the decoded text today |
| Lachman cites González 1996 for smooth transitions | `lachman1997animist` | PDF p. 45; matched today |
| González & Kasper: one task "decision quality did not vary by transition effect" | Crossref abstract, 10.1111/j.1540-5915.1997.tb01332.x | fetched and read today |
| Henz Luehrmann & Byrkett test animation against decision quality | `triage/RUN7_G.md` row R1 | abstract only (Consensus record); [unverified] beyond it |
| Jaiswal: selects chart types by decision; static only; "decision, task and reader" | `jaiswal2026decision` | pp. 7, 9; loci 30–32 (Conclusion); I matched the last string today |
| Lachman: author set sender priorities by hand (p. 34); one page missing from the copy | `lachman1997animist` | S6 notes |
| Choi & Fischer: "compete for the auditory channel" | `triage/RUN7_F.md` row 1 | abstract only (Consensus record) |
| PAPER at 9,997 words; COURSE at 4,092 | `CHANGES_v3.md` §I | — |
