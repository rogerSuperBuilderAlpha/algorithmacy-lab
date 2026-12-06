# dxd_animation facets, run 7, part A (F23, F24, F25)

> **[Drafted by Claude (Opus 5.5, research subagent), 2026-12-04, run `dxda-lib-2026-12e`, stage S1.]**
> Same format and marks as `FACETS.md` and `FACETS_3_A.md`. S2 searches from this file
> (`python3 -I tools/search.py F23 --from FACETS_7_A.md`). **[R: id]** means a Crossref, OpenAlex, arXiv or
> Open Library record matched author, title and year today (2026-12-04); **[unconfirmed]** means no record
> matched. Every pointer key was checked against `registry.tsv` today. Nothing below comes from memory:
> where I remembered a work, I searched for it and list it only when a record came back. OpenAlex
> returned HTTP 429 for most of the session, so the topic searches for 2023–2026 work (LLM streaming
> pace, signal detection of AI advice, order effects in LLM answers) were not run here and are left to S2
> through the **Queries:** bullets. Claims are those of `tools/build_index.py` (r23, p0, c2, c3, c4, m1,
> m3, m5, m6, p2, p4, p5). Statements about what a rival account would make the paper concede are my
> reading and are marked so.

## Where the claims sit

| Facet | Claims | Paper sections (PAPER_v3) | New (target) |
|---|---|---|---|
| F23 Dynamic and generated text as display | r23, p0, c4, m1, p5 | §1 (definition of animation), §3.1–3.4, §5.2 Perception, §6 P0 and P5, §7.4 | 6–8 |
| F24 Rival accounts | c3, m5, m6, p2, p4 | §1 (dark patterns, nudging), §2, §5.2 Perception and Cognition, §6 P2 and P4, §7.1 (third), §7.5 (last sentence) | 6–8 |
| F25 Human factors foundations | m1, m3, p4, p5, c2 | §1 ("the user is a human being"), §5.2 (the three HF constructs), Table 1, §6 P4 and P5, §7.1, §7.4 (sensitivity and bias) | 6–8 |

## F23 Dynamic and generated text as display: RSVP, scrolling, kinetic type, token pacing, segmenting, order (r23, p0, c4, m1, p5)

**Establish.** R23 holds that on-screen text is an image and that display, order and content are the
animation; P0 predicts that, with information held constant, these three change detection and choice and
not only ratings. The paper's evidence for display is one reading study (Schotter et al. 2014), two
eye-tracking studies of chatbot layouts (Park & Lee 2024; Cho & Lim 2026) and rating studies of manner
(Bhat 2025; Tan et al. 2026). The facet needs five things. First, the reading literature on display-paced
text (RSVP, scrolling, timed presentation), read for what happens to comprehension and regressions when
the display rather than the reader sets the pace; the 2016 review by Rayner and colleagues is the
summary source and also answers the speed-reading applications that Schotter et al. were written
against. Second, the animation-versus-static literature in learning (Tversky et al. 2002; Berney &
Bétrancourt 2016) and the segmenting principle (Spanjers et al. 2012), which is the nearest tested form
of "breaks at decision units" in §7.4. Third, event segmentation during reading itself (Zacks, Speer &
Reynolds 2009), held only as a Spaces note, so the claim in §3.4 that the event is the unit "whichever
reading one takes" rests on a card. Fourth, order and position effects in ranked lists, search results
and sponsored placement, as evidence that order is a frame choice that changes choice and not only
attention (Cho & Lim measured first look, not choice). Fifth, change and edit blindness in dynamic
displays beyond Smith & Henderson 2008, which P4b leans on. Any 2023–2026 study that varied the token
rate of a streamed LLM reply and measured comprehension, error detection or choice would bear on P0
directly; the two such records already found sit in the Spaces library as notes, not cards.

**Queries:**
- `rapid serial visual presentation reading comprehension regressions`
- `dynamically displayed text scrolling reading comprehension`
- `kinetic typography comprehension reading`
- `streaming LLM response token rate user comprehension`
- `animation versus static graphics meta-analysis learning`
- `segmentation principle learning from animations pausing`
- `position bias search results ranking click choice`
- `change blindness dynamic scenes film edits detection`

**Anchors.**
- Rayner, Schotter, Masson, Potter & Treiman 2016, "So much to read, so little time: How do we read, and can speed reading help?", *Psychological Science in the Public Interest* [R: 10.1177/1529100615623267]. The review of RSVP and speed-reading apps; first priority.
- Masson 1983, "Conceptual processing of text during skimming and rapid sequential reading", *Memory & Cognition* [R: 10.3758/bf03196973].
- Kang & Muter 1989, "Reading dynamically displayed text", *Behaviour & Information Technology* [R: 10.1080/01449298908914536].
- Potter's RSVP chapter in *New Methods in Reading Comprehension Research* [unconfirmed as 1984: the only Crossref record, 10.4324/9780429505379-5, is dated 2018, a reissue]. S2 lists it only if the year can be fixed.
- Ford, Forlizzi & Ishizaki 1997, "Kinetic typography: Issues in time-based presentation of text", CHI EA [R: 10.1145/1120212.1120387]. Lee, Jun, Forlizzi & Hudson 2006, "Using kinetic typography to convey emotion in text-based interpersonal communication", DIS [R: 10.1145/1142405.1142414]. Lee, Forlizzi & Hudson 2002, "The kinetic typography engine", UIST [R: 10.1145/571985.571997]. Read for whether motion of text was ever tested against comprehension rather than tone (my reading of what P5 needs).
- Tversky, Morrison & Bétrancourt 2002, "Animation: Can it facilitate?", *IJHCS* [R: 10.1006/ijhc.2002.1017]. Berney & Bétrancourt 2016, "Does animation enhance learning? A meta-analysis", *Computers & Education* [R: 10.1016/j.compedu.2016.06.005].
- Spanjers, van Gog, Wouters & van Merriënboer 2012, "Explaining the segmentation effect in learning from animations: The role of pausing and temporal cueing", *Computers & Education* [R: 10.1016/j.compedu.2011.12.024]. Also Spanjers, Wouters, van Gog & van Merriënboer 2011, "An expertise reversal effect of segmentation in learning from animated worked-out examples", *Computers in Human Behavior* [R: 10.1016/j.chb.2010.05.011], which bounds the segmenting effect by expertise. Mayer & Chandler 2001, "When learning is just a click away", *Journal of Educational Psychology* [R: 10.1037/0022-0663.93.2.390], the learner-paced segment, which bears on H5 (reader-paced breaks).
- Zacks, Speer & Reynolds 2009, "Segmentation in reading and film comprehension", *JEP: General* [R: 10.1037/a0015305]. Upgrade from the Spaces note `zacks2009` to a card here.
- Huff, Papenmeier & Zacks 2012, "Visual target detection is impaired at event boundaries", *Visual Cognition* [R: 10.1080/13506285.2012.705359]. The brief's "Huff et al. 2012" is most likely this paper (my reading); it cuts against P4b if detection falls at boundaries. Huff, Meitz & Papenmeier 2014, "Changes in situation models modulate processes of event perception in audiovisual narratives", *JEP: LMC* [R: 10.1037/a0036780].
- Simons & Rensink 2005, "Change blindness: Past, present, and future", *Trends in Cognitive Sciences* [R: 10.1016/j.tics.2004.11.006]. Levin & Simons 1997, "Failure to detect changes to attended objects in motion pictures", *Psychonomic Bulletin & Review* [R: 10.3758/bf03214339]. Rensink 2002, "Change detection", *Annual Review of Psychology* [R: 10.1146/annurev.psych.53.100901.135125].
- Order and position: Pan, Hembrooke, Joachims, Lorigo et al. 2007, "In Google we trust: Users' decisions on rank, position, and relevance", *JCMC* [R: 10.1111/j.1083-6101.2007.00351.x]; Craswell, Zoeter, Taylor & Ramsey 2008, "An experimental comparison of click position-bias models", WSDM [R: 10.1145/1341531.1341545]; Ursu 2018, "The power of rankings", *Marketing Science* [R: 10.1287/mksc.2017.1072], which uses random assignment of rank and measures purchase; Epstein & Robertson 2015, "The search engine manipulation effect (SEME)", *PNAS* [R: 10.1073/pnas.1419828112]; Agarwal, Hosanagar & Smith 2011, "Location, location, location", *JMR* [R: 10.1509/jmr.08.0468]. Joachims et al. 2005, "Accurately interpreting clickthrough data as implicit feedback", SIGIR [R: 10.1145/1076034.1076063]. Murdock 1962, "The serial position effect of free recall", *JEP* [R: 10.1037/h0045106], for order effects in a presented sequence.
- LLM streaming: Zhu, Wang, Xie, Ma et al. 2026, "Just-in-time tokens: Adaptive token pacing for cognitive-friendly LLM streaming", CHI EA [R: 10.1145/3772363.3798936] — Spaces note `hzhu2026`, card here. Liu, Chung, Wu, Lai et al. 2024, "Andes: Defining and enhancing quality-of-experience in LLM-based text streaming services", arXiv [R: arXiv 2404.16283] — Spaces note `andes2024`; a systems paper whose reading-speed premise needs checking. Xiao & Yang 2025, "Streaming, fast and slow: Cognitive load-aware streaming for efficient LLM serving", UIST [R: 10.1145/3746059.3747721] — Spaces note `xiaoyang2025`.

**Target.** 6–8 new. The priority order is: (1) Rayner et al. 2016 and one primary display-paced study
(Kang & Muter 1989 or Masson 1983); (2) Zacks, Speer & Reynolds 2009 upgraded to a card; (3) Berney &
Bétrancourt 2016 and Spanjers et al. 2012; (4) one order study that measures choice, not clicks alone
(Ursu 2018 or Epstein & Robertson 2015); (5) Huff, Papenmeier & Zacks 2012 as the boundary-detection
counter-case for P4b; (6) one LLM token-pacing study that measures a user outcome (Zhu et al. 2026 if it
does; S2 to look for others). Kinetic typography is lower priority unless a study measured comprehension.

**Pointers.** dxda (full_text, checked today): `schotter2014dont`, `zacks2007event`, `smith2008edit`,
`riggs2016development`, `harrison2011kineticons`, `gonzalez1996does`, `bhat2025dynamic`, `tan2026impact`,
`park2024effect`, `cho2026how`. spaces:
`zacks2009`, `hzhu2026`, `andes2024`, `xiaoyang2025` (notes, no depth recorded). dxdfound:
`lee2023learning` (learning traps and change blindness, full text).

## F24 Rival accounts: dark patterns, mandated disclosure, common agency, algorithmic management, folk theories (c3, m5, m6, p2, p4)

**Establish.** Each rival either already explains what algorithmacy and DXD claim or shows that a
remedy the paper proposes has failed elsewhere. The facet asks, for each, what it explains and what the
paper would have to concede. Five rivals. (1) *Dark patterns and online manipulation*: an interface that
steers against the user's interest is already named and catalogued; the paper must say what "the
operator sets the frames for reasons of its own" adds beyond a dark pattern (my reading: the moving rule
and the bound counterpart). (2) *Mandated disclosure and conflict-of-interest disclosure*: the P2a label
is a disclosure, and Ben-Shahar & Schneider argue mandated disclosure fails; Cain, Loewenstein & Moore
found that disclosing a conflict can make advisers more biased and advisees no better protected. That
is the strongest rival to the perception move (my reading). (3) *Common agency in economics*: one agent
serving several principals, and commission-paid advice, already model the triad of buyer, seller and
intermediary with diverging interests; the paper must concede that the structure is modelled and claim
only what it asks of the person (my reading, consistent with PAPER §2's "What algorithmacy adds"). (4)
*Algorithmic management and algorithmic competencies*: Jarrahi & Sutherland already name "algorithmic
competencies" for workers; the paper must show how its three competencies differ, or credit them. (5)
*Folk theories and algorithmic literacy*: §7.5 says the in-principle claim is "contested by research on
algorithmic literacy and awareness"; the facet needs the scales (already carded here) and the folk-theory
studies that show people do adapt by theorizing, which is close to intuitive governance tracking (my
reading).

**Queries:**
- `dark patterns online manipulation consumer experiment`
- `failure of mandated disclosure consumer`
- `disclosing conflicts of interest advice perverse effects`
- `common agency multiple principals intermediary`
- `commissions kickbacks financial advice consumer protection`
- `algorithmic competencies gig workers algorithmic management`
- `folk theories of algorithms users adaptation`
- `algorithmic awareness literacy measurement scale`

**Anchors.**
- Mathur, Acar, Friedman, Lucherini et al. 2019, "Dark patterns at scale", *PACM HCI* [R: 10.1145/3359183] — pointer: `mathur2019dark` (dxdfound, full_text). Gray, Kou, Battles, Hoggatt & Toombs 2018, "The dark (patterns) side of UX design", CHI [R: 10.1145/3173574.3174108] — pointer: `gray2018dark` (dxdfound, full_text). Luguri & Strahilevitz 2021, "Shining a light on dark patterns", *Journal of Legal Analysis* [R: 10.1093/jla/laaa006] — held abstract only (research `luguristrahilevitz2021`); card here, as the experiment that measured dark patterns' effect on consumer choice. Susser, Roessler & Nissenbaum 2019, "Technology, autonomy, and manipulation", *Internet Policy Review* [R: 10.14763/2019.2.1410]; research holds the SSRN version `susser2019` (abstract only).
- Ben-Shahar & Schneider 2014, *More Than You Wanted to Know: The Failure of Mandated Disclosure*, Princeton [R: 10.23943/princeton/9780691161709.001.0001] — the 2011 article is pointer: `benshahar2011failure` (dxdfound, full_text); the book is not held.
- Cain, Loewenstein & Moore 2005, "The dirt on coming clean: Perverse effects of disclosing conflicts of interest", *Journal of Legal Studies* [R: 10.1086/426699]. Loewenstein, Cain & Sah 2011, "The limits of transparency: Pitfalls and potential of disclosing conflicts of interest", *AER* [R: 10.1257/aer.101.3.423]. Neither held; both bear on P2a.
- Bernheim & Whinston 1986, "Common agency", *Econometrica* [R: 10.2307/1912844] — held abstract only (research `bernheimwhinston1986`); card here. Bernheim & Whinston 1986, "Menu auctions, resource allocation, and economic influence", *QJE* [R: 10.2307/1884639].
- Inderst & Ottaviani 2012, "How (not) to pay for advice: A framework for consumer financial protection", *Journal of Financial Economics* [R: 10.1016/j.jfineco.2012.01.006]. Inderst & Ottaviani 2012, "Competition through commissions and kickbacks", *AER* [R: 10.1257/aer.102.2.780]. Not held. The advice-for-commission model is the nearest economic form of the retailer paying the agent (my reading).
- Kellogg, Valentine & Christin 2020, "Algorithms at work", *Academy of Management Annals* [R: 10.5465/annals.2018.0174] — pointer: `kellogg2020algorithms` (monograph and dxdfound, full_text). Rahman 2021, "The invisible cage", *ASQ* [R: 10.1177/00018392211010118] — pointer: `rahman2021invisible` (monograph, full_text). Jarrahi & Sutherland 2019, "Algorithmic management and algorithmic competencies: Understanding and appropriating algorithms in gig work", iConference, LNCS [R: 10.1007/978-3-030-15742-5_55] — pointer: `jarrahi2019algorithmic` (monograph, full_text).
- Folk theories: Eslami, Karahalios, Sandvig, Vaccaro et al. 2016, "First I 'like' it, then I hide it", CHI [R: 10.1145/2858036.2858494] — pointer: `eslami2016first` (monograph, full_text). Rader & Gray 2015, "Understanding user beliefs about algorithmic curation in the Facebook news feed", CHI [R: 10.1145/2702123.2702174] — pointer: `rader2015understanding` (monograph, full_text). DeVito, Gergle & Birnholtz 2017, "'Algorithms ruin everything'", CHI [R: 10.1145/3025453.3025659] — pointer: `devito2017algorithms` (monograph, full_text). Siles, Segura-Castillo, Solís & Sancho 2020, "Folk theories of algorithmic recommendations on Spotify", *Big Data & Society* [R: 10.1177/2053951720923377] — pointer: `siles2020folk` (monograph, full_text). Bucher 2017, "The algorithmic imaginary", *Information, Communication & Society* [R: 10.1080/1369118x.2016.1154086] — held abstract only (`bucher2017algorithmic`, monograph and coordsov); card here.
- Literacy and awareness: Hargittai, Gruber, Djukaric, Fuchs et al. 2020, "Black box measures? How to study people's algorithm skills", *ICS* [R: 10.1080/1369118x.2020.1713846] — held abstract only (`hargittai2020black`, monograph); card here. Oeldorf-Hirsch & Neubaum 2023, "What do we know about algorithmic literacy?", *New Media & Society* [R: 10.1177/14614448231182662] — pointer: `oeldorfhirsch2023what` (dxdfound, full_text). Carded here already: `dogruel2021development` [R: 10.1080/19312458.2021.1968361], `zarouali2021recommended` [R: 10.1016/j.tele.2021.101607], `cotter2022practical` [R: 10.1177/14614448221081802], `devito2021adaptive` [R: 10.1145/3476080].

**Target.** 6–8 new. The priority order is: (1) Cain, Loewenstein & Moore 2005 and Loewenstein, Cain &
Sah 2011, as the rival to P2a; (2) Bernheim & Whinston 1986 ("Common agency") upgraded to a card, and
Inderst & Ottaviani 2012 (JFE); (3) Luguri & Strahilevitz 2021 upgraded to a card; (4) Ben-Shahar &
Schneider 2014 (book) if a chapter can be read, else the held 2011 article stays the pointer; (5) Bucher
2017 and Hargittai et al. 2020 upgraded, for §7.5's literacy dispute. Each card must record what the
rival explains and what it leaves to the paper; S3 cards that line by reading, not from this plan.

**Pointers.** dxdfound: `mathur2019dark`, `gray2018dark`, `benshahar2011failure`,
`kellogg2020algorithms`, `oeldorfhirsch2023what`. monograph: `rahman2021invisible`,
`jarrahi2019algorithmic`, `eslami2016first`, `rader2015understanding`, `devito2017algorithms`,
`devito2018how`, `siles2020folk`, `cotter2019playing`. research: `mathur2019`, `susser2019` (abstract
only), `narayanan2020` (abstract only). dxda (carded, uncited): `dogruel2021development`,
`zarouali2021recommended`, `cotter2022practical`, `devito2021adaptive`, `siles2019mutual` (abstract).

## F25 Human factors foundations: mode awareness, trust, situation awareness, attention, signal detection, Norman's gulfs (m1, m3, p4, p5, c2)

**Establish.** Table 1 rests each move on an HF construct (change detection, the out-of-the-loop
problem, mode awareness), and P5 and §7.4 score supervision as signal-detection sensitivity and bias.
The paper cites the constructs through later sources (Mumaw et al. 2001; Endsley 2017; Parasuraman &
Manzey 2010) and not through the papers that define them. The facet needs the defining papers so that
each construct is attributed at source and its scope is checked: Sarter & Woods 1995 for mode awareness
(held elsewhere abstract only); Endsley 1995 for situation awareness and Endsley & Kiris 1995 for the
out-of-the-loop problem (held elsewhere abstract only); Lee & See 2004 for calibrated trust, which P4c
and P5c measure; Wickens's multiple resource theory (TIES 2002) and SEEV for why a moving display draws
the eye; Norman 1986 for the gulfs of execution and evaluation, which the action and perception moves
restate (my reading), held here at metadata depth only. Signal detection theory needs a source for the
measures (Green & Swets 1966; Stanislaw & Todorov 1999) and one for its use with a human monitoring an
automated aid (Sorkin & Woods 1985), plus recent work treating oversight of AI output as detection.
The facet should also look for any HF paper on a person supervising an aid that serves a third party,
which would bear on c3 inside HF itself.

**Queries:**
- `mode awareness mode error automation supervisory control`
- `trust in automation appropriate reliance calibration`
- `situation awareness theory dynamic systems`
- `out-of-the-loop performance problem automation`
- `multiple resource theory attention performance prediction`
- `SEEV model attention allocation salience effort expectancy value`
- `signal detection theory human monitor automated aid`
- `signal detection human oversight AI output error detection`

**Anchors.**
- Sarter & Woods 1995, "How in the world did we ever get into that mode? Mode error and awareness in supervisory control", *Human Factors* [R: 10.1518/001872095779049516] — held abstract only (designeth `sarterwoods1995`); card here.
- Lee & See 2004, "Trust in automation: Designing for appropriate reliance", *Human Factors* [R: 10.1518/hfes.46.1.50.30392] — pointer: `lee2004trust` (dxdfound, full_text) and `leesee2004` (designeth, full_text). S0 listed it as not held; the registry shows it held.
- Endsley 1995, "Toward a theory of situation awareness in dynamic systems", *Human Factors* [R: 10.1518/001872095779049543]. Not held. Endsley & Kiris 1995, "The out-of-the-loop performance problem and level of control in automation", *Human Factors* [R: 10.1518/001872095779064555] — held abstract only (designeth `endsleykiris1995`); card here, since Table 1 names the construct.
- Wickens 2002, "Multiple resources and performance prediction", *TIES* [R: 10.1080/14639220210123806]. Wickens 2008, "Multiple resources and mental workload", *Human Factors* [R: 10.1518/001872008x288394]. SEEV: Wickens, Goh, Helleberg, Horrey & Talleur 2003, "Attentional models of multitask pilot performance using advanced display technology", *Human Factors* [R: 10.1518/hfes.45.3.360.27250].
- Parasuraman, Sheridan & Wickens 2000, "A model for types and levels of human interaction with automation", *IEEE SMC-A* [R: 10.1109/3468.844354] — pointer: `parasuraman2000types` (dxdfound, full_text). Parasuraman & Riley 1997, "Humans and automation: Use, misuse, disuse, abuse", *Human Factors* [R: 10.1518/001872097778543886] — held abstract only (`parasuraman1997humans`, monograph); optional card. Bainbridge 1983, "Ironies of automation", *Automatica* [R: 10.1016/0005-1098(83)90046-8] — pointer: `bainbridge1983ironies` (dxdfound, full_text).
- Norman 1986, "Cognitive engineering", in *User Centered System Design* [R: 10.1201/9780367807320-3; also 10.1201/b15703-3] — `norman1986cognitive` carded here at metadata depth; upgrade. Hutchins, Hollan & Norman 1985, "Direct manipulation interfaces", *HCI* [R: 10.1207/s15327051hci0104_2] — pointer: `hutchins1985direct` (dxdfound, full_text).
- Green & Swets 1966, *Signal Detection Theory and Psychophysics* [R: OL5268329W]. Stanislaw & Todorov 1999, "Calculation of signal detection theory measures", *Behavior Research Methods, Instruments, & Computers* [R: 10.3758/bf03207704].
- Sorkin & Woods 1985, "Systems with human monitors: A signal detection analysis", *Human–Computer Interaction* [R: 10.1207/s15327051hci0101_2]. Not held; first priority for SDT. Bartlett & McCarley 2017, "Benchmarking aided decision making in a signal detection task", *Human Factors* [R: 10.1177/0018720817700258]; dxda holds the related `bartlett2018no` (full_text). Langer, Baum & Schlicker 2024, "Effective human oversight of AI-based systems: A signal detection perspective on the detection of inaccurate and unfair outputs", *Minds and Machines* [R: 10.1007/s11023-024-09701-0] — pointer: `langer2024effective` (dxdfound, full_text).
- Automation bias and reliance: Mosier, Skitka, Heers & Burdick 1998, "Automation bias: Decision making and performance in high-tech cockpits", *International Journal of Aviation Psychology* [R: 10.1207/s15327108ijap0801_3] — held abstract only (designeth `mosier1998`). Dzindolet, Peterson, Pomranky, Pierce et al. 2003, "The role of trust in automation reliance", *IJHCS* [R: 10.1016/s1071-5819(03)00038-7] — held abstract only (designeth `dzindolet2003`). Hoff & Bashir 2015, "Trust in automation: Integrating empirical evidence on factors that influence trust", *Human Factors* [R: 10.1177/0018720814547570; Crossref dates the online record 2014].
- Vicente & Rasmussen 1992, "Ecological interface design: Theoretical foundations", *IEEE SMC* [R: 10.1109/21.156574] — pointer: `vicente1992ecological` (dxdfound, full_text).
- Not confirmed today, so not an anchor: a "Sarter, Woods & Billings 1997, Automation surprises" handbook chapter [unconfirmed: Crossref returned only Sarter & Woods 1997 in *Human Factors*, 10.1518/001872097778667997, a different paper].

**Target.** 6–8 new. The priority order is: (1) Sarter & Woods 1995 and Endsley & Kiris 1995, the
defining sources for two of Table 1's three constructs; (2) Sorkin & Woods 1985 and Stanislaw & Todorov
1999 for the SDT scoring in P5 and §7.4; (3) Endsley 1995; (4) Wickens 2002 (TIES) and the SEEV paper
(Wickens et al. 2003); (5) Norman 1986 upgraded from metadata; (6) one 2023–2026 paper that scores human
detection of LLM errors as sensitivity and bias, if S2 finds one beyond `langer2024effective` and
`pak2024polite`. Lee & See 2004 and Parasuraman, Sheridan & Wickens 2000 stay pointers.

**Pointers.** dxdfound: `lee2004trust`, `parasuraman2000types`, `parasuraman2010complacency`,
`bainbridge1983ironies`, `vicente1992ecological`, `hutchins1985direct`, `langer2024effective`,
`smith1995situation`, `onnasch2014human`, `metzger2001role`, `simkute2024ironies`. designeth: `leesee2004`,
`parasuraman2000`, `skitka1999`. dxda: `endsley2017from`, `bartlett2018no`, `riggs2016development`,
`stanton2006distributed`, `bo2025to`, `mumaw2001analysis`, `pak2024polite` (Pak et al., cited as 2025),
`norman1986cognitive` (metadata; upgrade).

## Totals

Targets: 6–8 new per facet, 18–24 across the three. Anchors marked [unconfirmed] today: Potter's RSVP
chapter as a 1984 work (record dated 2018); a Sarter, Woods & Billings "Automation surprises" chapter.
Topic searches not run because OpenAlex returned HTTP 429: LLM token-pacing user studies beyond the three
Spaces notes, signal-detection studies of AI advice beyond `langer2024effective`, and order effects in
LLM-generated recommendations. S2 runs them from the **Queries:** bullets.
