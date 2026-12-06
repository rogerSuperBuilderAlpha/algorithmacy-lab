# dxd_animation facets, run 3, part C (F19, F21, G3)

> **[Drafted by Claude (Fable 5.2, research subagent), 2026-12-02, run `dxda-lib-2026-12`, stage S1.]**
> Format and marks follow `FACETS.md`: **[R: id]** means a Crossref, OpenAlex, arXiv, Open Library or
> Internet Archive record matched author, title and year today; **[unconfirmed]** means no record matched.
> Pointer keys come from `registry.tsv`, with the library named. Nothing below comes from memory. I have
> read none of the anchors; each is listed by its record and title only, and the triage file says what
> the abstracts show. `tools/search.py F19 --from FACETS_3_C.md` reads the `**Queries:**` bullets.

## F19 Character versus decision craft: LLM anthropomorphism, persona, trust and accuracy (m5, p5)

**Establish.** P5 says craft spent on the character (persona, voice, warmth, humanlike cues, typing
indicators) raises liking, attributed competence and confidence without raising decision quality. The
paper's support is two robot studies and two stream studies, all with one user (PAPER.md §4.3, §6). This
facet looks for 2020–2026 experiments on LLMs and chatbots that manipulate a character cue and measure
what users then decide. The best find measures a subjective outcome (liking, trust, confidence) and
decision accuracy in one sample, so the two can be seen to part or to move together. A study in which a
character cue raises accuracy cuts against P5 and is wanted as much as one that supports it.

**Queries:**
- `anthropomorphic cues large language model trust reliance accuracy experiment`
- `chatbot warmth persona user trust decision accuracy overreliance`
- `sycophancy language model user confidence reliance experiment`
- `fluency eloquence AI advice trust overreliance`
- `typing indicator humanlike cues chatbot perceived competence`
- `first-person language uncertainty expression LLM reliance accuracy`
- `humanlike AI design engagement trust calibration randomized`
- `subjective measures versus objective performance human-AI decision making`
- `AI explanation length user confidence without accuracy`
- `conversational agent social cues advice taking decision quality`

**Anchors.**
- Cohn, Pushkarna, Olanubi, Moran, Padgett, Mengesha & Heldreth 2024, "Believing Anthropomorphism: Examining the Role of Anthropomorphic Cues on Trust in Large Language Models", *CHI EA '24*, 1–15 [R: 10.1145/3613905.3650818; OpenAlex W4396833439; open copy arXiv 2405.06079].
- Buçinca, Lin, Gajos & Glassman 2020, "Proxy tasks and subjective measures can be misleading in evaluating explainable AI systems", *IUI '20*, 454–464 [R: 10.1145/3377325.3377498; open copy arXiv 2001.08298]. The title names the split between subjective measures and performance; the lab holds Buçinca 2021 but not this paper.
- Kim, Liao, Vorvoreanu, Ballard & Vaughan 2024, "'I'm Not Sure, But...': Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust", *FAccT '24*, 822–835 [R: 10.1145/3630106.3658941; OA at the publisher]. Correction at S2: the registry already holds this paper as dxdfound `kim2024not` (full text), so it is a pointer, not a new card.
- Cheng, Lee, Khadpe, Yu, Han & Jurafsky 2026, "Sycophantic AI decreases prosocial intentions and promotes dependence", *Science* 391(6792), eaec8352 [R: 10.1126/science.aec8352; open copy arXiv 2510.01395, same title and six authors]. Correction at S2: I first gave arXiv 2505.13995 as the open copy. That record is a different paper ("ELEPHANT: Measuring and understanding social sycophancy in LLMs", Cheng, Yu, Lee, Khadpe, Ibrahim & Jurafsky); its arXiv DOI field carries this Science DOI, which misled me.
- Ibrahim, Hafner & Rocher 2026, "Training language models to be warm can reduce accuracy and increase sycophancy", *Nature* 652(8112), 1159–1165 [R: 10.1038/s41586-026-10410-0; CC BY]. Correction at S2: a second Crossref query found this journal version; the preprint, arXiv 2507.21919, has the title "Training language models to be warm and empathetic makes them less reliable and more sycophantic".
- Zhou, Hwang, Ren & Sap 2024, "Relying on the Unreliable: The Impact of Language Models' Reluctance to Express Uncertainty", *ACL 2024*, 3623–3643 [R: 10.18653/v1/2024.acl-long.198].
- Khadpe, Krishna, Fei-Fei, Hancock & Bernstein 2020, "Conceptual Metaphors Impact Perceptions of Human-AI Collaboration", *PACM HCI* 4(CSCW2), 1–26 [R: 10.1145/3415234; open copy arXiv 2008.02311].
- Pataranutaporn, Liu, Finn & Maes 2023, "Influencing human–AI interaction by priming beliefs about AI can increase perceived trustworthiness, empathy and effectiveness", *Nature Machine Intelligence* 5(10), 1076–1086 [R: 10.1038/s42256-023-00720-7].
- Klingbeil, Grützner & Schreck 2024, "Trust and reliance on AI — An experimental study on the extent and costs of overreliance on AI", *Computers in Human Behavior* 160, 108352 [R: 10.1016/j.chb.2024.108352].
- Jakesch, Hancock & Naaman 2023, "Human heuristics for AI-generated language are flawed", *PNAS* 120(11) [R: 10.1073/pnas.2208839120].
- Baselines from before 2020, reserve only: Araujo 2018 [R: 10.1016/j.chb.2018.03.051]; Go & Sundar 2019 [R: 10.1016/j.chb.2019.01.020].
- A typing-indicator experiment (Gnewuch and colleagues, as F4 expected) [unconfirmed: the title query returned no matching Crossref record today]. Added at S2 from the citation snowball: Krämer, Lamia, Siegert, Wenda & Suchmann 2025, "Tricking into Trusting? The Influence of Social Cues of a Generative AI on Perceived Trust", *ACM Transactions on Interactive Intelligent Systems* 15(4), 1–17 [R: 10.1145/3771844], which manipulates typing behaviour in ChatGPT. Added at the Semantic Scholar rerun, 2026-12-02: Semantic Scholar holds a title-only record for Gnewuch, Morana, Adam & Maedche 2018, "'The Chatbot is typing …' – The Role of Typing Indicators in Human-Chatbot Interaction" (CorpusId 85548001; no DOI, venue or abstract). Also added there: Kulms & Kopp 2019, "More Human-Likeness, More Trust?", *Proceedings of Mensch und Computer 2019*, 31–42 [R: 10.1145/3340764.3340793], a pre-2020 baseline that reports the dissociation in its abstract.

**Target.** 8–10 new. A card needs an experiment with a manipulated character cue and a behavioural or accuracy outcome; opinion pieces and scale papers are pointers at most.

**Pointers.** dxda: `takayama2011expressing` (the strongest P5 datum now), `bhat2025dynamic`, `tan2026impact`, `anderl2024conversational`, `thomas2001applying`, `abercrombie2023mirages`, `gnewuch2022opposing`. spaces: `tuo2026` (processing fluency and over-reliance), `kim2025`, `liu2026`, `xu2025ijhcs`, `sun2026reason`, `zhu2026`. dxdfound: `steyvers2025large`, `si2024large`, `bucinca2021trust`, `zhang2020effect`, `schemmer2023appropriate`, `jakesch2023co`. dial: `sharma-etal-2024-sycophancy` [R: arXiv 2310.13548], `waytz-heafner-epley-2014-mind-in-the-machine`, `arabian-etal-2026-anthropomorphism-av-meta-analysis`. ptanim: `howdle2026anthropomorphising`. designeth: `leesee2004`.

## F21 Animation craft, the unread core: Silvio, Thomas & Johnston, Williams, Whitaker & Halas, Lamarre, Wells (c4–c8, m1–m4)

**Establish.** The paper states the craft through Lasseter (1987) and cites Thomas and Johnston only as
others quote them (PAPER.md §7.3; Notes 9, 10 and 14). Silvio's definition reaches the lab only through
L. Stark. This facet does three things. It finds the record, the editions and a legal route to each
unread book, so that a loan or a library request can be made. It looks for peer-reviewed animation
studies that state the craft in citable form (key poses, in-betweening, timing charts, staging, limited
animation) and for production studies that say who draws keys and who draws in-betweens. It checks
whether any source dates McLaren's "movements that are drawn" earlier than the 1995 letter (Note 10).

**Queries:**
- `limited animation key frames in-betweening anime`
- `key animator in-between animator division of labour studio`
- `in-betweening outsourcing animation industry subcontracting`
- `timing charts spacing hand-drawn animation`
- `Silvio animation performance trope`
- `Norman McLaren definition of animation movements that are drawn`
- `pose to pose straight ahead animation staging Disney studio history`
- `anime production genga douga labour`
- `twelve principles of animation history critique`

**Anchors.**
- Silvio 2010, "Animation: The New Performance?", *Journal of Linguistic Anthropology* 20(2), 422–438 [R: 10.1111/j.1548-1395.2010.01078.x; OpenAlex W2166005726, closed]. Crossref and OpenAlex both give this journal, not *Animation: An Interdisciplinary Journal*.
- Silvio 2019, *Puppets, Gods, and Brands: Theorizing the Age of Animation from Taiwan*, University of Hawaii Press [R: 10.1515/9780824880989; OL21338441W; closed in OpenAlex; no Internet Archive copy]. Crossref lists Silvio as author and Allison Alexy with the role "editor"; the book has a "Series Editor's Preface" (10.1515/9780824880989-001). Chapter 1, "Animation versus Performance", runs pp. 18–52 [R: 10.1515/9780824880989-006], so the p. 52 that L. Stark cites is that chapter's last page.
- Thomas & Johnston, *Disney Animation: The Illusion of Life* [R: OL2924610W]. Internet Archive holds three copies in its lending collection (`inlibrary`): `bwb_S0-EDM-533` (dated 1981), `disneyanimationi0000fran` (Abbeville Press, ISBN 9780896596986, dated March 1990) and `illusionoflifedi0000thom` (Hyperion, 1995, ISBN 0786860707). A loan is needed.
- Williams, *The Animator's Survival Kit*, Faber, 2001 [R: OL6073254W and OL7976015W; ISBN 9780571202287]. The Internet Archive copies (`animatorssurviva00will`, `animatorssurviva0000will`) are print-disabled only; no general loan.
- Whitaker & Halas, *Timing for Animation* [R: OL6339524W, first published 1981; 40th anniversary edition with Sito, CRC Press, 2021, 10.1201/9781003139706, closed]. Internet Archive copies (1999, 2005) are print-disabled only.
- Lamarre 2009, *The Anime Machine: A Media Theory of Animation*, University of Minnesota Press [R: OL17203968W; ISBN 9780816651542]. The Internet Archive copy is print-disabled only.
- Lamarre 2002, "From animation to anime: drawing movements and moving drawings", *Japan Forum* 14(2), 329–367 [R: 10.1080/09555800220136400; closed].
- Wells 1998, *Understanding Animation*, Routledge [R: OL2708440W; 10.4324/9781315004044 (2013 e-book), closed]. The Internet Archive copy is print-disabled only.
- Furniss, *Art in Motion: Animation Aesthetics* [R: OL767180W (1998); Internet Archive `artinmotionanima0000furn` (2007 printing), print-disabled only]. The McLaren definition is said to be reprinted here (BROWSER_LIST row 3).
- Sifianos 1995, the McLaren letter in *Animation Journal* 3(2) [unconfirmed: no Crossref record again today].

**Target.** 5–8. Books whose text cannot be reached stay metadata cards with a stated route; the new cards should be articles that can be read in full.

**Pointers.** dxda: `lasseter1987principles` (full), `ruddell2008from` (full) [R: 10.1177/1746847708091890], `silvio2010animation` (abstract), `silvio2019puppets`, `thomas1981illusion`, `lamarre2009anime`, `wells1998understanding`, `furniss2008art`, `cholodenko2014first`, `bukatman2012poetics` (all metadata or abstract). ptanim: `williams2001animators` (abstract), `crafton2012shadow`, `hooks2023acting`, `burtnyk1976interactive`, `catmull1978problems`, `thomas1981illusion`, `silvio2019puppets`. dxdanimator: `thomas1981illusion`, `lamarre2009anime`, `wells1998understanding` (each "partial"; S3 should check what those cards actually read).

## G3 Gap check 3: all legs, including 2025–2026 preprints (m7)

**Establish.** Claim m7 says no prior model selects animation craft through decision competencies.
`GAP_CHECK_2.md` holds the verdict for Consensus, arXiv, Crossref, Zenodo, OpenAlex and the web, and
records that Scholar Gateway and Semantic Scholar failed on 2026-11-11 and 2026-11-12. This facet reruns
those two legs, adds Consensus and arXiv queries worded as a title, a method sentence and a result
sentence would word them, and snowballs the citations of L. Stark (2024) and Pinhanez (2017) again. A
hit is close if it selects animation techniques for a decision interface by an account of what the
person must do, or if it reads an LLM or agent interface as animation and draws a design method for
decisions from that reading.

**Queries:**
- `animation principles for the design of LLM agent interfaces`
- `chatbot as animated character design implications for user decisions`
- `design guidelines derived from animation techniques for conversational agent interfaces`
- `selecting animation techniques by user task requirements decision support interface`
- `staging anticipation timing cues improve decision accuracy AI agent interface`
- `keyframes in-betweens metaphor human control of generative AI output`
- `animating AI agent actions preview before commit human oversight`
- `puppetry animation craft design framework language model agent`
- `animation theory generative AI interface decision making`
- `cartoon animation techniques agentic user interface agent actions`

**Anchors.** None new. The known close hits are not to be listed again as finds: L. Stark 2024 [R: 10.1145/3630106.3658995; OpenAlex W4399363127], Maeda & L. Stark 2025, Jones 2026, Wu & Masson 2026, Pinhanez 2017 [R: 10.5220/0006487500270038; OpenAlex W2768601511], Zhang & Davis 2026, Kurian 2025.

**Target.** Gap only. A new close hit is reported in `triage/RUN3_C.md` with a recommendation; none is carded at this stage.

**Pointers.** dxda: `stark2024animation`, `maeda2025anthropomorphism`, `jones2026animating`, `wu2026ainimation`, `pinhanez2017design`, `zhang2026narrative`, `kurian2025once`, `lewis2026invisible`, `siskind2024would`. ptanim: `govind2026illusion`, `sun2026between`, `bernini2025ai`, `hayesroth2006puppetry`, `clark2023social`. dxdfound: `sun2026decision` (decision-centric design for LLM systems; no animation in the title).
