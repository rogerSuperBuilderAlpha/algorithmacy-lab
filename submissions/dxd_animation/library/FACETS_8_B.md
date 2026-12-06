# dxd_animation facets, run 8, part B (F34, F35, F36)

> **[Drafted by Claude (Opus 5.5, research subagent), 2026-12-05, run `dxda-lib-2026-12f`, stage S1.]**
> Same format and marks as `FACETS_7_A.md`. S2 searches from this file
> (`python3 -I tools/search.py F34 --from FACETS_8_B.md`). **[R: id]** means a Crossref, OpenAlex or Open
> Library record matched author, title and year today (2026-12-05); the id is a DOI, an OpenAlex work id (W…)
> or an Open Library work id (OL…W). **[unconfirmed]** means no record matched on all three. Every pointer key
> was checked against `~/iit-playground/dxd_animation_local/registry.tsv` today. Nothing below comes from
> memory: where I remembered a work, I searched for it and list it only when a record came back. Candidate
> anchors from the first search (`SEARCH_LOG.md` §H; raw files `2026-12-05_H2`, `_H3`, `_H4`, `_H6`) were
> re-confirmed by DOI today. No API returned 429. Open Library timed out once and returned HTTP 500 once on the
> Tillis query; a third query matched. Claims are tagged q0…q12 to match the plan's Q rows. What a work
> is "for" in the anchor notes is my reading of its title and, where I fetched one, its abstract; none of these
> works was read in full here. Lines marked ` (rival)` are written to find the rival answer.

## Where the claims sit

| Facet | Claims | Plan rows | New (target) |
|---|---|---|---|
| F34 What the audience does | q7, q8, q12 | Q7 audience state; Q8 visible operator; Q12 where audiences look | 7 |
| F35 Belief in AI characters | q8, q9 | Q8 showing the operator or seams; Q9 what belief does to users | 6 |
| F36 Prior transfers and the novelty check | q10, q11 | Q10 map of transfers and their tests; Q11 documented gap search | 6 |

## F34 What the audience does: disbelief, double vision, make-believe, depiction, magic, ventriloquism, gaze (q7, q8, q12)

**Establish.** Q7 asks what state an audience is in before a puppet or animated figure, and the plan fixes
five answers: willing suspension of disbelief (Coleridge, held in ptanim at partial depth), double vision
(Tillis, metadata only), make-believe (Walton, metadata only), depiction (Clark & Fischer, abstract only) and
recognition with a momentary forgetting (Barker 2019, abstract read on 5 Dec). The facet must upgrade at least
two of these from metadata to a read source, so the Q7 verdict compares positions on loci, not titles. Q8 asks
whether a visible operator stays in mind. The only evidence held is a practitioner's report, carried in
`lewis2026invisible`, that audiences stop noticing a visible puppeteer after about 30 seconds; no study tests
it. Two rival accounts of the operator are missing: stage magic, where the operator is seen and attention is
steered away (and there are eye-tracking studies), and ventriloquism, where the operator is seen and the voice
is heard as the figure's. Developmental work on dual representation tests whether one can hold an object as
itself and as a symbol at once, which is double vision put to test. Q12 needs any eye-movement study of
audiences watching puppets or animation. The rival answer, stated plainly: the audience never suspends
anything; it knows throughout and enjoys a depiction or a game.

**Queries:**
- `double vision puppet audience object and character simultaneously`
- `willing suspension of disbelief puppetry spectator`
- `make-believe depiction theory puppets animated characters` (rival)
- `dual representation young children symbolic object scale model`
- `eye tracking audience puppet theatre gaze puppeteer`
- `eye movements viewers animated film attention narrative`
- `magic misdirection eye movements attention visible performer` (rival)
- `ventriloquism voice attribution audience visible operator` (rival)
- `visible puppeteer audience stops noticing manipulator bunraku`

**Anchors.**
- Coleridge 1817, *Biographia Literaria* [R: OL26034W]. Held in ptanim (`coleridge1817biographia`, partial); ch. XIV sentence read 5 Dec (Gutenberg no. 6081). Pointer, not a new card.
- Tillis 1992, *Toward an aesthetics of the puppet* [R: OL1857491W]. The source of "double vision" per the plan; first priority for a depth upgrade. A review exists: Rovit 1994, *Theatre Journal* [R: 10.2307/3208478], useful only if the book cannot be fetched.
- Walton 1990, *Mimesis as make-believe* [R: OL4801866W]. Rival to suspended disbelief.
- Clark & Fischer, "Social robots as depictions of social agents", *Behavioral and Brain Sciences* [R: 10.1017/s0140525x22000668]. Crossref's issued year is 2022; ptanim keys it `clark2023social`. The volume year was not seen today; S5 fixes it (README rule 4).
- Barker 2019, "Intersubjective traps over tricks on the Kazakhstani puppet stage: Animation as dicentization", *Journal of Linguistic Anthropology* [R: 10.1111/jola.12227]. The "recognition plus momentary forgetting" answer, per its abstract (raw file H2, item 2).
- Hamilton 2015, "The 'uncanny valley' and spectating animated objects", *Performance Research* [R: 10.1080/13528165.2015.1026731].
- Díaz Barriga 2024, "In your sight and in your mind: The puppeteer as cognitive guide in Koryū Nishikawa V and Tom Lee's *Shank's Mare*", *Theatre Topics* [R: 10.1353/tt.2024.a942001]. The visible operator as guide, which bears on Q8.
- Cohen 2017, "Puppets, puppeteers, and puppet spectators", *Contemporary Theatre Review* [R: 10.1080/10486801.2017.1298100].
- Grant 2020, "'Objects with objectives': Applied puppetry from practice into theory", *Applied Theatre Research* [R: 10.1386/atr_00023_1]; Flabat 2022, *Theatrical Colloquia* [R: 10.35218/tco.2022.12.1.02] (Crossref lists the institution as first author). Both read in part on 5 Dec, text layers held locally; card from those.
- Gross 2011, *Puppet: An essay on uncanny life* [R: 10.7208/chicago/9780226309606.001.0001]. Posner, Orenstein & Bell (eds.) 2014, *The Routledge Companion to Puppetry and Material Performance* [R: 10.4324/9781315850115], for a chapter on spectatorship if one exists.
- Hetherington & McRae 2017, "Make-believing animated films featuring digital humans", *Animation* [R: 10.1177/1746847717710738]. Walton's account applied to animation audiences.
- Developmental: Lillard 2022, "Pretending at hand: How children perceive and process puppets", *Cognitive Development* [R: 10.1016/j.cogdev.2022.101202]; DeLoache 1987, "Rapid change in the symbolic functioning of very young children", *Science* [R: 10.1126/science.2446392]; DeLoache, Miller & Rosengren 1997, "The credible shrinking room", *Psychological Science* [R: 10.1111/j.1467-9280.1997.tb00443.x]; DeLoache 2004, "Becoming symbol-minded", *Trends in Cognitive Sciences* [R: 10.1016/j.tics.2003.12.004]; Goldman & Poulin-Dubois 2024, "Children's anthropomorphism of inanimate agents", *WIREs Cognitive Science* [R: 10.1002/wcs.1676].
- Magic (rival, and gaze evidence): Kuhn & Tatler 2005, "Magic and fixation: Now you don't see it, now you do", *Perception* [R: 10.1068/p3409bn1]; Kuhn, Amlani & Rensink 2008, "Towards a science of magic", *Trends in Cognitive Sciences* [R: 10.1016/j.tics.2008.05.008]; Macknik et al. 2008, "Attention and awareness in stage magic", *Nature Reviews Neuroscience* [R: 10.1038/nrn2473]; Lamont & Wiseman 1999, *Magic in theory* [R: OL5786024W]; Kuhn 2019, *Experiencing the impossible* [R: OL20156528W].
- Ventriloquism (rival): Connor 2000, *Dumbstruck* [R: OL2457287W], a cultural history; no empirical study of a ventriloquist audience came back from OpenAlex today (one query, top 3 read by title).
- Gaze at animation (Q12): Batty, Dyer, Perkins & Sita 2016, "Seeing animated worlds: Eye tracking and the spectator's experience of narrative" [R: OpenAlex W2606256873]; venue not in the record (RMIT repository copy); its abstract reports eye tracking of viewers of a montage from *Up*. Bálint (first author) 2018, "Shot scale and viewers' responses to characters in animated films", in *Emotion in Animated Films* [R: 10.4324/9780203731253-9]; co-authors and method not seen.
- The 30-second fade: no study that tests it came back today (two OpenAlex queries on puppeteer visibility and spectator gaze, top 3 each). S2 runs the last query bullet in four sources before Q8 is marked "not found".

**Target.** 7 new. Priority: (1) Tillis 1992 and Walton 1990 upgraded from metadata (pointer keys, new depth counts toward the target); (2) Barker 2019 and Díaz Barriga 2024; (3) Kuhn & Tatler 2005 and one magic review (Kuhn, Amlani & Rensink 2008 or Macknik et al. 2008) as the rival account of a seen operator with gaze data; (4) one dual-representation source (DeLoache et al. 1997 or DeLoache 2004) and Lillard 2022; (5) Batty et al. 2016 for Q12; (6) Grant 2020 from the held text layer. Connor 2000 only if a chapter is reachable.

**Pointers.** ptanim: `coleridge1817biographia` (partial), `tillis1992toward` (metadata), `walton1990mimesis` (metadata), `clark2023social` (abstract), `tomko2015beyond` (abstract), `kleist1972on` (full_text), `scholl2000perceptual` (full_text), `gao2009psychophysics` (full_text), `kaplin1999puppet` (abstract), `gerrig1993experiencing` (abstract), `green2000role` (abstract), `crafton2012shadow` (metadata), `silvio2019puppets` (metadata). dxda: `lewis2026invisible` (full_text; carries the 30-second report), `pinhanez2017design` (full_text; the "yes" side of Q8), `siskind2024would` (full_text; magic principles in chatbot talk), `smith2012attentional` (metadata), `frank2019frame` (partial), `heider1944experimental` (metadata), `mori2012uncanny` (abstract), `thomas1981illusion` (metadata). dxdanimator: `heider1944experimental` (partial), `mori2012uncanny` (partial).

## F35 Belief in AI characters: benefit and harm, role-play, break the illusion, seams, media equation (q8, q9)

**Establish.** Q9 asks what belief in an AI character does to people, with three answers fixed: it helps; it
harms; the outcome depends on holding fiction and fact together. Held already: Shanahan et al. 2023 on role
play (`shanahan2023role`), Abercrombie et al. 2023 on anthropomorphism in dialogue systems, and a set of
anthropomorphic-cue trust studies in dxda (`cohn2024believing`, `kramer2025my`, `kramer2025tricking`,
`colombatto2025influence`). Missing are the harm cases (parasocial ties, over-trust, delusion), the
benefit cases, and the explicit "break the illusion" position (Diefenbach & Ullrich 2026). For Q8 the facet
needs evidence on what happens when a system shows its limits, seams or operator: limitation disclaimers
(Metzger et al. 2024), told-about-the-operator designs (Kory-Westlund & Breazeal), and seamful design, which
four lab libraries already hold. The rival answer, stated plainly: people treat computers as social actors with
no craft at all (Reeves & Nass 1996; Nass, Steuer & Tauber 1994; the ELIZA effect), so the animator's craft adds
nothing to belief that a bare text interface does not already produce. "Co-opt" is defined from Stark & Vanden
Broeck (2024), held in full elsewhere; it is a pointer, not a search.

**Queries:**
- `parasocial relationship chatbot companion harms users`
- `anthropomorphic conversational agents benefits and risks`
- `AI psychosis delusion chatbot users`
- `role-play fiction account of large language model characters`
- `destroy the illusion of speaking to a human LLM interface ethics`
- `limitation disclaimer conversational agent user trust experiment`
- `seamful design AI showing seams users`
- `computers are social actors mindless social responses minimal cues` (rival)
- `ELIZA effect attribution of understanding simple program` (rival)

**Anchors.**
- Harm and benefit: Maeda & Quan-Haase 2024, "When human-AI interactions become parasocial: Agency and anthropomorphism in affective design", FAccT [R: 10.1145/3630106.3658956]; Peter, Riemer & West 2025, "The benefits and dangers of anthropomorphic conversational agents", *PNAS* [R: 10.1073/pnas.2415898122]; Osler 2026, "Hallucinating with AI: Distributed delusions and 'AI psychosis'", *Philosophy & Technology* [R: 10.1007/s13347-026-01034-3]; Mehta et al. 2026, "The dynamics of delusion: Modeling bidirectional false belief amplification in human-chatbot dialogue", arXiv [R: 10.48550/arxiv.2604.25096]; Smith, Bradbury & Karney 2025, "Can generative AI chatbots emulate human connection?", *Perspectives on Psychological Science* [R: 10.1177/17456916251351306]; Boissin et al. 2025, "Dialogues with large language models reduce conspiracy beliefs even when the AI is perceived as human", *PNAS Nexus* [R: 10.1093/pnasnexus/pgaf325] (a benefit case where belief in a human partner did not block the effect, per its title). Horton & Wohl 1956, "Mass communication and para-social interaction", *Psychiatry* [R: 10.1080/00332747.1956.11023049], the source of "para-social".
- Belief manipulated: Pataranutaporn et al. 2023, "Influencing human–AI interaction by priming beliefs about AI…", *Nature Machine Intelligence* [R: 10.1038/s42256-023-00720-7].
- Break the illusion: Diefenbach & Ullrich 2026, "Why we need to destroy the illusion of speaking to a human", arXiv [R: 10.48550/arxiv.2603.16633] (abstract read 5 Dec). Ivarsson & Lindwall 2023, "Suspicious minds: The problem of trust and conversational agents", *CSCW* [R: 10.1007/s10606-023-09465-8]. Jaidka & Cai 2026, "Why we believe chatbots: trust calibration as a design problem", *Frontiers in Psychology* [R: 10.3389/fpsyg.2026.1935527]. Keane 2026, "From talking tools to metahumans", *JRAI* [R: 10.1111/1467-9655.70133].
- Showing limits or the operator (Q8): Metzger, Miller et al. 2024, "Empowering calibrated (dis-)trust in conversational agents: A user study on the persuasive power of limitation disclaimers vs. authoritative style", CHI [R: 10.1145/3613904.3642122]. Kory-Westlund & Breazeal 2016, "Transparency, teleoperation, and children's understanding of social robots", HRI [R: 10.1109/hri.2016.7451888]; its abstract describes a proposed study in which children are told of the teleoperator before or after the interaction, so it holds no result. A results paper is not yet identified: Kory-Westlund et al. 2019, "Assessing children's perceptions and acceptance of a social robot", IDC [R: 10.1145/3311927.3323143] matched by title, but whether it reports the teleoperator manipulation is [unconfirmed].
- Seams: Chalmers & MacColl 2003, "Seamful and seamless design in ubiquitous computing" [unconfirmed: no Crossref match today]; the lab holds Chalmers 2003 and Chalmers & Galani 2004 instead (Pointers).
- Rival (no craft needed): Nass, Steuer & Tauber 1994, "Computers are social actors", CHI [R: 10.1145/191666.191703]. Coghlan 2024, "Anthropomorphizing machines: Reality or popular myth?", *Minds and Machines* [R: 10.1007/s11023-024-09686-w]. Wardrip-Fruin 2009, "The Eliza effect", chapter [R: OpenAlex W2544032620]. Dillon 2020, "The Eliza effect and its dangers: from demystification to gender critique", *Journal for Cultural Research* [R: 10.1080/14797585.2020.1754642]. Natale 2021, *Deceitful media* [R: 10.1093/oso/9780190080365.001.0001] (held in lima at extended preview). Turkle 2011, *Alone together* [R: OL16095273W]. Weizenbaum, *Computer power and human reason* [unconfirmed year: Open Library OL5069877W gives first publication 1975; the edition year must be fixed from a record before citing].

**Target.** 6 new. Priority: (1) Peter, Riemer & West 2025 and Maeda & Quan-Haase 2024 (benefit and harm side by side); (2) Diefenbach & Ullrich 2026 (break the illusion); (3) Metzger et al. 2024 (showing limits, measured); (4) Nass, Steuer & Tauber 1994 as the rival, with `reeves1996media` and `nass2000` as pointers; (5) Osler 2026 for delusion; (6) one teleoperator-disclosure result if S2 finds one, else Pataranutaporn et al. 2023.

**Pointers.** dxda: `shanahan2023role` (full_text), `abercrombie2023mirages` (full_text), `maeda2025anthropomorphism` (full_text; a different Maeda paper from the 2024 anchor), `weizenbaum1966eliza` (abstract), `natale2019if` (full_text), `gambino2020building` (abstract), `epley2007seeing` (abstract), `cohn2024believing`, `kramer2025my`, `kramer2025tricking`, `colombatto2025influence`, `lange2026unilateral`, `schilke2025transparency`, `jakesch2019ai` (all full_text), `siskind2024would` (full_text). ptanim: `shanahan2024talking` (full_text), `bernini2025ai` (abstract), `bottazzigrifoni2025bewitching` (full_text), `howdle2026anthropomorphising` (full_text), `floridi2026ai` (full_text). dxdanimator: `reeves1996media` (partial), `epley2007seeing` (partial). lima: `reeves1996` (extended_preview), `nass2000` (full_text), `sundar2000` (full_text), `natale2021` (extended_preview). monograph: `nass2000machines` (abstract). Seams: designeth `chalmersgalani2004` (full_text), `inmanribes2019` (abstract_only); dial `chalmers-2003-seamful-design-eurowearable`, `chalmers-2003-seamful-design-ubicomp-workshop`, `barkhuus-polichar-2010-empowerment-through-seamfulness`, `ehsan-etal-2024-seamful-xai`, `inman-ribes-2019-beautiful-seams` (all verified); dxdfound `ehsan2024seamful` (partial); hospitality `chalmers2004seamful` (full-text), `ehsan2024seamfulxai` (full-text). Co-opt (definition, no search): lima `starkvandenbroeck2024` (full_text), research `stark2024` (full_text), monograph `stark2024principles` (full_text); also coordsov `stark2024principles` (abstract), slacker `stark2024principles` (verified).

## F36 Prior transfers and the novelty check: animation and puppetry into agents, chatbots and robots; stop motion and AI (q10, q11)

**Establish.** Q10 needs a map of what has already been carried from animation and puppetry into agents,
chatbots and robots, and which transfers were tested on users. Held in dxda at full text: `bates1994role`
(believable agents), `ribeiro2012illusion` and `takayama2011expressing` (animation principles for robots),
`schulz2019animation` (a review of HRI user studies using animation techniques), `pinhanez2017design`,
`lewis2026invisible`, `stark2024animation`, `kurian2025once`, `wu2026ainimation`; in ptanim
`hayesroth2006puppetry` (abstract), `sun2026between` (full), `govind2026illusion` (abstract). The map still
lacks the Wizard-of-Oz line, where a hidden human operates a system that users take to be autonomous, which is
puppetry by method if not by name, and robot-theatre work. Q11 is the novelty check: has anyone applied
stop-motion craft to human–AI interaction, conversational agents, LLMs or robots? The plan allows only the
sentence "I found no work that … in [sources, dates]", so the queries come in three phrasings: title, method
and result. Near neighbours count: frame-by-frame or straight-ahead animation as a model of token-by-token
generation; replacement animation as a model of regeneration; Wizard of Oz described as puppetry. The rival
answer, stated plainly: the transfer has been made already, under another name (Disney principles, puppetry,
Wizard of Oz), and stop motion adds nothing those did not.

**Queries:**
- `stop-motion animation human-AI interaction`
- `stop motion large language model conversational agent`
- `stop-motion animation principles applied to robot behavior design`
- `animator frame by frame posing applied to chatbot or agent design`
- `users perceived agent as animated character stop-motion study results`
- `straight ahead versus pose to pose animation token-by-token generation`
- `replacement animation regeneration language model responses`
- `Wizard of Oz method puppetry hidden operator` (rival)
- `animation principles applied to robots user study evaluation` (rival)
- `puppetry principles conversational agents social robots` (rival)

Phrasings: bullets 1–2 are title phrasings, 3–4 method phrasings, 5 a result phrasing, 6–7 near neighbours.

**Anchors.**
- Nearest stop-motion record found today: Al-Badry & Sandoval 2019, "Possibilities in robot stop-motion", HRI [R: 10.1109/hri.2019.8673129]. Its abstract (fetched from OpenAlex today) is about using robots to make stop-motion films, drawing on interviews with expert animators; it runs the reverse direction from Q11 and does not apply stop-motion craft to interaction with AI. Brückner 2023, "Artistic exploration of stop-motion animation in virtual reality", IEEE VRW [R: 10.1109/vrw58643.2023.00009] (OpenAlex record), a VR tool, also not Q11.
- Metaphors for LLMs: So, Cheng & Murthy 2026, "Beyond anthropomorphism: A spectrum of interface metaphors for LLMs", CHI EA [R: 10.1145/3772363.3798591] (abstract read 5 Dec; nearest on the H4 search).
- Reverse direction (AI used to animate): Tseng, Cheng & Nichols 2024, "Keyframer: Empowering animation design using large language models", arXiv [R: 10.48550/arxiv.2402.06071]. Curtis et al. 2022, "Toward believable acting for autonomous animated characters", MIG [R: 10.1145/3561975.3562941].
- Animation into robots, with user tests: Hoffman & Ju 2014, "Designing robots with movement in mind", *Journal of Human-Robot Interaction* [R: 10.5898/jhri.3.1.hoffman]; Knight 2011, "Eight lessons learned about non-verbal interactions through robot theater", LNCS [R: 10.1007/978-3-642-25504-5_5]; van Breemen, "Animation engine for believable interactive user-interface robots", IROS 2004 [R: 10.1109/iros.2004.1389845; the Crossref record carries no year field, the year is from the conference title]. The title "Bringing robots to life: Applying principles of animation to robots" [unconfirmed: no record matched].
- Wizard of Oz (hidden operator): Kelley 1984, "An iterative design methodology for user-friendly natural language office information applications", *ACM TOIS* [R: 10.1145/357417.357420]; Dahlbäck, Jönsson & Ahrenberg 1993, "Wizard of Oz studies — why and how", *Knowledge-Based Systems* [R: 10.1016/0950-7051(93)90017-n]; Riek 2012, "Wizard of Oz studies in HRI: A systematic review and new reporting guidelines", *JHRI* [R: 10.5898/jhri.1.1.riek]. Kory-Westlund & Breazeal 2016 (F35) is the link to Q8.
- Gap searches run today (OpenAlex, 2026-12-05, top 3 by relevance read by title; preliminary, not the documented search): "stop-motion human-robot interaction" (Al-Badry & Sandoval 2019 only); "stop motion animation large language model" (none on LLMs); "stop-motion conversational agent" (none on stop motion); "straight ahead animation token generation" (none); "frame-by-frame animation language model generation" (animation-generation systems only); "replacement animation" (face-replacement and VR systems only). The 5 Dec H4 run (Consensus, 29; OpenAlex, seven phrase pairs) found none either. S2 runs the ten bullets in four sources plus the animation journals and logs counts each way.

**Target.** 6 new. Priority: (1) Al-Badry & Sandoval 2019 as the nearest stop-motion record (metadata or abstract card, so the gap sentence can name it); (2) Dahlbäck et al. 1993 and Riek 2012 for Wizard of Oz as hidden-operator puppetry; (3) Hoffman & Ju 2014 for animation-into-robots with user evaluation; (4) So, Cheng & Murthy 2026 upgraded from abstract; (5) Knight 2011. Depth upgrades of `hayesroth2006puppetry` and `govind2026illusion` (ptanim, abstract) count toward the target.

**Pointers.** dxda (full_text): `bates1994role`, `ribeiro2012illusion`, `pinhanez2017design`, `lewis2026invisible`, `stark2024animation`, `takayama2011expressing`, `schulz2019animation`, `kurian2025once`, `wu2026ainimation`, `siskind2024would`, `dragan2014analysis`; dxda `lasseter1987principles` (full_text), `thomas1981illusion` (metadata). ptanim: `hayesroth2006puppetry` (abstract), `sun2026between` (full_text), `govind2026illusion` (abstract), `lasseter1987principles` (abstract), `purves2014stopmotion` (abstract), `magee2023structured` (full_text). dxdanimator: `lasseter1987principles` (partial), `chang1993animation` (partial), `thomas1981illusion` (partial).

## Totals

Targets: F34 7, F35 6, F36 6; 19 across the three. Anchors marked [R] today: F34 27, F35 21, F36 11 (each named work
counted once, under the facet where it is listed; Kory-Westlund et al. 2019 has a title match but its content is
unconfirmed). Still unconfirmed: F34
none, though no study testing the 30-second fade was found; F35 three (Chalmers & MacColl 2003; the year of
Weizenbaum's *Computer power and human reason*; whether Kory-Westlund et al. 2019 reports the teleoperator
manipulation); F36 one (van Breemen's "Bringing robots to life" title). Year to fix: Clark & Fischer
(Crossref issued 2022; ptanim key 2023). API failures: Open Library timed out once and returned HTTP 500 once
on the Tillis query (a third query matched); Crossref and OpenAlex returned no errors. Topic searches run here
were OpenAlex top-3 only; S2 runs every **Queries:** bullet.
