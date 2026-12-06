# CRITIC_3 — what the library supports after run 3 (S9, run dxda-lib-2026-12)

> [Built by Claude (Fable 5.2 subagent), 2026-12-03, stage S9, run dxda-lib-2026-12.]

## What I read, and what I did not

Read this session:

- `INDEX.md`, `CRITIC.md` (the run-1 critic), `RUN_REPORT.md` (run 3 sections), `triage/DECISIONS.md` (run 3
  sections), `BROWSER_LIST.md` (run 3), and `../PAPER.md` lines 14–373.
- All 65 run-3 cards (`run: dxda-lib-2026-12`): the sections "What the paper uses it for", "Caution",
  "Verification" and "Hand-check" of each.
- 32 earlier cards, sections "What the paper uses it for", "Caution" and "Hand-check": `may2003using`,
  `takayama2011expressing`, `szafir2014communication`, `gonzalez1996does`, `thomas2001applying`,
  `lasseter1987principles`, `chang1993animation`, `kurian2025once`, `lewis2026invisible`, `pinhanez2017design`,
  `zhang2026narrative`, `schulz2019animation`, `ribeiro2012illusion`, `dragan2014analysis`, `hoerl2015seeing`,
  `stark2024animation`, `jones2026animating`, `maeda2025anthropomorphism`, `wu2026ainimation`,
  `shanahan2023role`, `cameron2024social`, `siskind2024would`, `gnewuch2022opposing`, `bhat2025dynamic`,
  `tan2026impact`, `weinmann2016digital`, `johnson2012beyond`, `silvio2010animation`, `silvio2019puppets`,
  `subramonyam2024bridging`, `chiou2023trusting`, `thomas1981illusion`.

Not read, stated plainly:

- **No source PDF.** Every statement about a source comes from its card. Where a card quotes the source, the
  quotation is the card's.
- **59 of the 91 earlier cards.** For those (most are abstract or metadata cards under c1, c2 and c6, plus
  `natale2019if`, `abercrombie2023mirages`, `anderl2024conversational`, `schwan2000do`, `smith2008edit`,
  `ruddell2008from`, `hollanek2023ai`, `endsley2017from`, `stanton2006distributed`, `chevalier2016animations`,
  `dragicevic2011temporal`, `wadi2026shopping`, `saracay2026beyond`, `shi2026siren`, `maier2022no`,
  `jachimowicz2019when`, `chen2026do`, `dragan2013legibility`, `ananny2018seeing`) I rely on `CRITIC.md`.
- **The "Verification" sections of earlier cards**, and `../MODEL.md`, `GAP_CHECK_2.md` and `GAP_CHECK_3.md`
  (the last was written in parallel and appeared in the folder while I was writing; I did not read it).

Before writing I re-found 185 of the numbers and quoted strings below in the card files by fixed-string search
and read about 190 of them in context to confirm their locators. That check covers the cards, not the
sources behind them.

Conventions. `L57` means line 57 of `../PAPER.md` as the file stood on 2026-12-03. A card key in backticks
followed by a locus, page or table is where the card gives the number or quotation. "My reading" marks an
inference of mine that no card states.

Verdict classes, as I use them:

- **supported**: cards test the claim as stated and bear it out.
- **supported in narrowed form**: cards bear out a narrower statement, which the last column gives.
- **weak**: cards bear on the claim, and the evidence is thin, indirect or mixed.
- **untested**: no card tests the claim as stated, or any clause of it, with the manipulation the claim names.
- **against**: cards contradict the claim.

## The headline

No claim is supported as stated. Ten are supported in narrowed form, eight are weak, five are untested, and
none is against as a whole. Four claims contain a clause the cards contradict: "breaks" in c1, "literal
missing frames" in c5, "locks in" in c6, and "only" in m4.

Run 3 strengthened the setting (c3) and repaired two sources (McLaren; the May programme). It did not reach
the three things that make the model the paper's own. No card has a counterpart bound together with the
person. No card manipulates decision craft against character craft. No card has designers as participants.
P1, P3, P6 and P7 have no test, and P6 is the proposition that carries the triad.

## 1. Verdict by claim

| Claim | Verdict | Cards that carry the verdict | Strongest single piece of evidence | Narrowest wording the evidence licenses |
|---|---|---|---|---|
| **c1** moving goal breaks conversion-era design | **weak** (the first half holds in narrowed form; "breaks" has no measured support and one measured result against it) | `lee2006shopping`, `kim2026discoverllm`, `klein2007flexecution`, `vonhippel2016identifying`, `bates1989design`, `bartosiak2026toward`, `tack2026llms`; earlier `weinmann2016digital`, `johnson2012beyond` | `lee2006shopping`: a $6 coupon handed over at the store entrance produced more spending than the same coupon handed over in the aisles, F(1, 341) = 3.90, p < .05 (pp. 64–65); once a goal has formed shoppers "largely adhere to the goals they have set" (locus 4). | A shopper's goal is often unformed at the start and firms up during the visit; once formed it tends to hold. A change of direction after the goal formed was counted once and was rare: "only 4/75 conversations (5.3%) contained a genuine preference reversal" (`kim2026discoverllm`, §6, p. 8). No card measures a conversion-oriented design failing because the goal moved; in the one measured case the promotion worked better on the unformed goal. |
| **c2** user is human: biological, cognitive, emotional | **weak** | `subramonyam2024bridging` (partial); `bettman1998constructive`, `lipshitz2001taking`, `simon1955behavioral`, `slovic1995construction`, `klein2006making` (abstract or metadata; not re-read, per `INDEX.md` and `CRITIC.md`) | None with a locator. `subramonyam2024bridging` covers the cognitive side only (card, use section). | The user is a cognitive agent. "Biological" and "emotional" have no card (`CRITIC.md` §3.1; PAPER.md Note 3). Run 3 added no card and the claim still has no full-text card. |
| **c3** platform environment opaque, co-optive, triadic | **supported in narrowed form** | `abdollahpouri2020multistakeholder`, `hermann2026uncertainty`, `manzini2024should`, `tang2025ads`, `wadi2026whom`, `wu2026ads`, `lange2026unilateral`, `pattabhiramaiah2026agentic`, `farmer2026artificial`; earlier `cameron2024social` | With people, `tang2025ads`: "only 35.2% believed they could detect an advertisement at all" (§6.2, p. 19, locus 6). With models, `wadi2026whom`: naming the platform as the agent's employer cut Gemini's sponsorship penalty from 50.2 to 29.2 points (β = 3.989, SE = 0.428, z = 9.32, p < .001). | An intermediary that ranks or acts for a person can serve a third party's interest (`abdollahpouri2020multistakeholder`, loci 5, 6; `hermann2026uncertainty`, loci 8, 9, conceptual), and people often cannot tell when it does. No card has the paper's triad of person, intermediary and a counterpart bound by the same determination. The triads in the cards are user, assistant and developer (`manzini2024should`), customer, the customer's own proxy and seller (`pattabhiramaiah2026agentic`, loci 1, 5, 7), or three positions held by two agents (`lange2026unilateral`). |
| **c4** LLM interface is an animation | **supported in narrowed form** (an argued frame from one lineage) | `stark2024animation`, `maeda2025anthropomorphism`, `jones2026animating`; rival `shanahan2023role`; unread `silvio2010animation` (abstract), `silvio2019puppets` (metadata) | `stark2024animation`: "my goal in this work is to demonstrate the utility of such a frame for AI practitioners, policymakers, and citizens in general" (§1, PDF p. 1 [p. 1663]). The paper is an argument and runs no test. | L. Stark (2024) argues that LLM chatbots can be read as animated characters. Maeda and L. Stark (2025) and Jones (2026) extend the reading and neither is independent of him (`CRITIC.md`). Silvio's two texts, on which all three rest, are unread. Run 3 added no card. |
| **c5** animation is opaque: missing frames | **supported in narrowed form** ("literal missing frames" is against) | `joubertlaurencin2014andre`, `century2022norman`, `frank2019frame` (partial), `lasseter1987principles`, `gnewuch2022opposing` | McLaren's lines as printed in *Cinéma 57*, no. 14 (January 1957), p. 12, transcribed in `joubertlaurencin2014andre`, n. 12 (pp. 95–96, loci 10–11): what happens between frames is "much more important" than what exists "on each frame". | Animators place their craft in the differences between frames (McLaren as printed in 1957; `lasseter1987principles`, p. 37: "depend entirely on the spacing of the poses and not on the poses themselves"), and the studio's divided labour "disappears the moment the image springs into motion" (`frank2019frame`, p. 2, locus 2). That is a maker's definition and a fact about labour. Nothing is missing between the frames a viewer is shown (`frank2019frame`, p. 93, locus 16; p. 75). |
| **c6** animation is co-optive: viewer locks in; user also animates | **supported in narrowed form** (the user-as-animator half; the perceptual half is against) | `stark2024animation` (p. 1667), `maeda2025anthropomorphism` (p. 1665), `jones2026animating` (loci 3, 7, 8); against the perceptual half, `hoerl2015seeing` (loci 2–4) | `maeda2025anthropomorphism`: "This distribution of design agency positions users as co-designers of increasingly anthropomorphized entities and creates a powerful reinforcement cycle" (p. 1665). | Users take part in producing a chatbot's persona. This is argued, not measured, and it concerns identity, not decisions (`jones2026animating`, use section). The perceptual claim should go: `hoerl2015seeing` denies that perception supplies missing positions (locus 2), denies that apparent motion explains cinema (locus 3) and finds no visible gap for perception to fill (locus 4). Run 3 added no card. |
| **c7** animation is triadic: viewer, character, animator | **supported in narrowed form** (a plural animator; no triad) | `stark2024animation` (p. 1666), `frank2019frame` (loci 12, 15), `maeda2025anthropomorphism`, `cameron2024social`, `lewis2026invisible` | `stark2024animation`: "Animated characters (be they Chinese dragon puppets, Disney films, or chatbots) are typified by the distributed agency of their creation and enlivenment." (§3.1, PDF p. 4 [p. 1666]). | Many makers stand behind an animated character, and the single name "animator" is a synecdoche (`frank2019frame`, locus 12; "so many hands", p. 85, locus 15). No card states a triad of viewer, character and animator as three parties. Frank's parties are employees of one studio and the viewer never fills the animator's seat (card, use section). The triad is the paper's construction. |
| **c8** DXD must apply the animator's methods | **weak** | `lasseter1987principles`, `chang1993animation`, `thomas2001applying`, `gonzalez1996does`, `may2003using`, `may2014collocating`, `gamble2016transitions`; against "must", `stark2024animation` (p. 1669), `maeda2025anthropomorphism` (p. 1670) | `gonzalez1996does`: gradual transitions gave more accurate decisions than abrupt ones, F(1,78) = 5.84, p < .05 (p. 32), with one user and tasks that had a single correct answer (p. 28). | Some animation and film techniques have been carried into interfaces and tested, with mixed results (`gonzalez1996does`; `thomas2001applying`, p. 215; `gamble2016transitions`, locus 11: "no clear overall advantage for one interface design over the other"). "Must" has no card. The authors who supply the animation frame conclude with governance, including guardrails "to prevent excessive animation" (`maeda2025anthropomorphism`, p. 1670). Run 3 added no card under this tag. |
| **c9** gap: no prior work frames LLM interfaces as animation for decision design | **supported in narrowed form** | `stark2024animation`, `maeda2025anthropomorphism`, `jones2026animating`, `wu2026ainimation`, `zhang2026narrative`, `pinhanez2017design`, `cavez2026tellimation` | An absence has no locator. The nearest works are named in the next column. | In the cards read, and in the searches that ran, I found no work that uses the animation frame to design for a person's decision through an intermediary. Prior work already reads chatbots as animation (the three c4 cards), animates LLM responses as a tested design method (`wu2026ainimation`), puts keyframes into an LLM writing tool (`zhang2026narrative`), applies anticipation before a binding charge (`pinhanez2017design`) and selects animations by what a receiver lacks (`cavez2026tellimation`, locus 7). Search legs are still owed (see Open). |
| **m1** opaque row: idempotent interpretation; staging and labelled sources | **supported in narrowed form** (disclosing what the operator instructed; a bare seat label is against) | `rauchfleisch2026toward`, `eisend2020meta`, `gallegos2026labeling`, `tang2025ads`, `wadi2026whom`, `wu2026ads`, `abdollahpouri2020multistakeholder`, `lange2026unilateral`, `carro2026human`; earlier `thomas2001applying`, `chang1993animation`, `dragan2014analysis` | `rauchfleisch2026toward` (N = 1,500): disclosing what the chatbot "is instructed" to do cut the attitude shift against control, b = −6.77, 95% CI [−9.19, −4.36], d = 0.25 (locus 6, p. 5). A label that only said the sender was an AI was equivalent to no label (b = 0.06; locus 5; Table S7, p. 22). | Disclosing the operator's instruction or intent changes what people take a message to be and weakens its pull. A label that only names the source does little: `gallegos2026labeling`, b = 0.11, CI [−1.73, 1.96], p = 0.91 (locus 8); `eisend2020meta`, naming the brand did not raise either kind of persuasion knowledge (Table 6, pp. 361–362). No card measures attribution across regenerated replies, so "idempotent" is untested, and no card tests staging one determination at a time in an agent interface. |
| **m2** co-optive row: intent specification; key poses and instructions to other hands | **weak** | Craft side: `lasseter1987principles` (p. 40), `frank2019frame` (loci 4, 5, 7), `tschang2010outsourcing` (loci 10, 12, 13, 14). Interface side: `wu2022ai`, `kazemitabaar2024improving`, `feng2026cocoa`, `ma2026zoro`, `yang2026what`. Against fixed keys: `klein2007flexecution`, `vonhippel2016identifying`, `zhang2026narrative` | `wu2022ai` (N = 20): two raters preferred the chained result "85% and 80% of the time" (locus 7; §5.2, p. 10). The paper reports no test on those proportions, and the researchers set the steps. Set against it, `kazemitabaar2024improving` (N = 18) found no significant difference in hints needed (p = .606; §6.1, p. 11). | Studio animation did divide the work between key-setters and other hands and passed written instructions down. In LLM tools, letting a person structure the work raised felt control and steerability (`feng2026cocoa`, median 4 against 3, p = 0.005, §6.1, p. 11); a gain in the product was reported once without a test and was not found when tested. No card has a person fix commitments that the intermediary must honour and that a counterpart then reads. |
| **m3** triadic row: intuitive governance tracking; anticipation and change between moves | **weak** | For: `bowden2021detecting`, `riggs2016development`, `solomon2025assessing`. Null or against: `perry2022impact`, `perry2020investigating`, `balebako2015impact`, `wang2023watch`. Placement, on cost only: `powers2021examining`. Craft: `lasseter1987principles` (pp. 38, 42), `chang1993animation` (p. 54) | `bowden2021detecting` (N = 192): participants missed a single automation failure less often after an acknowledged statement that failure was more likely than after one that it was "highly unlikely", .04 against .15, χ²(1) = 6.13, p = .013 (locus 9). There was no silent arm, and the event was a failure to act, not a change of rule. | An explicit, acknowledged warning reduced misses compared with a reassurance, and an advance cue raised detection of a tactile change from 66% to 81% (`riggs2016development`, locus 8). A weak cue did not raise detection of a visual change (`perry2022impact`, F(1,30) = 1.35, p = .255, locus 8). No card compares a cued with a silent rule change, or a change landed between decisions with one landed inside a decision. Facet F13 holds no card, so "intuitive" tracking has no source in this library. |
| **m4** transfer warrant: craft carries over only through an account of the receiver | **supported in narrowed form** (without "only") | `may2003using`, `may2014collocating`, `gamble2016transitions`, `beaudouinlafon2021generative`, `mckendree1991film`, `cavez2026tellimation`; against "only", `hook2012strong`, `gentner1983structure` | `may2014collocating` and `gamble2016transitions`: the 2003 account's collocation principle was tested in five interface experiments. It reduced fixations on intermediate steps of a map task (Exp. 1, Relocate step, 2.76 against 3.89 fixations) and showed "no clear overall advantage for one interface design over the other" in a list database (`gamble2016transitions`, locus 11). | An explicit, testable account of the receiver lets a borrowed technique be tested and its limits found. Design knowledge also crosses domains by other warrants: theory is one of three groundings (`hook2012strong`, locus 9), and `beaudouinlafon2021generative` declines the claim that every design should come from a generative theory (locus 5). The account that grounds the transfer must be "established scientific theory rather than on intuition or anecdotal evidence" (`beaudouinlafon2021generative`, loci 4, 5, 16); PAPER.md L168 calls its own account "proposed, not validated". |
| **m5** dissociation: character craft vs decision craft | **supported in narrowed form** (ratings and outcomes come apart; the split is not shown to follow the character/decision line) | `fernandes2026explaining`, `mizrak2026social`, `yazan2026decision`, `kulms2019more`, `bucinca2020proxy`, `parmar2022designing`, `kramer2025tricking`, `schimmelpfennig2025humanlike`, `cohn2024believing`, `colombatto2025influence`, `cheng2026sycophantic`, `batista2026rational`; earlier `takayama2011expressing`, `thomas2001applying`, `gonzalez1996does` | `fernandes2026explaining` (N = 559), with the model held fixed: a visible summary of the model's reasoning raised trust (3.83 against 3.61, Tukey p = .011; §5.3, p. 16) and left accuracy unchanged (t(374) = −0.47, p = .639; §5.1.1, p. 11) and confidence in one's own answer unchanged (F(2, 556) = 2.05, p = .129; §5.3.1, p. 16). | In dyadic advice tasks, cues of manner (warmth, a visible reasoning trace, embodiment) raise ratings of the system and, in two studies, reliance on its advice whether the advice is right or wrong, without raising accuracy. No card manipulates decision craft against character craft. Devices placed on the decision also raised ratings with no gain in outcome (`kazemitabaar2024improving`; `balaskas2026when`, trust +1.513 with override OR = 1.010, p = 0.986, Table 7, p. 15). |
| **m6** boundary: model applies where an intermediary binds a counterpart | **untested** | `balaskas2026when`, `farmer2026artificial`, `wadi2026whom`, `pattabhiramaiah2026agentic`, `lange2026unilateral`, `lewis2026invisible`, `schulz2019animation` | None. The nearest is `balaskas2026when`, which compares an assistant that acts with one that advises; nothing in it is bound (the cart can be undone, there is no payment and no counterpart; card, use section). | No card has a counterpart bound together with the person, so the evidence draws no boundary. The cards draw boundaries elsewhere: by how much is delegated (`pattabhiramaiah2026agentic`), by acting against advising (`balaskas2026when`), by the provider's standing power, with a customer-service chatbot placed outside (`lange2026unilateral`, locus 10). The evidence base is dyadic: "Most of the studies in this review took place in a lab setting with one-on-one interaction" (`schulz2019animation`, §5.2, p. 12:16). |
| **m7** gap: no prior model selects animation craft through decision competencies | **supported in narrowed form** | `cavez2026tellimation`, `gonzalez1996does`, `may2003using`, `mckendree1991film`, `kurian2025once`, `pinhanez2017design`, `zhang2026narrative` | `cavez2026tellimation`: the system keeps 20 animations, "each assigned to one kind of gap" in a child's story (locus 7), and its rationale is "never shown to the child" (Figure 13 caption, p. 19). It has no decision, no binding intermediary and no counterpart. | In the cards read, and in the searches that ran, I found no work that selects animation techniques through competencies a person needs to decide through a binding intermediary. The sentence cannot rest on "opaque" or "adaptive" (`cavez2026tellimation`), and the looser form, that no prior work selects animation techniques by what the receiver needs, is false (`cavez2026tellimation`, locus 7; `gonzalez1996does`, the AUID framework, p. 28; `mckendree1991film`, a selection rule tied to the user's task, for film craft). |
| **p1** P1 selection | **untested** | `gamble2016transitions` (the only card; form only) | None. `gamble2016transitions` rejects the wholesale reading of one principle: "we show that this is not clearly the case" (§1, p. 2). It has one principle, no list, no intermediary and no decision, and its conclusion is a null (card, use section). | Nothing beyond the form: a principle applied without regard to the receiver's task did not show a clear advantage. |
| **p2** P2 staged seats | **weak** | `gallegos2026labeling`, `rauchfleisch2026toward`, `eisend2020meta`, `tang2025ads`, `lima2023blaming`, `lee2024one`, `carro2026human`, `hermann2026uncertainty` | `gallegos2026labeling` (N = 1,515): 94.6% in the AI-label arm and 89.3% in the human-label arm "believed the author was the same as their assigned condition" (locus 5). The message was written by AI in every arm. | People attribute a message to whoever the label names, whether the label is true or false. No card measures the stability of attribution across regenerated replies, and no card compares labelled staging with an explanation of the model. |
| **p3** P3 key poses | **untested** | `wu2022ai`, `kazemitabaar2024improving`, `feng2026cocoa`, `ma2026zoro`, `yang2026what`, `balaskas2026when` | None for P3 as stated. The nearest are the m2 results. In each, the steps or assumptions were set by the researchers or drafted by the model, not fixed by the person (cards, use sections). | Structure raises felt control. No card has commitments that a person sets and that bind, output between them marked provisional, or a counterpart who must trace the intent. |
| **p4** P4 anticipated change | **weak** (the detection clause has mixed evidence; the placement and calibration clauses have none) | `bowden2021detecting`, `riggs2016development`, `perry2022impact`, `perry2020investigating`, `solomon2025assessing`, `wang2023watch`, `powers2021examining`, `balebako2015impact`, `vallieres2016supporting`, `ma2020take` | `bowden2021detecting`, as in m3: .04 against .15 missed, χ²(1) = 6.13, p = .013 (locus 9). | An explicit advance statement can raise detection. Whether it does depends on the cue being explicit and on its showing what changed: a contrastive demonstration of an update gave 83.2% correct choices against 71.1% and 66.3% (`solomon2025assessing`, Figure 4b, p. 10). No card tests a change landed between decisions against one landed inside a decision, and no card reports confidence in detection. |
| **p5** P5 dissociation | **weak** | The m5 cards | `mizrak2026social` (N = 462): a relational framing raised switching to wrong advice from 24.2% to 32.3% (OR = 1.507, 95% CI [1.200, 1.891]) and switching to right advice from 26.3% to 39.4% (OR = 1.800, 95% CI [1.382, 2.346]) (Table 5, p. 29, loci 8, 9), with "recommendation target, factual criterion, and substantive task information … identical across conditions" (§3.4, p. 17). | Manner raises ratings and reliance. It did not raise accuracy in the studies that measured accuracy (`fernandes2026explaining`; `yazan2026decision`, 0.18, SE 0.15, p = .225, Table 5, p. 26; `kulms2019more`, team performance). The confidence clause has one supporting result, on a proxy task (`takayama2011expressing`), and one null (`fernandes2026explaining`). The competence clause is weak. The second half, on decision craft, has no test. |
| **p6** P6 boundary | **untested** | `balaskas2026when` (the only card) | None. In `balaskas2026when` the override interaction is nil (OR = 1.010, [0.332, 3.073], p = 0.986; Table 7, p. 15) and nothing is bound. | Nothing. No card compares a setting with a bound counterpart to a dyadic advisor. |
| **p7** P7 designers | **untested** | `beaudouinlafon2021generative`, `may2014collocating`, `gamble2016transitions`, `hook2012strong`, `dewinter2024ergonomics`, `mckendree1991film`, `poornikoo2023model` | None. The nearest is one sentence of "informal evidence" in `beaudouinlafon2021generative` (locus 15). | No card has designers as participants. Authors assert that an account helps designers. `may2014collocating` reports the opposite about uptake: "Despite this research, the translation convention was subsequently adopted for several computer-based maps" (Introduction, PDF p. 3). |

**Counts.** supported 0; supported in narrowed form 10 (c3, c4, c5, c6, c7, c9, m1, m4, m5, m7); weak 8 (c1,
c2, c8, m2, m3, p2, p4, p5); untested 5 (m6, p1, p3, p6, p7); against 0.

## 2. Where run 3 cuts against the thesis

All 65 run-3 cards carry a hand-check verdict of "index". Each item gives the PAPER.md line or section and the
card.

1. **§1, L31–L37 (c1). The moving goal does not break promotion; it feeds it.** L33 says nudging tools
   "collide with a shifting goal, and neither the site nor the user gets what they wanted". In
   `lee2006shopping` the unformed goal is what made the promotion work (pp. 64–65), and a goal once formed
   holds (loci 3, 4). `kim2026discoverllm` builds on goals that become more specific and excludes both a new
   direction and a reversal (loci 6, 7); a reversal showed up in 4 of 75 conversations (§6, p. 8). In
   `vonhippel2016identifying` the other party moves the goal: "my response implicitly changed your awareness
   and problem statement to a different one" (locus 13). That helps the co-optive claim more than the
   commuter who "realizes" what they need (card's reading). `bartosiak2026toward` answers the static-design
   problem with adaptive nudges that track the user toward the designer's fixed goal (card, use section),
   which is the hazard the paper names, offered as the remedy.

2. **§2.2, L92 (c3). "Interests the other two cannot see" is too strong, and marketing's "triadic" is a
   different triad.** Participants priced in a selling agent's interest without being shown any rule:
   willingness to pay was $17.36 for an AI sales agent against $27.65 for a human one, t(125) = −2.92,
   p = .003, d = .52 (`farmer2026artificial`, p. 388). `pattabhiramaiah2026agentic` calls agent-mediated
   exchange triadic (loci 1, 5; p. 6), but its intermediary is the customer's own proxy and the article names
   no interest of the developer or operator (card, use section); it "is not reducible to platform
   intermediation or multisided markets" (locus 7). `lange2026unilateral` describes three positions held by
   two agents (card, use section). The closest statement to L92 is `manzini2024should`: users do not know
   "what it optimises for" (locus 5), in a triad of user, assistant and developer with no counterpart.

3. **§4.3, L156, L162; §5.1, L176; §6, L235 (m5, P5). The dissociation is between ratings and outcomes, and
   it does not follow the line between character and decision.**
   - Manner amplifies reliance in both directions (`mizrak2026social`, Table 5, p. 29; `yazan2026decision`,
     agreement with incorrect answers 0.72, SE 0.33, p = .030, Table 6, p. 27). The effect on decision quality
     then takes the sign of the advice. With an advisor who is mostly right the same amplification would
     raise accuracy, and P5 says it fails "if character craft raises decision quality" (L231). My reading,
     following the `mizrak2026social` card.
   - The confidence clause has no support in run 3. `fernandes2026explaining` measured it and found nothing
     (F(2, 556) = 2.05, p = .129; §5.3.1, p. 16). `mizrak2026social` and `yazan2026decision` collected
     confidence and did not report it by condition (cards, Caution).
   - The competence clause is weak: ability did not differ, F(3, 613) = 0.55, p = 0.65
     (`kramer2025tricking`, §4.1, p. 27:11); `schimmelpfennig2025humanlike` reports no significant effect on
     perceived competence (locus 6); voice raised rated accuracy of identical text by about 0.06 on a 0–3
     scale, a figure reading (`cohn2024believing`, Figure 3, p. 7).
   - Devices placed on the decision show the pattern P5 assigns to character craft. Editable steps raised
     felt control with no gain in success, time or hints (`kazemitabaar2024improving`, §6.1, p. 11). A cue
     about the agent's next action raised trust by 1.513 points when the assistant acted and left overrides
     unchanged (`balaskas2026when`, Table 7, p. 15). In the other direction, explanations raised trust and
     accuracy together (`bucinca2020proxy`, accuracy 0.74 against 0.68, locus 7), and a cue that helped
     detection was "the least preferred display" (`riggs2016development`, ms p. 31, line 535, locus 13).
   - The evidence PAPER.md §4.3 leans on comes from proxy tasks. `bucinca2020proxy`: "evaluations with proxy
     tasks did not predict the results of the evaluations with the actual decision-making tasks" (Abstract,
     PDF p. 1). In Takayama and in Szafir the viewer's whole task was to read the system (card's reading in
     `bucinca2020proxy`).
   - More animator's craft persuaded more than less: hand animation gave a change of 0.41 against −0.04 for
     procedural animation, and the static agent gave 1.35 (`parmar2022designing`, locus 11). The outcome is
     persuasion toward the agent's own request.
   - `kulms2019more` has the data P5 wants (embodiment raised perceived trustworthiness, F(2, 108) = 14.24,
     ηp2 = .21, locus 13, with no significant effect on advice-taking or team performance), and its authors
     recommend the opposite of the placement rule: anthropomorphism "especially if the agent is expected to
     show inconsistent performance" (locus 17).
   - Sycophancy does not sit on the character side. It "is a bias in the selection of the data people see"
     (`batista2026rational`, locus 12), and in `cheng2026sycophantic` a friendly style changed neither
     rightness nor repair intent, so that changes of style "are unlikely to be effective as interventions"
     (locus 14).
   - L235 calls P5 "new". `hermann2026uncertainty` states the idea as a conjecture: persona and
     anthropomorphic cues "may increase perceived control without changing AI agents' decision processes or
     actions, potentially creating an illusion of control rather than fostering calibrated trust" (locus 6).

4. **§4.4, L168 (m4). The anchor programme went on to interfaces, used a film-cutting rule, and set it
   against animation.** `may2014collocating` says of animated transitions between views: "This is not how
   film editors create their own material" (General Discussion, PDF p. 10, locus 12). The precedent the
   paper takes its form from is a precedent for cutting, and its authors treat animation as the thing a cut
   replaces. `mckendree1991film` offered film craft to interface designers in 1991 with reasons about the
   receiver and a selection rule tied to the user's task (card, use section), so the form is older than May
   et al. (2003). On the standard a TIES reader may apply, testability carries the largest weight (0.392;
   `poornikoo2023model`, Table 2, p. 431), and the paper says that no instrument measures algorithmacy
   (L255).

5. **§5.2, L182; Table 1 row 1 (m1, P2). A label that "says who moved" is the weak version of the row.**
   - The identity label did nothing where people already knew the sender (`rauchfleisch2026toward`, locus 5),
     and an AI label did not change persuasion (`gallegos2026labeling`, locus 8). What worked was disclosing
     the instruction (`rauchfleisch2026toward`, locus 6), which is a statement about the rule. L182 sets
     explanation aside ("it does not explain the model"); the working ingredient in the cards is closer to an
     explanation of the operator's rule than to a name. My reading.
   - A false label was believed by 89.3% (`gallegos2026labeling`, locus 5).
   - In delegated choice "the sponsorship label reaches the agent rather than the consumer"
     (`wadi2026whom`, locus 10). Left to the model's own words, sponsorship was concealed at a mean rate of
     0.55 across 72 model-by-condition cells, among responses that surfaced the sponsored option
     (`wu2026ads`, locus 10; Table 3).
   - Under global optimisation there is no single seat to label: "all results will potentially be influenced
     by the full set of stakeholders" (`abdollahpouri2020multistakeholder`, locus 14).
   - A label does not make the source answerable: "Knowing who is responsible does not create a channel
     through which to hold them answerable within the interaction" (`lange2026unilateral`, locus 8).
   - The partition of seats is itself a lever. Splitting the AI into two components moved the user's rated
     causality from 50.91 to 25.04 (`carro2026human`, §9, p. 10).
   - P2's comparator is weaker than the paper assumes, and so is its premise. A one-sentence explanation did
     not change blame for the AI system, F(2, 206) = 1.35, p = .262 (`lima2023blaming`, locus 3). In
     `lee2024one`, seeing two inconsistent replies side by side raised comprehension (card, use section),
     which suggests that the variation P2 wants to stabilise can itself inform.
   - L182 calls Gonzalez "the nearest evidence". After run 3 it is not; the cards above are nearer.

6. **§5.3, L188–L190; Table 1 row 2 (m2, P3). Keys fixed before the output is seen repeat a known mistake.**
   `klein2007flexecution` reports a planning aid that asked users to fix criteria in advance and that
   "software developers rejected" (locus 11), and holds that "People discover and define goals during the
   attempt to reach them" (p. 82, locus 13). `feng2026cocoa` argues that plans have to change once early
   steps have run (locus 1). `kazemitabaar2024improving` names the cost as "premature commitment" (§7.1,
   p. 15). Visible proof that rules were followed made participants supervise less (`ma2026zoro`, §7.2,
   p. 10; locus 13). In studio practice the authority runs the other way from row 2: the party who sets the
   keys is the client with "almost complete authority" (`tschang2010outsourcing`, p. 141, locus 14), while
   in row 2 the person sets the keys and the stronger party draws between them (card's reading). McLaren,
   whom the paper quotes for c5, refused the divided-hands method that row 2 borrows
   (`century2022norman`, loci 9, 10).

7. **§5.4, L196; §6, L235 (m3, P4). The cue half has two nulls, and "between decisions" may be where a change
   is seen least.** A cue did not raise detection in `perry2022impact` (locus 8), and in
   `perry2020investigating` a reliable cue beat only an unreliable one (t(25) = 3.27, p = .003; locus 9,
   p. 1295). In the same study a change that happened during an interruption was detected less than half as
   often (0.57 against 1.32 of four; F(1, 78) = 37.76; locus 6). If "between decisions" is when attention is
   elsewhere, landing a change there hides it. My reading, following the verifier's note on that card.
   `wang2023watch` announced an update to everyone, and participants reported change even where nothing had
   changed (card, Caution; figure readings), so a P4 test needs an arm with a cue and no change.
   `balebako2015impact` found the timings of an in-app notice statistically indistinguishable (loci 7, 10).
   `vallieres2016supporting` supports §5.5 against change logs (t(49) = −1.040, p = 0.303, d = −0.29; loci 6,
   7) and adds a cost: the aid raised reported mental load (7.17 against 6.29; locus 10).

8. **§7.1, L243. The model's assumption that labels and cues are accurate is the point at which it is most
   exposed.** `rauchfleisch2026toward`: a purpose disclosure "depends on what the deployer reports and can
   therefore be misleading" (locus 12). `farmer2026artificial` advises firms to have the agent sometimes
   recommend against the firm because doing so "signals benevolence" (p. 395), which is an operator staging
   the cue. `manzini2024should`: measures at the level of design are "not sufficient for grounding justified
   trust in the technology overall" (p. 1180). Together with items 5 and 7, the cards say that an honest
   label costs the operator and a false one is believed.

9. **§1, L57–L59 (c5–c7). The film scholars read in run 3 do not give the paper its three properties.**
   `frank2019frame`: the shapes on single frames "are imperceptible when viewing the film at a normal rate
   of projection, but that does not mean they do not exist" (p. 93, locus 16). `century2022norman` reads
   McLaren as "visualizing the 'invisible interstices'" (p. 40, locus 4), so "constitutively opaque" goes
   past him. McLaren's lines were a maker's programme that "long served as a flag for the small world of
   animation" (`joubertlaurencin2014andre`, locus 8). None of the three states a triad.

10. **§1, L70 (m7, c9). The gap sentence is too wide and its list of precedents is short.** It must name
    `cavez2026tellimation` and cannot rest on "opaque" or "adaptive". `mckendree1991film` and Gonzalez's
    AUID framework (`gonzalez1996does`, p. 28) are earlier models that select screen craft by its effect on
    the user's task. `hermann2026uncertainty` offers a rival three-part scheme (understand, control,
    customize; card, use section), and a referee will ask what animation craft adds to it.

11. **Abstract, L16. "Timing charts" rests on one source.** `frank2019frame` documents exposure sheets and a
    colour key and has no "timing chart" in its text layer (card, use section). The timing chart comes from
    `lasseter1987principles` (p. 40) alone, and Lasseter also says "the first goal of the animator is to
    entertain" (p. 43).

One result supports the paper where it had no source before. Table 1's "Held back" row keeps the character's
visible thinking out of the decision surface, and `fernandes2026explaining` found that showing a reasoning
trace "shifts subjective appraisal of the interaction without bringing performance benefits" (locus 1).

## 3. Wrong facts in PAPER.md

### A. Wrong

| # | Line | PAPER.md says | Correct value | Source |
|---|---|---|---|---|
| 1 | L57, L345 | "Norman McLaren (1968) observed" | The lines are McLaren's as André Martin printed them in *Cinéma 57*, no. 14 (January 1957), p. 12. January 1957 dates the printing, not the writing. No text of McLaren's is dated 1968 in any card. | `joubertlaurencin2014andre`, n. 12 (pp. 95–96, loci 10, 11; body mention p. 89). The chapter's only "1968" is Martin's interviews with Frye "in 1968–69" (p. 94). The only 1968 attached to McLaren in `century2022norman` is a film credit, "Norman McLaren, Pas de Deux, 1968." (p. 46, locus 13), which may be where the date came from (card's reading, unconfirmed). |
| 2 | L57 | The McLaren sentence, given as indirect report, and the next sentence, given as the paper's own | L57 is a paraphrase with five changes of wording: "much more important" became "more consequential"; "on each frame" became "on the frame itself"; and in the third sentence, which is McLaren's and is printed without attribution, "therefore" and "that lie" were dropped and "art" became "craft". | `joubertlaurencin2014andre`, Caution (set word by word against locus 11). `century2022norman` prints a different wording through Sifianos (1995), unseen, so it is not a source for exact words. |
| 3 | L168 | "They tested it on one film with four viewers and never on an interface" | True of the 2003 article only. The same programme then ran five interface experiments on its collocation principle: three on a zooming map (analysed N = 22, 21, 11) and two on a list database (21 and 16 analysed). Five people took part in the 2003 study and four were analysed. | `may2014collocating` (use section; Introduction); `gamble2016transitions` (§2 and §3, pp. 2 and 4); `may2003using` (§6.1, p. 357, locus 21; interface work proposed, p. 370). The principle tested is a film-cutting rule, not an animation technique. |
| 4 | L156 | "Szafir, Mutlu and Fong (2014) found the same" (that is, confidence rose without accuracy) | Szafir et al. measured no confidence. Accuracy comes from 85 online viewers and the ratings (preference, naturalness, safety) from a separate lab sample of 24. | `szafir2014communication` (locus 9; Table 2; preference F(1, 23) = 13.39; Caution: "Do not cite it as a within-study dissociation"). |
| 5 | L162 | "raises appeal, attributed competence and confidence, and has not been shown to raise accuracy (Bhat, 2025; Takayama et al., 2011)" | Bhat's card records ratings of the chatbot only (Table 2, p. 853); the words "accuracy" and "confidence" do not occur in the card. The result that confidence rose without accuracy rests on Takayama alone: sureness 5.69 against 5.20 (loci 11–12) with keyword accuracy unchanged, F(1,271) = 0.65, p = .42 (locus 10). | `bhat2025dynamic` (Abstract, p. 846; Table 2, p. 853); `takayama2011expressing`. |
| 6 | L176 | "The robot studies show what such techniques do in an interface: they raise appeal and confidence." | Two errors. A robot is not an interface. And "such techniques" are squash and stretch, appeal and exaggeration, which the read robot studies did not test: Takayama tested forethought and reaction, Szafir tested arcs, easing and anticipation, and Schulz's review counts squash and stretch in three of 27 studies, exaggeration in two and appeal in none. The technique that raised confidence without accuracy in Takayama is anticipation, which row 3 keeps. The last sentence is my reading. | `schulz2019animation` (Table 4, p. 12:9, locus 8); `takayama2011expressing`; `szafir2014communication` (locus 6). |
| 7 | L235 | "P4 has none yet: neither read test of an anticipatory cue found one that raised accuracy" | Out of date in both directions. Two cards support the detection clause (`bowden2021detecting`, locus 9; `riggs2016development`, locus 8) and two give nulls for a cue (`perry2022impact`, locus 8; `perry2020investigating`, locus 9). Szafir et al. also report that Gielniak and Thomaz generated anticipation "that increased observers' abilities to accurately perceive intent" (§2.2, p. 359); that paper is unread. | Cards as named; `szafir2014communication`. |
| 8 | L235 | "P5 has the most support so far"; "P1, P5 and P7 are new" | After run 3 the confidence clause has one supporting result on a proxy task and one null, the competence clause is weak, and the second half is untested (section 2, item 3). The idea is stated earlier as a conjecture. | `fernandes2026explaining` (§5.3.1, p. 16); `hermann2026uncertainty` (locus 6). |
| 9 | L51 | Stark (2024) "demonstrates that LLM chatbots function as animated characters"; "Silvio's (2019) theory … persona" | Stark argues; the paper is conceptual and runs no test. The definition as Stark quotes it lists "personality", and its attribution to Silvio 2019, p. 52 (Stark) or Silvio 2010 (Maeda and L. Stark) is unresolved because neither Silvio text has been read. | `stark2024animation` (§1, PDF p. 1 [p. 1663]; Caution); `silvio2010animation` (abstract only); `silvio2019puppets` (metadata only). PAPER.md Notes 8 and 9 already flag both. |
| 10 | L37 | "Choice architecture proves that …" | "Shows". The source is a review and inventory of tools. | `johnson2012beyond` (p. 488; card, Caution). PAPER.md Note 2 already flags it. |
| 11 | L57 | "There are literal missing frames." | Nothing is missing between the frames of a film. What can be absent is in-between drawings, when a film is animated "on twos" or "on threes", and that is a production choice. | `frank2019frame` (p. 75; p. 93, locus 16). |
| 12 | L58 | The viewer "locks in … enlisting the viewer's own perception to supply continuity where none exists" | Hoerl denies each step. L122 concedes the point and Note 11 leaves the bullet "as written", so the introduction and Section 3 now contradict each other. | `hoerl2015seeing` (loci 2, 3, 4). |
| 13 | L188 | "Pinhanez (2017) built the commit-or-cancel moment for a credit-card charge" | He proposed it: "there can be a depiction of the preparation for charging which allows one more chance for the user to change her mind". The workshop results are included "only to better illustrate the design methods proposed and not as validation". | `pinhanez2017design` (use section, Animation bullet; locus 13, §4, p. 34). |

### B. Sourced to a work that does not carry it, or wider than the source

| # | Line | PAPER.md says | What the cards support | Source |
|---|---|---|---|---|
| 14 | L63 | "the core methodologies of the animator (Chevalier et al., 2016; Silvio, 2019; Stark, 2024)" | None of the three states the animator's methods. Chevalier et al. review interface animation; Silvio is unread; Stark's proposals are governance. The read source for methods is Lasseter (1987). | `CRITIC.md`; PAPER.md Note 13; `stark2024animation` (p. 1669); `lasseter1987principles`. |
| 15 | L33 | "digital nudging tools (Weinmann, Schneider, & vom Brocke, 2016)" on a site "engineered to push raincoat conversions" | The IS literature defines a nudge as steering toward welfare-enhancing behaviour and sets sales recommenders and dark patterns apart from nudging. Weinmann et al. never ask where the user's goal comes from. | `bartosiak2026toward` (§2.3.1, p. 7; Table 3, p. 8); `weinmann2016digital` (card, use section). |
| 16 | L31 | "Designer and buyer both knew the end goal before the interaction started." | In a 2006 grocery study, shoppers at the door had not yet fixed what they would spend and a paper coupon set it. The unformed goal, and its co-option, predate agents. | `lee2006shopping` (pp. 64–65; card, use section). |
| 17 | L92 | "the rule's author is a party with interests the other two cannot see" | People inferred a selling agent's interest unprompted. | `farmer2026artificial` (p. 388). |
| 18 | L70 | "I found no work that selects professional animation techniques through the competencies a person needs to decide through an opaque, binding, adaptive intermediary" | Holds on "to decide", "competencies" and "binding intermediary" only. | `cavez2026tellimation` (locus 7; Figure 13 caption, p. 19). |
| 19 | L150 | "Gonzalez (1996) supplies the one test against decisions." | True for decision accuracy. A second study tested the quality of animation against a stated-intent outcome, and it cut the other way. | `parmar2022designing` (locus 11; PMC author manuscript, not the version of record). |
| 20 | L182 | Gonzalez's result "is the nearest evidence" for row 1 | No longer the nearest. | `rauchfleisch2026toward`, `eisend2020meta`, `gallegos2026labeling`. |
| 21 | L268 | The declaration says Claude was used "to check every citation, quotation and number against the source texts" | Rows 1–5 show items that were not checked against a source text. My reading: the sentence should say what was checked. | This table. |

### C. No record behind it

| # | Line | PAPER.md says | Status | Source |
|---|---|---|---|---|
| 22 | L365 | "Thomas, F., & Johnston, O. (1981). *Disney animation: The illusion of life*. Abbeville Press." | The year 1981, the subtitle and the 1981 publisher have no record behind them in this library. The three records read are other editions (Abbeville 1987, BDD 1989, Abbeville 1990). `thomas2001applying` cites the book as 1984. | `thomas1981illusion` (Caution; Hand-check); `thomas2001applying` (card, Caution). |
| 23 | L108 | "Animators have done this for viewers since the 1930s." | The only trace in the cards is Pinhanez's second-hand statement that the principles were "compiled at Disney in the 1930s". Thomas and Johnston are unread. | `pinhanez2017design` (use section, Animation bullet). |
| 24 | L345, Note 10 | "[No source found; see the Notes for the author.]"; "the earliest traced is his letter printed in Sifianos (1995)" | Superseded by row 1. | `joubertlaurencin2014andre`. |

### Checked and found correct

L120, Bhat's "no significant differences" (`bhat2025dynamic`, Abstract, p. 846). L150, "Eighty-nine
undergraduates" and eight treatments (`gonzalez1996does`, p. 28, locus 6) and F(1,78) = 5.84 (p. 32). L156,
Schulz's 27 studies and "timing, staging, solid drawing and appeal were tested in none"
(`schulz2019animation`, Table 4, p. 12:9, locus 8); Takayama's 273 participants and 5.69 against 5.20
(`takayama2011expressing`). L168, the two May et al. quotations (`may2003using`, pp. 332, 363). L130–L140,
Lasseter's eleven principles (`lasseter1987principles`, p. 36). I did not check the page numbers PAPER.md
gives for Takayama ("p. 74"), because the card gives PDF pages.

### One item in DECISIONS that does not match the file

`triage/DECISIONS.md` (run 3) lists "Silvio 2010's venue" among the wrong facts and says the venue is "not the
venue PAPER.md gives". PAPER.md prints no venue for Silvio 2010. "Silvio" occurs at L51, L63, L282, L285 and
L351; the reference list has only Silvio (2019), and Note 9 mentions 2010 with no venue. If the rewrite cites
the article, the cards give *Journal of Linguistic Anthropology*, 20(2), 422–438 (`silvio2010animation`, apa
line; `jones2026animating`, Caution).

## 4. What the evidence would support instead

Proposals for the author. None of this is manuscript prose.

**P1 (Selection): keep as a proposition; tighten the comparison.** Nothing tests it.
- State the comparison arm as the same techniques applied with no rule. `mckendree1991film` shows that a
  catalogue can arrive with a selection rule of its own, so "a list of principles applied wholesale" needs
  defining.
- Replace "at equal liking" with liking as a measured outcome. Benefit and liking ran in opposite directions
  in `riggs2016development` (locus 13) and `solomon2025assessing` (locus 13), so they cannot be assumed
  equal. My reading.
- Add a legibility check before the outcome test. In `cavez2026tellimation` adults decoded the meaning of
  selected animations 49.6% of the time against a 20% chance level (locus 11; §6.2, p. 15): a technique
  chosen by a rule can still fail to be read.
- Cite `gamble2016transitions` for the form only.

**P2 (Staged seats): split into three, and change what the label says.**
- (a) *Content of the label.* Reword from a label that names the seat to a disclosure of what the operator
  instructed or whose interest placed the item. Support: `rauchfleisch2026toward` (locus 6, against locus
  5); `eisend2020meta` (Table 3, p. 355; Table 6, pp. 361–362); `gallegos2026labeling` (locus 8).
- (b) *Stability across regenerated replies.* Keep as an untested proposition and add a rival arm that shows
  two replies at once, after `lee2024one`.
- (c) *Against explanation.* Keep the comparator, but note that the supported ingredient in (a) is itself a
  statement about the rule. `hermann2026uncertainty` proposes disclosure paired with explanation (locus 10).
- Add an arm with a false or unaudited label (`gallegos2026labeling`, locus 5; `wu2026ads`, locus 10), fix
  the partition of seats before measuring (`carro2026human`, §9, p. 10), and add a decision outcome, because
  attribution is a proxy measure in the sense of `bucinca2020proxy`.
- Do not use LLM judges for attribution: the best judge was inconsistent on 24.36% of comparisons when sides
  were swapped (`ai2026llmadbench`, p. 8, per the card).

**P3 (Key poses): reword, and split the two outcomes.**
- Reword "fix a few binding commitments" so that commitments can be set after a first provisional output.
  Against fixing them first: `klein2007flexecution` (locus 11; p. 82), `feng2026cocoa` (locus 1),
  `kazemitabaar2024improving` (§7.1, p. 15), `vonhippel2016identifying` (card, use section).
- Keep "a few". A requirement stated alone was met 98.7% of the time, and with 19 of 20 stated together
  accuracy fell to 85.0% and 79.7% for the two models tested (`yang2026what`, loci 8, 9); unstated
  requirements were met 22.6% less often on average (§3.2, p. 9075). Models only, no users.
- (a) *Decision quality.* One untested preference result for (`wu2022ai`, locus 7) and one null
  (`kazemitabaar2024improving`, §6.1, p. 11).
- (b) *The counterpart's ability to trace intent.* No card. This is the half that is the paper's own, and it
  should stand as its own proposition.
- Add a fail condition for reduced scrutiny (`ma2026zoro`, §7.2, p. 10, locus 13). `hermann2026uncertainty`
  reports a warning from He et al. (2025), unread, that involving the user in the agent's plan "may increase
  trust in plausible but incorrect plans" (p. 12); that study needs a card before P3 is kept as written.

**P4 (Anticipated change): split into three, and delete "P4 has none yet".**
- (a) *An explicit, acknowledged statement before the change raises detection against a silent change.*
  Partial support (`bowden2021detecting`, locus 9; `riggs2016development`, locus 8). Two nulls for a weak
  cue (`perry2022impact`, locus 8; `perry2020investigating`, locus 9). The proposition should require that
  the cue show what changed on a case where old and new behaviour differ (`solomon2025assessing`, Figure 4b,
  p. 10).
- (b) *A change landed between decisions is detected more often than one landed inside a decision.* No card.
  `powers2021examining` bears on cost only (resumption lag 3.2 s against 8.6 s, F(1, 52) = 38.5, p. 28; both
  breakpoints lie inside a task). `perry2020investigating` (locus 6) warns that a change made while
  attention is elsewhere is seen least, so "between decisions" needs a definition that keeps the person
  looking.
- (c) *Calibration.* No card reports confidence in detection. Keep the existing fail condition and add an arm
  with a cue and no change (`wang2023watch`).
- Add a cost measure (`vallieres2016supporting`, locus 10; `riggs2016development`, locus 13).

**P5 (Dissociation): split in two, drop the confidence clause from the first half, and reword the outcome.**
- (a) *Manner raises ratings and reliance without improving discrimination between right and wrong advice.*
  Support: `mizrak2026social` (Table 5, p. 29), `yazan2026decision` (Table 6, p. 27),
  `fernandes2026explaining`, `kulms2019more` (ratings, not reliance). "Discrimination" replaces "decision
  quality", because under amplification decision quality follows the advisor's accuracy. My reading.
- Drop "confidence" or mark it as a conjecture (`fernandes2026explaining`, §5.3.1, p. 16; the one support is
  `takayama2011expressing`, a proxy task).
- Separate attributions of competence from attributions of warmth. Attributed intelligence predicted
  advice-taking (B = 0.31) and attributed experience weakly predicted less (B = −1.04, p = 0.042), in a
  correlational study (`colombatto2025influence`, use section).
- (b) *Decision craft raises decision quality without the rise in confidence.* Untested, and the nearest
  results run against its form (section 2, item 3, fourth bullet). Make it a separate proposition and adopt
  the rule of `bucinca2020proxy`: test on the decision, not on ratings.
- Say where sycophancy sits (`batista2026rational`, locus 12; `cheng2026sycophantic`, locus 14). The
  two-way split between character and decision needs a place for a character's disposition that acts through
  the evidence shown. My reading.
- Remove "new" for P5 and cite `hermann2026uncertainty` (locus 6).
- `cheng2026sycophantic` was read as the arXiv preprint (two experiments, N = 1604). The *Science* version
  (three experiments, N = 2405, per its Crossref abstract) is unread; do not cite the *Science* version for
  anything in the card.

**P6 (Boundary): keep as a proposition, and say that it has no evidence.**
- It carries the triad, and no card has a bound counterpart. `balaskas2026when` is not evidence for it.
- Two cards suggest the gains may not be larger with a bound counterpart: an advisory dyad already shows the
  agent's interest at work (`farmer2026artificial`, p. 388), and Gemini's bias under platform employment
  held when the question said "recommend" in place of "book" (`wadi2026whom`, Table 2, p. 19; the two are
  not compared by a test).
- Consider placing P6 first among the tests, because P2–P4 are otherwise dyadic propositions. My reading.

**P7 (Designers): drop as a numbered proposition, or reword it and give it its own outcome.**
- No card has designers. The premise is asserted (`may2014collocating`, loci 2, 13;
  `beaudouinlafon2021generative`, locus 15, "informal evidence").
- Contrary indications: an account in print did not change what designers built, and "designers imitate more
  often than they innovate" (`may2014collocating`, Introduction, PDF pp. 2–3); applying intermediate-level
  knowledge "is not guaranteed to predict certain outcomes or successful designs" (`hook2012strong`, locus
  5); a list of guidelines is intermediate-level knowledge too (`hook2012strong`, locus 2).
- As written, P7's outcome is "satisfy P1–P4", which presumes P1–P4. My reading. If kept, compare principles
  that carry their grounding with principles that do not (the reading in the `beaudouinlafon2021generative`
  card), against a bare list, on an outcome that does not depend on P1–P4.

**Across P1–P7.** `poornikoo2023model` sets out four levels of predictive power (Table 1, p. 428), and the
card places P1–P7 at levels 1–2 (card's application). Stating a measure and a comparison for each split
proposition answers that objection.

## 5. Open

### Sources still unread that a referee would expect

- **Thomas and Johnston (1981).** Metadata only (`thomas1981illusion`). PAPER.md L255 says so. Several cards
  quote the book at second hand (`lasseter1987principles`, `pinhanez2017design`, `mckendree1991film`,
  `frank2019frame`). Internet Archive loan, per DECISIONS.
- **Silvio (2019), p. 52, and Silvio (2010).** Closed, no author copy. Both c4 and c7 rest on them through
  Stark.
- **Ostinelli (2024)**, `ostinelli2024unintended`. Approved for a card, not held, needs interlibrary loan.
  It bears on P2's explanation comparator.
- **Cheng et al. (2026), the *Science* version of record.** Unread and not licensed (`BROWSER_LIST.md`).
- **McLaren's text at source.** Nobody has seen *Cinéma 57*, no. 14, or Sifianos (1995). The words rest on
  one transcription in a 2014 chapter.
- **Gielniak and Thomaz**, on anticipation raising accuracy (`szafir2014communication`, §2.2, p. 359). It
  bears directly on L235 and on P4.
- **He et al. (2025)** (`he2025plan`, pointer); **Carlshamre (2002)** and Klein's Part 2
  (`klein2007flexecution`); **Näsholm et al. (2014)** and **Perry and Scerbo (2019)** (`perry2022impact`,
  locus 13); **May and Barnard (1995)** (`may2014collocating`); **Dekker and Hollnagel (2004)**, an F20
  anchor with no card (`dewinter2024ergonomics`); **Hadfield and Koh (2026)** (`hermann2026uncertainty`,
  locus 14); **Madhavan and Wiegmann (2007)**, a TIES review of human–human and human–automation trust
  (`kulms2019more`, reference 55).
- **Pointers approved without a card** (DECISIONS, run 3, S3): `mohanty2025what`, `chen2026comparing`,
  `ibrahim2026training`, `salvi2026`, `kim2025`, `kasibatla2026`.
- **Cited in PAPER.md with no card in this library.** Kahneman and Klein (2009), Burrell (2016), and D. Stark
  and Vanden Broeck (2024) are pointers to cards in other lab libraries (`POINTERS.md`). DeVito (2021) has
  neither a card nor a pointer row; I found the name only in `FACETS_3_B.md` and `GAP_CHECK_2.md`. Hunt
  (2026a–d) are the author's own; L235 says P2–P4 and P6 restate claims from Hunt (2026b), a Substack post.
- **Cited in PAPER.md at abstract depth:** `leveson2000intent`, `vaithilingam2025semantic`,
  `dragan2013legibility`, `ananny2018seeing`. `chiou2023trusting` is also abstract only.

### Versions to map before citing page numbers

Not the version of record, per the cards: `may2014collocating` (accepted manuscript), `parmar2022designing`
(PMC author manuscript), `bates1989design` (author's HTML, section locators only), `riggs2016development`
(Zenodo manuscript), `abdollahpouri2020multistakeholder` (arXiv v2 under a different title),
`cohn2024believing`, `bucinca2020proxy`, `tang2025ads`, `lima2023blaming`, `lee2024one`, `kurian2025once`,
`zhang2026narrative`, `tan2026impact`. Preprints with no venue confirmed in the card:
`cavez2026tellimation`, `rauchfleisch2026toward`, `fernandes2026explaining`, `yazan2026decision`,
`batista2026rational`, `wadi2026whom`, `lange2026unilateral`, `tack2026llms`, `solomon2025assessing`,
`carro2026human`, `schimmelpfennig2025humanlike`, `ai2026llmadbench`. `bartosiak2026toward` is a forthcoming
preprint whose DOI did not resolve on 3 Dec (card).

### Searches owed

OpenAlex (F20 q3–10 and 14 legs across G3, F19, F21), Semantic Scholar (429) and Scholar Gateway
(ACCESS_DENIED on every call), per `RUN_REPORT.md`. The two gap claims (c9, m7) are stated against the
searches that ran.

### Claims with no card, or with too few

- **c2:** no full-text card and no run-3 card. "Biological" and "emotional" have no source.
- **c4, c6, c8, c9:** no run-3 card. The frame stands where run 2 left it.
- **p1 and p6:** one card each, and neither card tests the proposition.
- **F13** (competence and intuition under opaque, changing rules): 0 cards. "Intuitive" in row 3, and the
  conditions L102 takes from Kahneman and Klein, have no card here.
- **No card at all** for: a counterpart bound together with the person; decision craft manipulated against
  character craft; designers as participants; attribution across regenerated replies; a counterpart tracing
  a person's intent; a rule change cued against one left silent; a change landed between decisions against
  one landed inside a decision; any measure of algorithmacy.

### Inconsistencies in the library

- `joubertlaurencin2014andre`: the verifier checked 13 of 13 loci and the hand-check says "12/12".
  `frank2019frame`: the verifier checked 17 of 17 and the hand-check says "all 15".
- `RUN_REPORT.md` says the 65 run-3 cards are "all full text"; `frank2019frame` has `read_depth: partial`.
- The editor of *Animating Film Theory* is "Karen Redrobe" in Crossref and "K. Beckman" in the triage; the
  title page is not held (`joubertlaurencin2014andre`, Caution).
- The "Silvio 2010's venue" item in DECISIONS does not match PAPER.md (section 3).
- Printed statistics that the cards flag, which matter if the rewrite cites them: three identical
  F(3,8) = 10.8 in Experiment 3 of `may2014collocating`; a printed p < .001 for F(3,17) = 4.30 in
  `riggs2016development` that the card computes as .020; standard errors in Table 3 of `cohn2024believing`;
  N = 179 reported against cells that sum to 176 in `tang2025ads`; N = 305 against cells that sum to 319 in
  `parmar2022designing`; means of 5.12 and 5.176 on scales the paper describes as 5-point in
  `balaskas2026when` (Table 2, p. 13; locus 8; card, Caution).

### What I could not check

- Whether any card misreports its source. I opened no PDF.
- The "Verification" sections of the earlier cards, and 59 earlier cards in full.
- Figure readings that the cards mark as approximate: `cohn2024believing` (about 0.06), `wang2023watch` (the
  no-change condition), `schimmelpfennig2025humanlike` (competence).
- Whether `GAP_CHECK_3.md` agrees with the c9 and m7 rows; I did not read it.
- Page numbers in PAPER.md where a card gives PDF pages or section locators only.
