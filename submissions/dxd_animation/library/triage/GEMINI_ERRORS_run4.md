> [Written by an Opus 5.5 subagent, 2026-12-03, after run-4 S8; copied into the repo by the lead. About 25 flagged loci were hand-checked by that agent; the lead has not re-read the rows. Research notes, not paper prose.]

# Where Gemini Deep Research was wrong about its run-4 leads (2026-12-03)

Scope: the 60 run-4 leads that have a card (DECISIONS.md, "Run 4, Gemini intake"). The six without a card are skipped:
`anonymous2026evaluating`, `avilamunoz2021communicative`, `gielniak2011generating`, `hogarth2003deciding`,
`kahneman2009conditions`, `ostinelli2024unintended`. Q10 is out of scope. Its page numbers came from unauthorised copies
and are used nowhere here.

Method. Six comparison agents, ten leads each, read Gemini's table row (one line per lead in `gemini_report.txt`, "R"
below) and the narrative lines that mention the lead. They compared these with the card's front matter, What it argues,
Caution, Verification, Hand-check and Loci. They checked each disputed number or quotation in the text layer,
`pdfs/<key>/<key>.ro.txt` ("TL"). I then hand-checked the following against the text layers (all confirmed):

- Kosch TL 604–608
- Mao TL 553–556 and 648–661
- Röthlingshöfer TL 702–706
- Kellij TL 776–781 (p-values recomputed with scipy: F(2,603) = 3.14 gives p = .044; F(2,336) = 1.06 gives .348;
  ηp² for F(2,327) = 17.85 is .098)
- Iqbal TL 61 and 516
- Bansal: "silent", "staged" and "rollout" occur 0 times
- Sharma TL 129–135
- Cotter TL 283 and 658
- Bates OCR 394–395
- Zarouali: 2.902 and .939 occur 0 times; Sotero TL 390
- Shah TL 293
- Guo TL 1233
- Harteis TL 61
- Navajas Fernández TL 655–661
- Dissanayake TL 903
- Jakesch 2023 TL 14
- Liu 2023 TL 26
- Luo: "legitima" occurs 0 times
- Kaur Nagpal: "ambigu" occurs 0 times
- R5, R110, R126, R128 and R135 in the report

Everything else in the table rests on an agent's reading of the card and the text layer, and I have not re-read it.
"(my reading)" marks a judgement, not a fact in a source. GEMINI_TRIAGE.md's "What not to take" list (read depth for
Bansal, Jakesch PNAS, Harrison and Zarouali; unnamed items; the Schilke, Purcell, Shah and Kosch records) is marked
"known" and not argued again.

## Tally

Leads are counted once per class. Most leads carry more than one class, so the counts sum to more than 60.

| Class | Leads |
|---|---|
| Overstated or reversed finding | 51 |
| Wrong bearing (the card says the work does not bear on the claim Gemini assigned) | 40 |
| Wrong record (author, year, venue, DOI, title, access) | 32 (about 12 of them already known) |
| Wrong or unsupported number | 19 |
| Read depth or version misstated | 16 (4 already known) |
| Quotation not in the source | 0 invented; 2 altered (Liu 2023: "74%" for "74.5%"; Bates: ellipsis dropped) |
| Fine (no substantive difference) | 3 (`jakesch2023cowriting`, `hancock2020ai`, `grella2026signal`) |

Gemini invented no quotation outright: every other quotation it gives is in the source. Several of its page or section
locators are wrong, though (Amershi, Harteis, Popowski, Wen, Jakesch 2019, Liu 2022).

## Additions to GEMINI_TRIAGE.md, "What not to take from the report"

These patterns are new; items 1–5 there already cover the rest.

6. **Bearings run toward support.** In 40 of 60 leads the card's role or claims differ from Gemini's "Supports". The
   most common case is a contrast or method source tagged as support for P2, P3, P4, P6, P7 or c1.
7. **Authors' hypotheses, speculation or cited work reported as findings.** Examples:
   - Holland's "unless more explicit cues …"
   - Schilke's H4 "role ambiguity"
   - Bogunovich's "disruption", which cites others
   - Sharma 2023's folk theories, which come from its reference [134]
   - Colusso 2017's card decks, from Related Work
   - Bates' "operationalized", when Bates says the team did not apply those techniques enough
8. **A mechanism from one paper is spread onto others.** Schilke's untested "agency ambiguity" or "legitimacy" appears
   for Luo (R5) and Kaur Nagpal (R96). The word does not occur in either text layer.
9. **Numbers taken from abstracts or summaries rather than the results**, including the paper's own misprints:
   - Kellij's p = .072 (recomputes to .044)
   - Zhu's 18.5% (Fig. 6 maximum is 16.6)
   - Schelble's 0.692 (Fig. 4 gives .226)
   - Kosch's N of 369 and 100 (analysed: 255 and 75)
   - Mumaw's "30–62%" spliced from two data sets
10. **Only one study of several is reported.** Navajas Fernández gives Study 1 only, Kosch erases Experiment I, Purcell
    is called "null" when Study 2 was significant, and Dissanayake is described as an interview study when the core is
    a controlled N = 36 experiment.
11. **Access marked "paywalled" when the version of record is CC BY**: DeVito, Zarouali, Sotero, Wen (and Sharma, read
    from ResearchGate).
12. **Card defect found in passing, not a Gemini error.** The Hand-check of `mao2026how` makes three statements its own
    body contradicts:
    - "a rationale display raised anthropomorphism and benevolence-type trust"
    - "political-post"
    - "Cite against P5's competence clause"

    The body says the post is on COVID-19 vaccines and that Mao "may not be cited … as evidence that persona raises or
    does not raise attributed competence". Reported here only, as the cards are final. Roger to decide.

## Table, one row per lead

Classes: REC wrong record; NUM wrong or unsupported number; QUO quotation not in the source; OVR overstated or reversed
finding; BRG wrong bearing; DEP read depth or version misstated; FINE.

| key | Q | Gemini's claim (report line) | What the card shows (card section; TL where checked) | Class |
|---|---|---|---|---|
| zhu2025automated | Q1 | "20,250 runs"; Qwen-7B out-of-wholesale "almost 18.5%"; Figs on "p. 4"; agents harm "real principals"; supports P3 and P6 (R18) | No total run count is printed; 18.5% is in the text but Fig. 6 maximum is 16.6; Figs are on pp. 5–6; simulation, no people; "Not p6" (Caution; Hand-check) | NUM, OVR, BRG |
| hamman2010self | Q1 | Delegation "diffuses responsibility", principals judge outcomes "fairer" (R11); supports P6 (R19) | Agents felt responsible (0.71); principals rated their own decisions fairer while recipients rated their treatment less fair (Table 7); P6 tag removed, m6 premise only (What it argues; Hand-check) | OVR, BRG |
| wheeler2026what | Q1 | Participants "frequently favor bounded autonomy … final authority" (R11); supports P3 and P6 (R20) | Explicit-authority code is 8.8% of answers; binding and advisory scenarios are never separated; "may not be cited as evidence for P6" (Caution; uses) | OVR, BRG |
| schelble2026human | Q1 | JCEDM 0(0) 1–25; "ANOVA tables omitted", N omitted; experience paths β = 0.692 (R21); merely collaborating with an AI "reduces felt responsibility" (R11) | Issue 20(3) 306–330; SEM, not ANOVA; N = 42; Fig. 4 gives .226 for that path; the contrast is AI against a human advisor, not against no advisor (Caution) | REC, DEP, NUM, OVR |
| baker2013data | Q1 | Procedure A "raised error risk"; informal procedures fail "without explicit mutual concurrence" (R11, R22); supports P3 and P6 | Observed compliance errors were lowest under A (24 against B 82, C 68); the concurrence procedure was never tested; no AI and no counterpart; "never as evidence for P6 or m6" (Caution; Hand-check) | OVR, BRG |
| lee2018understanding | Q1 | Mechanical tasks "equally fair and trustworthy"; bears against P6, on decisions "affecting counterparts" (R11, R23) | 5(1) missing; "NS" with no equivalence test; manager deciding about its own worker, rated by observers; "may not be cited as evidence for P6" (Caution) | REC, OVR, BRG |
| kellij2025judging | Q2 | "(n.d., ≥2025)", OSF URL only; trust "marginal", p = .072; ηp² = .08; p = .386 (R47); "complete statistical null" in a "high-precision" experiment (R38) | PsyArXiv 2025, 10.31234/osf.io/dyxam_v1; printed p values do not follow from F: .044, .348, ηp² .098 (Caution; TL 779–780; recomputed); univariate trust p = .026; language confound (Caution) | REC, NUM, OVR |
| roethlingshoefer2026whats | Q2 | Response times "~2.2 s vs ~3.6 s"; voice "did not improve calibration" (R48); "high-precision" (R38) | 2.7 vs 6.0 s raw, 2.6 vs 4.7 s modelled (TL 704–706); no option scored correct, so calibration cannot be measured; N = 81, interaction CI [0.34, 38.99] (Caution) | NUM, OVR |
| olszewski2024designing | Q2 | Framing treated as a cue on the decision (R38); persona lowered reliance (R49) | Framing is an equivalent rewording of one number, not decision craft; effect only in the 360 who passed both checks, null in the full 750 (Caution; uses) | OVR |
| mao2026how | Q2 | Explanation effects −.089, −.147, −.103, −.033 (R50); "character craft shifts warmth/benevolence impressions without raising perceived competence" (R40) | Signs positive: "positive (β = .147, p = .021)" (TL 555); only .018 is negative (TL 652–661); anthropomorphism never manipulated; paths associational; card forbids citing it for persona effects on competence (Caution) | NUM, OVR, BRG |
| kosch2022placebo | Q2 | TOCHI with no volume or DOI (known); "Exp. I & II" both show the AI belief effect; N = 369 and 100; supports P5 (R52, R40) | 29(6), 10.1145/3529225; Exp. I physiology (AI) arm null, p = .086 and .673 (TL 606–608); analysed 255 and 75; a parallel to P5, not a test (What it argues; Caution) | REC, NUM, OVR, BRG |
| ma2025effect | Q2 | Unnamed, invented title (known); effects "fully mediated by empathy & trust"; persona against intelligence (R53) | Ma, Khynevych, Hao & Wang 2025; abstract's β values not in the results; Table 5 total effect −0.31; trust null F = 0.30; both factors are avatar looks (Caution; uses) | REC, OVR, BRG |
| yan2026anthropomorphic | Q2 | Venue "PubMed Central", no author (known); competence drop "across N = 1,128" (R54); "lowered perceived competence under uniqueness threat" (R40) | Yan 2026, Front. Psychol. 17:1896807; competence fell only in Study 4 and rose in Studies 2 and 3a; the threat interaction is on intention (What it argues; Caution) | REC, OVR |
| dragan2015effects | Q3 | "Version of record"; supports P4 (R77); "anticipatory … motion reliably accelerates" (R67) | Authors' copy; role contrast, "cannot test P4"; the paper does not call the motion anticipation; F(2,51) pools trials (front matter; Caution) | DEP, OVR, BRG |
| mumaw2001analysis | Q3 | "Proceedings"; "silent-change blindness"; cues "fail 30%–62%" (R78, R5) | Presented paper, pages unknown; "may NOT be cited for a cued-versus-silent comparison"; 30–60% is the larger NASA set, 62% is this paper's 10 s fixation maximum; fixation is not detection (Caution) | REC, NUM, BRG |
| bjorklund2006mode | Q3 | No DOI; "motion-base B737NG"; ignoring 40% of FMA cues "caused no negative safety or flight-path effect"; 4% of call-outs; against P4 (R79) | 10.1207/s15327108ijap1603_2; "Boeing 737NG displays"; abstract claim with no flight-path analysis; Results give 3.07%; role is support for the P4(a) premise (Caution; uses) | REC, NUM, OVR, BRG |
| bartlett2018no | Q3 | Re-skinning a cue rarely helps "without altering timing" (R80); "visual cue formats" | Timing held constant and never varied; the cues were text (What it argues; Caution) | OVR, BRG |
| bogunovich2011effects | Q3 | "pp. 1–4", no DOI; users "suffer disruption" (R81) | pp. 3123–3126, 10.1145/1978942.1979404; no switching outcome measured; Gemini's quotation is the authors' summary of others' work, citing [5, 4, 7, 1] (Caution; locus 4) | REC, OVR |
| iqbal2008effects | Q3 | Venue unconfirmed; "55.5% recall with <0.5% false-positive"; deferral "reduced frustration and reaction time"; coarser breakpoints cost less (R82) | CHI '08, 10.1145/1357054.1357070; 55.5% (TL 61) and <0.5% (TL 516) are separate figures; in-use precision 64%; frustration in one domain, reaction time p = .056; Coarse did not beat Immediate (What it argues; uses) | REC, NUM, OVR |
| bansal2019updates | Q3 | Metadata only (known); "silent" updates; motivates "staged rollouts" (R83, R67) | Full text open; whether workers were told is "not stated"; "silent", "staged" and "rollout" occur 0 times in TL; no statistics (Caution) | REC, DEP, OVR |
| holland2025influence | Q3 | Unnamed, invented title, venue PMC; self-confidence flat "unless explicit cues challenged" it; a direct test of confidence tracking (R84) | Holland & Neyedli 2025, Proc. HFES 69(1); the cue sentence is the authors' speculation in the Discussion (locus 18); no cue condition; supports the silent arm of P4 only; trust null omitted (Caution; uses) | REC, OVR, BRG |
| luo2019frontiers | Q4 | "Author PDF"; disclosure "timing and framing" govern reactions (R106); "backfires via legitimacy erosion" (R5) | INFORMS version of record; framing not tested (locus 20); timing difference only in the full sample; mechanism is perceived knowledge and empathy; "legitima" occurs 0 times in TL (Caution) | DEP, OVR |
| schilke2025transparency | Q4 | NSF manuscript (known); "agency ambiguity worse than autonomous AI"; supports P2's attribution focus (R107); θ across "13 experiments" (R96) | OBHDP 188; "role ambiguity" is H4's rationale, never measured; mediator is legitimacy (Study 6); no attribution measure; meta-analysis pools 12 studies (TL 1429) (Caution; uses) | REC, NUM, OVR, BRG |
| vasconcelos2023explanations | Q4 | No DOI; salient-cue result listed with the confirmatory ones (R109); explanations "inflate false trust" (R96) | 10.1145/3579605; Study 3 exploratory, n = 15; the written explanation did no better than none and did not inflate reliance (locus 14; Caution) | REC, OVR |
| liu2023evaluating | Q4 | Quotes "only 74% of citations support their associated sentence" (R110) | "only 74.5% of citations support their associated sentence" (TL 26; locus 2) | QUO, NUM |
| jakesch2023cowriting | Q4 | Opinionated suggestions shift writing and views unnoticed; bears on P2 (R111) | Matches (N = 1,506; attitude d = 0.22 and 0.19 are small); pages 1–15 missing (trivial) | FINE |
| kaurnagpal2026human | Q4 | Unnamed, venue "ResearchGate" (known); accountability disclosure in Study 1; human-supervised AI "lowest credibility"; favours staged process visibility (R112); "due to agency ambiguity" (R96) | Kaur Nagpal & Cotte 2026, P&M 43(9); disclosure in Study 2 (N = 296); in Study 2 hybrid beat AI-only (d = 0.57); process disclosure matched human-written, which cuts against P2; "ambigu" occurs 0 times in TL (Caution; uses) | REC, OVR, BRG |
| he2025plan | Q5 | Task 4 plan editing lowered CTp "as plausible plans masked flaws" (R135, R126) | Task 4's LLM plan was correct, so editing made a correct plan worse; plausibility is the authors' account of tasks 1–3; no scrutiny measure (What it argues; Caution). "Art. 414" UNVERIFIED | OVR |
| hancock2020ai | Q5 | Agenda paper; disclaimers may not help (R136) | Matches; the paper calls disclosure's effect "empirically uncertain" (locus 17); locator should be p. 96 | FINE |
| jakesch2019ai | Q5 | "mere suspicion … slashes perceived trustworthiness by 16.6 points" (R128); suspicion "collapses counterparty trust" (R137) | 16.6 compares self-rated "definitely human" with "definitely AI" profiles inside the primed group; treatment × profile effects are about 3–5 points; no commitments or counterparty (Caution) | OVR, BRG |
| jakesch2023human | Q5 | Metadata only (known); "N > 4,600"; supports P3 "offer or profile" (R138); detection in "personal emails" (R128) | N = 4,600 (TL 14); P3 removed by the verifier, no intent or offers; the emails are Liu 2022, where detection was not tested (What it argues; Hand-check) | DEP, NUM, OVR, BRG |
| mieczkowski2021ai | Q5 | URL only; "intent distortion" (P3) (R139); "shifts sender tone" (R128) | 10.1145/3449091; intent not measured; the sender's own words were unchanged (H2b null); the attraction effect did not survive Bonferroni (uses; locus 13) | REC, OVR, BRG |
| liu2022will | Q5 | "Liu, Y., et al.", no DOI; context "moderates recipient interpretation"; supports P3 (R140) | Four authors, 10.1145/3491102.3517731; all emails human-written (Wizard of Oz); interaction p = .118, not significant; "neither supports nor contradicts P3" (Caution) | REC, OVR, BRG |
| purcell2025writing | Q5 | Invented title, venue PMC (known); "Null" on behavioural trust (R141, R128); bears against P3 | iScience 28(12) 114092; Study 2 points sent favoured unaided messages, p = .023; contrast for row 1, "not for P3(b)" (Caution; Hand-check) | REC, OVR, BRG |
| navajasfernandez2026through | Q5 | "arXiv preprint", no authors; weak mediation "null"; N given only as df; bears on intent reading (R142) | CHI '26, 10.1145/3772318.3790845; Study 2 retouch β = −0.02, p = .005; avatar β = −0.08, p < .001 (TL 655–661); N = 2,000; outcome is veracity, not intent (What it argues; Caution) | REC, NUM, OVR, BRG |
| dissanayake2026looks | Q5 | Invented title (known); "Full text (partial — Sec. 3.2)"; qualitative interview study; involvement "frequently degenerates" into rubber-stamping (R143, R126) | "Looks Fine to Me"; the core is a controlled within-subject experiment, N = 36: 43 of 71 silent defects unresolved, 34 of 43 failed tasks rated confidence 4–5; interviews are formative (What it argues) | REC, DEP, OVR, BRG |
| amershi2019guidelines | Q6 | Quotation at "p. 5"; "auditing is weaker than generative design" (R162) | The quotation is a participant comment on p. 9; nobody designs anything; the comparison is untested (uses) | OVR |
| colusso2017translational | Q6 | "N = 22 (+ 4 member-check)"; "card decks fail"; "directly challenges" any theory changing designs (R163, R155) | 22 = 18 + 4; card decks are cited work (TL 178–186); no design output measured; designers asked for principles, P7's comparison arm (Caution) | NUM, OVR, BRG |
| colusso2019translational | Q6 | Findings "stall … rarely bubble back"; "specifies why" (R164) | An unevaluated model built from interviews (N = 43) (Caution) | OVR |
| gray2023scaffolding | Q6 | Frameworks "fail … unless indexed by intentions"; "directly supports" organising by competency intentions (R165) | No outcome measured; intentions as a filter were "either confusing or otherwise not salient" (locus 9), a caution for coined labels (Caution; uses) | OVR, BRG |
| avilamunoz2023principles | Q6 | Analyses iOS, Material and "Windows Phone" guidelines; "Narrows / Challenges P7" (R166) | iOS and three versions of Material only; the list-of-principles arm P7 expects to lose; keeps Disney principles for avatars and agents (locus 5; uses) | OVR, BRG |
| chilana2015user | Q6 | Unnamed (known); "Full text read (partial — excerpts)"; 80% of code as a result; bears on "ergonomics principles" (R167) | Chilana, Ko & Wobbrock, CHI '15 pp. 1749–1758; 80% is the founders' own figure with no method; not about designers' use of a theory (Caution) | REC, DEP, OVR, BRG |
| grella2026signal | Q7 | 12 states incl. "Input Complete" (R188) | State is "COMPLETE"; otherwise matches (What it argues) | FINE |
| bates1994role | Q7 | Bates "directly translates" and "operationalized" exaggeration, anticipation, staging; "exaggeration [2×–3× for sadness]"; anchors "the entire" tradition (R192, R180) | The team "did not use … exaggeration, anticipation, or staging nearly to the extent necessary" (locus 19); "tri-pled and then doubled again" and the mope was still unseen (OCR 394–395); Lasseter 1987 and Chang 1993 earlier (Verification); quotation drops an ellipsis | QUO, NUM, OVR, BRG |
| harrison2011kineticons | Q7 | "Harrison, C., et al.", title "Kineticons"; metadata only (known) (R193) | Five authors, full subtitle, CHI '11 pp. 1999–2008; N = 200 raters; bearing matches | REC, DEP |
| hogarth2015two | Q8 | Row is mostly the 2005 chapter; 2015 DOI "unverified" (R315); 2015 paper "supports design cure" for silent drift, with "timely" feedback (R209, R217) | DOI 10.1177/0963721415591878; "timely" and "silent" absent from the 2015 TL; rule change only as "a likely Case E"; correction is hard (loci 11–13); "may not be cited" for a cue making change detectable (Caution) | REC, DEP, OVR, BRG |
| devito2021adaptive | Q8 | "Paywalled"; users "persist with theories conflicting with algorithm behavior" (R218); supports | CC BY 4.0, N = 25; the "persist" point is footnote 151 = arXiv 2601.18966, not DeVito; her remedy (structural understanding) runs against §2.4 (m3) | DEP, OVR, BRG |
| cotter2022practical | Q8 | "Author manuscript"; "+ 2 interviews"; "algorithmic gossip" as her finding; collective "rather than … intuition" (R219, R209) | SAGE version of record, 26(4) 2024; n = 20 interviews (TL 283; TL 658: two of them in 2021); gossip is Bishop's concept, cited once; Cotter is the card's source for calling algorithm knowledge "intuitive" (m3) | REC, NUM, OVR, BRG |
| sharma2023it | Q8 | Workers "form folk theories individually and collectively" under "silent platform rule changes"; supports row 3 (R220); "gossip" (R209) | The sentence summarises Sharma et al. [134], *Romancing the Algorithm* (TL 129–135); one anecdote on change; off-target for Q8; CC BY with N = 15 (Caution; locus 25) | DEP, OVR, BRG |
| dogruel2021development | Q8 | Supports competency measurement; a "strong starting point" (R221, R209) | Numbers match; role is contrast: stable declarative knowledge, not algorithmacy (m3, "Terminology") | BRG |
| zarouali2021recommended | Q8 | Abstract only, "Paywalled" (known); Turkish CFA χ²/df 2.902, CFI .95, GFI .939, α .90; supports (R222) | CC BY, N = 2,106; 2.902 is Sotero's report of a Turkish replication (Sotero TL 390); 2.902 and .939 absent from Zarouali's TL; GFI .939 and α .74–.81 UNVERIFIED anywhere; role is contrast (uses) | REC, DEP, NUM, BRG |
| sotero2026development | Q8 | "Paywalled", N and CFA paywalled; supports; practical use maps to decision-making (R223) | CC BY, N = 1,564 in the abstract; CFI 0.991; self-report with no behavioural measure; role is contrast (uses; Hand-check) | REC, DEP, BRG |
| harteis2013intuitive | Q8 | Intuition is "tacit rule application"; a "gap between phenomenology and empirical reliability"; Klein (2003) sepsis nurses; partial read (R224) | "without following a certain rule or routine" (TL 61); Reber's gap is with "scientific understanding"; the sepsis study is Crandall & Getchell-Reiter 1993; full read; no algorithms (m3) | REC, DEP, OVR, BRG |
| popowski2026people | Q8 | Invented title (known); "if and only if" all three criteria hold; users "persistently maintain" wrong models (R225, R209) | Popowski et al., PACM HCI 10(2); preregistered N = 1,250, 85% vs 54%; directional test, not necessity and sufficiency; one 20-minute session on a static rule (Caution) | REC, OVR |
| trippas2024re | Q9 | Partial read; users with "fixed goals" (R237) | Counts match; information needs, not goals; evolving need coded in 57 of 70 sessions, the narrow support for c1, omitted (Caution) | DEP, OVR |
| shen2016asymmetric | Q9 | Preferences "persisted"; "early agent framing creates sticky path dependence" (R245, R237) | Five-minute filler gap; Exp. 2 raw shares 45% vs 44%; no agent; "may not be cited … for durable persistence" (Caution) | DEP, OVR, BRG |
| shah2025using | Q9 | MSR-TR, "SIGIR 2024" (known); "multi-turn" conversations; "richer hierarchical" categories; turn-shift tables; elicitation, critique, refinement stages (R246, R237) | TWeb 19(3) 2025; "one or more turns" (TL 293); single-level taxonomy adopted; nothing tracks intent change; the stages come from VOGUE; role is contrast (Caution) | REC, NUM, OVR, BRG |
| yang2026realworldshop | Q9 | Invented title (known); degradation "when purchase constraints evolve turn by turn"; supports c1 (R247, R237) | Numbers match; the users are all LLMs; the goal is pre-formed and hidden; no intent-shift slice reported; role is contrast (Caution) | REC, OVR, BRG |
| guo2025vogue | Q9 | Invented title, arXiv (known); "4-stage" taxonomy; satisfaction >4.5 "when Assistants achieved better preference modeling"; MLLMs worse than random on undiscussed items (R248) | UMAP '26; 5 stages; "most scores exceeded 4.5", no link statistic; "Both Gemini models" only (TL 1233), and items never split by discussed status; goals assigned (Caution) | REC, NUM, OVR, BRG |
| wen2026made | Q9 | Invented title, "Paywalled" (known); preserves participant uncertainty as a result; supports P2 staging, "illusion of agency" (R249) | "I Made the Choice, Did I?", CC BY; that is the probe's design goal; N = 14 + 30, 15 of 30 hit the target, no control; "gives P2 no evidence"; agency nulls are not equivalence; the key bearing is c3 (Caution) | REC, OVR, BRG |

## The five errors that matter most for the paper

1. **Q1 credits P6 with support that no study gives** (R9, R11, R18–R23). Gemini tags Zhu, Hamman, Wheeler and Baker
   "Supports P6" (three of them also P3) and Lee as against or narrowing P6. Every card says the source cannot bear on
   P6: none has an advisory arm set against a binding arm, and Zhu has no people. Gemini's own R9 concedes that no such
   study exists. Used as given, the draft would claim evidence for its binding-counterpart proposition that the library
   records as untested.

2. **Mao 2026 is read as proof of the paper's thesis** (R40, R50). Gemini flips the sign of four explanation effects.
   Benevolence is "positive (β = .147, p = .021)" and does not survive correction (TL 555–556). Gemini also turns an
   association measured under a fixed persona into "character craft shifts warmth/benevolence impressions without
   raising perceived competence", which is P5 itself. The card forbids that citation (Caution). The card's own Hand-check
   also contradicts its body (item 12 above).

3. **The P5 counter-evidence is overstated** (R38, R40, R47, R48, R52):
   - Gemini makes Kellij and Röthlingshöfer "complete nulls" from "high-precision" experiments. It copies Kellij's
     printed p = .072, which recomputes to .044 (with a univariate p = .026). It gives Röthlingshöfer response times
     (2.2 vs 3.6 s) that are not in the paper, and a "calibration" null the design cannot measure.
   - Gemini erases Kosch's Experiment I null (TL 606–608) and cites N values the analysis did not use.

   Used as given, the draft would answer P5's critics, or concede to them, on numbers a reviewer can refute.

4. **P2: a paper that cuts against P2 is cited for it, and a mechanism is spread across papers** (R5, R96, R107, R112).
   - Kaur Nagpal is tagged for "staged process visibility". Per the card it is contrast: disclosing the process, close
     to explaining the model, matched a human-written report.
   - Schilke measures no attribution, and its "role ambiguity" is an untested hypothesis. Gemini nonetheless reports it
     as a finding and pins "legitimacy erosion" and "agency ambiguity" on Luo and Kaur Nagpal. Neither word occurs in
     their text layers.

5. **The row 3 "intuitive" support rests on misattributed or reversed sources** (R209, R217–R222):
   - Sharma 2023's folk-theory sentence is its summary of Sharma et al. [134] (TL 129–135).
   - Cotter is set against intuition, but she is the source for calling algorithm knowledge "intuitive". Her sample is
     20 interviews, not 2.
   - Hogarth, Lejarraga & Soyer 2015 is made to support a "design cure" for silent drift it never discusses.
   - Zarouali and Sotero, both contrast scales, are offered as "strong starting points". Zarouali carries fit indices
     from another study.

   Used as given, the row would be cited to the wrong papers, and one of them would be cited for the reverse of what it
   says.

Next most consequential: the P4 timing evidence (Iqbal's "<0.5%" spliced onto another evaluation, and Coarse not
beating Immediate; Bogunovich's "disruption" cited from others; Mumaw's spliced "30–62%" and the cued-versus-silent
framing the card forbids). Also Dissanayake reduced to interviews, losing its N = 36 result, the library's strongest
fail condition for P3's commit step.

## Not checked

- He et al. "Art. 414": not in crossref.json or the text layer.
- Zarouali "GFI .939, subscale α .74–.81": found in neither Zarouali's nor Sotero's text.
- Yan and Holland PMC ids: not fetched.
- Gemini's secondary sources (footnotes 84 and 92, the acordo.net copy of Bates): not read.
- Mao Table 1 signs: read from the text layer's minus marker, not the page image.
- The 2005 Hogarth chapter: no card, not judged.
