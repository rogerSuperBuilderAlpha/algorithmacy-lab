# Adjudication of run 2026-12v (stage J)

*Agent-written by the adjudicator (Claude, Opus 5.5), 5 Dec 2026. None of it is the author's, and nothing here is
manuscript text: no sentence below is offered for the paper, and each ruling describes a change without wording it.
Inputs: `synthesis/CONFLICTS_FOR_LEAD.md` (C1–C40), `synthesis/DELTA.md`, the cards in `cards/`, `verify/LIBRARY_L.md`
(L1–L5), `audit/A1.md` and `audit/A2.md`, `reasoning/G1_ARGUMENT_MAP.md` and `reasoning/G2_OBJECTIONS_NOVELTY.md`,
`manuscript/DRAFT_v9.md` (frozen, read only, cited by line L), `manuscript/OUTLINE_v9.md` (cited by l.), and rows
K1–K11 of `manuscript/reviews/2026-12-v/LEAD_CHECKS.md` (nothing else in that folder was opened). Format follows
`run_2026_12r/synthesis/ADJUDICATION.md`.*

*"Reopened" means I opened the saved source this session and found the quoted words. PDFs were searched in a
`pdftotext` extraction and HTML in a tag-stripped copy; page numbers are the card's or the audit's unless I say I
derived them. "On the card" means I rely on the card's verified reading without reopening. K, L, A1/A2 and G rows are
cited as their authors' readings. Two Crossref records were fetched (10.1162/daed.a.971; 10.1017/bpp.2017.10) and one
checked (10.1484/J.VIATOR.2.301476). Scratch extractions sit in the session scratchpad. I edited no file but this one
and ran no git command. Nothing here comes from model memory.*

*Rulings are on the **challenge** to the draft line (the side that contests it). **UPHELD**: the challenge holds; the
change described goes into DRAFT_v10 as a fact fix (or, where the line is the lead's §5/§6 skeleton, as a direct
correction). **NARROWED**: part of the challenge holds; what survives is stated. **OVERTURNED**: the challenge fails;
the line stands. **AUTHOR'S CALL**: a decision of argument, structure or wording that evidence cannot settle; options
and costs are listed at the end. Fact fixes on Roger's text are flagged and made only as marked edits; his sentences
are not rewritten. Skeleton notes (Slots 5.1–5.4, 6.0, R1–R5, the [NEEDS] search note) are the lead's and may be
corrected directly.*

**Totals: 40 conflicts. UPHELD 17; NARROWED 8; OVERTURNED 2; AUTHOR'S CALL 13.** Fact fixes for DRAFT_v10: 21 (9 in
the author's text, 12 in the lead's skeleton and notes). Author's calls: 15 (some group several conflicts).

## Findings beyond the synthesis

1. **Directive 93/13 puts a burden of proof on the trader only for one claim.** Reopened `eu1993unfair`
   (`dir93_13.html`), Art. 3(2): "Where any seller or supplier claims that a standard term has been individually
   negotiated, the burden of proof in this respect shall be incumbent on him." Art. 5 sets the plain-language duty
   with no proof rule. So the proof rule Loos reports for plain language (L716–717) is not in the Directive's text and,
   per R-1 and my own search, not in *Kásler* or *Van Hove* ("burden" 0 hits, "prove" 0 hits in each). It rests on a
   CJEU case not yet identified (C12).
2. **Tallberg already reports a comparison by industrial stake.** Reopened `tallberg2024ai`, abstract (p. 218): the
   business/non-business differences "are more pronounced in countries with stronger commercial AI sectors"; restated
   on p. 220. This is the jurisdiction comparison RF §4 proposed as a separating test (C6), run on consultation
   preferences, not on what voices give. It favours the interest rival at that level.
3. **PIPL also shifts the burden for damages.** Reopened the lead's PIPL file (sha256 prefix 23eeb747cb57b852), art. 69:
   the handler is liable for damage "不能证明自己没有过错的" (if it cannot prove it was not at fault). My reading of the
   Chinese; not in K5. It adds to the C3 fact fix: China's statute gives a remedy, not only a right.
4. **The Sticht card overstates refereed status.** The card's Critical notes call it a "Peer-reviewed journal
   article"; the journal page (`landing.html`, reopened) files it under "Section Perspectives". Status not established
   (C16).
5. **C37's claim about G1 does not hold.** CONFLICTS says G1 §5 quotes Budzyń's figures. G1 has no "Budz", "28.4" or
   "22.4" (grep). The figures sit in G2 l. 41 and RW.md l. 31.
6. **Bastani's own results are stronger than the abstract's "largely mitigated".** Reopened `full.txt`: GPT Tutor's
   exam performance "was statistically indistinguishable from that of the control arm, and the point estimate was
   smaller by an order of magnitude (−0.004)". So "removed the harm" is not false on the results, but the authors'
   summary is "largely mitigated", and the card follows the summary. Any use should cite the result with its number,
   not the facet's paraphrase.

## Summary table

| C# | Ruling | Evidence (locator) | Change described | Kind |
|---|---|---|---|---|
| C1 F3–F7 or F3–F8 | AUTHOR'S CALL | Table 2 L642 (F8b "Made by" Microsoft); L649; L693; A2 R204; G1 §3 | One rule for "repeated", stated once and applied to L28–29, L114–116, L649–650, L693, L978–980 | Author's call 1 |
| C2 F1 at the decision | AUTHOR'S CALL | L268–276; L631; L826–827; A1 R071 | Split F1a or cut the agent-as-registrar paragraph | Author's call 2 |
| C3 "only law" / "enforceable" | UPHELD | K5 PIPL arts. 24(3), 50(2), 70 (reopened); K7 and AI Act art. 86(1), 86(3) (reopened); GDPR art. 22(3) (reopened) | L79 "only European Union law" is false; L80's art. 86 cite overstates; L610's art. 22(3) needs its scope. The single statement is the author's | Fact fixes F1–F3; author's call 3 |
| C4 five goods | AUTHOR'S CALL | OUTLINE l. 5–7; L26–27, L76–81, L155–159, Table 1, L608–610, §7.2 | Keep or drop control/record/recourse; restate finding and §7.2 accordingly | Author's call 4 |
| C5 fifteen or fourteen | AUTHOR'S CALL | A1 R002; A2 R180; K9; Crossref 10.1162/daed.a.971 (fetched) | Restore a Hassabis row or say fourteen; the reference entry is needed either way | Fact fix F9; author's call 5 |
| C6 frame as cause | AUTHOR'S CALL | Eynon pp. 147, 150 (reopened); Tallberg p. 218 (reopened; finding 2); Keep abstract (reopened); Pi p. 11 (card); L115–116 | Narrow §5 to legitimation, run a separating test, or keep the cause and answer rivals | Author's call 6 |
| C7 Street's model and early cases | NARROWED | Street p. 77 (A2 R195); Eynon p. 147 (reopened); UNESCO and UNDP 1976 p. 121 (L313) | Slot 5.1 claims the model for the twentieth-century campaigns only, not for 1543, the Stationers, the Bhats, the Requerimiento | Skeleton fix (folds into S8) |
| C8 "neither party wrote" | UPHELD | L436–437, L784–785 (P17); Riedl "analogous to specification" (reopened; p. 2191 per card) | Slot 5.3: the deployer writes the envelope; the system decides within it, unread by the person | Skeleton fix S9 |
| C9 Bainbridge p. 775 | UPHELD | K1; reopened p. 775 ("The second irony…", "arbitrary collection of tasks", "more rather than less skilled"), p. 777 | Slot R1 cites p. 775 as the problem R1 must avoid and p. 777 as the design rule | Skeleton fix S1 |
| C10 R1 and deskilling | NARROWED | Bastani abstract and results (reopened; finding 6); Goddard RR 1.26, Koppel, Berberian (cards); Budzyń (do not use, C37) | R1 survives for work the person need not keep; where she must keep it, the design must be regulated (R2) | Author's call 7 |
| C11 Saenger | NARROWED | L2 (Saenger 1989 pp. 949–950 on page images); Crossref *Viator* 13 (1982): 367–414 (checked); card OCR of Saenger's note reads "Viator 13 1983" | Slot R1's lead note: Saenger 1989 read; *Viator* year 1982 per Crossref; OUTLINE l. 112's 1997 book unread | Skeleton fix S2 |
| C12 Loos; benchmark reader | NARROWED | *Kásler* and *Van Hove* (reopened: "average consumer, who is reasonably well informed…"; *Van Hove* para. 48 "cannot be required"); finding 1; Luzak p. 320 (card) | Loos's proof rule marked UNVERIFIED until its CJEU case is read; the slot title vs the benchmark reader is the author's | Skeleton fix S4; author's call 8 |
| C13 plain-language count | NARROWED | Bowen et al. 1986 (reopened: 28 states insurance; 7 states consumer contracts; 15 pending); Arbel abstract "nearly 800" (A2 R213) | No peer-reviewed current count; OUTLINE's "over seven hundred" carries Blasie [LR] only | Outline fix S12 |
| C14 Persson | UPHELD | K8; Crossref abstract (fetched): "even rules that mandate 'easy-to-understand' formats…" | Slot R2 "easy-to-read" → the abstract's "'easy-to-understand'" | Skeleton fix S3 |
| C15 R3's object | NARROWED | Sticht p. 27 "essentially arbitrary", p. 33 (reopened); Markus r = .04, Rho 0.31 (card); Huang d = 0.814 (card); RM §4 | Direct measures beat proxies; no in-situ instrument exists; L372–373 not falsified (education and task training are not AI credentials) | Author's call 9 |
| C16 Sticht status | UPHELD | Reopened `sticht.pdf` pp. 19–34; `landing.html` "Section Perspectives" (finding 4) | Slot R3 "(abstract)" → read in full; refereed status not established | Skeleton fix S6 |
| C17 Darcovich | OVERTURNED | L5 (lead, publisher abstract page); A2 R215 BLOCKED superseded | Quotation stands; add the interested-source mark (Statistics Canada) | Skeleton fix S5 |
| C18 Belland RER | UPHELD | Reopened RER text: definition words 0 hits; ḡ = 0.46; fading in 16.5% of 333 outcomes; "no difference in effect sizes … with fading, adding … or no fading"; L4 Wood et al. p. 90 | Cite the book [BOOK] for the definition, the RER for the effect only; fading is the author's | Skeleton fix S7; author's call 10 |
| C19 R4 against F6 | AUTHOR'S CALL | K11; Kerssens p. 70 "soft power technique of professional certification" (reopened); Duus-Otterström p. 1067 (reopened); Helberger 2022 p. 196 "one could argue" (reopened) | Give R4 a ground other than profit and a condition that separates it from F6 | Author's call 11 |
| C20 Helberger 2022 | UPHELD | Reopened p. 196: "More generally, one could argue that the act of creating digital dependencies…" | Card governs; RP.md, G2, G1 wording superseded; no DRAFT_v9 line uses Helberger 2022 | Stage correction |
| C21 R5 "teach" | AUTHOR'S CALL | K6; Busch p. 1381 and next sentences (reopened); Köbis pp. 132–133 (reopened); Jachimowicz, Spitzer (cards) | Slot R5 must not present Busch as support for teaching; recast or name whom R5 serves | Skeleton fix S10; author's call 12 |
| C22 Weitzenboeck | OVERTURNED | Card (abstract only; Bearing "none established"); Riedl p. 2191 (reopened, human agents); Đurović "legally mandated" (reopened) | Held L789–791 is a proposed rule, not a claim about present law; no source contests it. G2 l. 136 superseded | Stage correction |
| C23 Busch's route | UPHELD | Reopened n. 5: "This Article chooses a different perspective" | Any line grouping Busch with agency law is superseded | Stage correction |
| C24 Korea | NARROWED | A2 R188; reopened KLRI arts. 34(1)2, 40(1)2, 40(3), 43(1)3 | "no remedy … fines do not reach the duty" (L614–615) is true only of art. 3(2) and of her own remedies | Fact fix F4; author's call 13 |
| C25 F4a | AUTHOR'S CALL | L368 against L636; A2 R190 | Move present cells to "in part" or define "oversold" for untested pledges | Author's call 14 |
| C26 "every control" | UPHELD | A2 R193; reopened Microsoft Product Terms, Acceptable Use Policy: "may result in suspension of the Online Service" | L658, L663, L984 overstate: the supplier keeps a stop | Fact fix F8 |
| C27 F8c | AUTHOR'S CALL | L563–564 against L643; Livingstone pp. 1, 13 (reopened: young people "tended to blame themselves"; "individual-responsibility model") | Redefine F8c or empty the in-part cells | Author's call 15 (with C28) |
| C28 F7 class/tier | AUTHOR'S CALL | L29, L486, L979; G1 §2 | One term; a second-condition paragraph | Author's call 15 |
| C29 F2 and the AI-ethics remedy | AUTHOR'S CALL | L303 against L650; Bastani (finding 6) | Follows the rule in call 1 | Author's call 1 |
| C30 Gädeke | UPHELD | K4; A1 R057; reopened pp. 200, 214 | L221–225's inference reverses the source | Fact fix F6 |
| C31 Microsoft Standard | UPHELD | A1 R048; reopened 2026 report: "This year, we re-engineered our Responsible AI Standard"; "distinguish developer and deployer responsibilities" | L202–203 must say the 2022 text is the last published in full and has been replaced | Fact fix F5 |
| C32 §7.2 and Conclusion | AUTHOR'S CALL | L959–962, L972, L991; G1 §6.6–6.8 | Follows call 4; L972 and L991 refer to work §6 does not do | Author's call 4 |
| C33 duties vs remedies | AUTHOR'S CALL | L29–30, L698; Kaptein p. 153, Ferretti §1 (G2-opened) | Which remedies are firm duties and which public | Author's call 4 |
| C34 prior work; which Nama | NARROWED | Reopened `nama2026from/landing.txt` (the L96–97 quotation is there); `nama2026agentic` arXiv text ("incurred by the organizations that deploy agents but paid by the users"); L89–90 already cite Kamperman and Graff; A1 R032 | Panel's "wrong Nama" overturned; what survives: Nama 2026a uncited, a/b labels if both enter, the [NEEDS] search note overstated | Notes fix S11; author's call 15b |
| C35 Fernandes | UPHELD | Card (arXiv v2; CHB version unread) | Card governs; not in DRAFT_v9 | Stage correction |
| C36 Martinez, Becker | UPHELD | Cards (preprint / manuscript) | No quotation until versions of record are read | Stage correction |
| C37 Budzyń | UPHELD | Card: "DO NOT USE ANY FIGURE BELOW until the correction notice (10(11) e12) is read" | No figure anywhere; G2 l. 41 and RW l. 31 superseded (finding 5) | Stage correction |
| C38 Kirsch and Lennon | UPHELD | Card (R-2: pp. 9, 11; "ETS authors"); RM erratum l. 79 | Settled; RM l. 17 superseded | Stage correction |
| C39 Tallberg | UPHELD | Reopened p. 227: stringency "the unweighted mean of the responses to questions F39–44"; items p. 226 (card) | No item-level claim until the appendix is read (LIB-2) | Stage correction |
| C40 Keep and Mayhew; Pi | UPHELD | Reopened Keep abstract ("to act as a substitute for other social and economic measures"); Pi card (competence not measured) | Cards govern; RF wording superseded | Stage correction |

## Rulings in full

### A. The spine

**C1. F3–F7 or F3–F8. AUTHOR'S CALL.** Table 2 gives F8b a "Made by" voice (Microsoft, L642), so L649's "F3 to F7"
disagrees with the table under any rule that counts "Made by" at the failure level. L693 says "F3–F8 do". A2 R204
shows the complication: if in-part cells count, F1a (two in-part voices, L631) recurs; if they do not, F8a and F8c
drop. No rule is stated (OUTLINE l. 81). Evidence cannot choose the rule. Whatever the author chooses, L28–29,
L114–116, L649–650, L693 and L978–980 must then agree; that consistency is required, not optional. C29 (whether the
AI-ethics remedy, not a voice, can "repeat" F2, L303) is the same decision.

**C2. Does F1 recur at the decision? AUTHOR'S CALL.** L275–276 already places the gate "between the person and a
decision about her", and L826–827 says the brake shares with the reading test "power with no standard the person can
see, no record she holds and no review she can seek". L115–116 and L650 say the gate does not repeat. The two can
both be true only if F1a is split (no gate on the tool; a gate in part at the decision). A1 R071 narrows the evidence
for the decision-side gate: Microsoft roadmap 570434 lets the maker require approval, inline "in the channel where the
agent is deployed"; who approves is not stated. Options in call 2.

**C3. "Only law" and "enforceable". UPHELD (facts); the single statement is AUTHOR'S CALL.**
Reopened the lead's PIPL file: art. 24(3) gives an explanation right and a right to refuse a decision made solely by
automated means, for decisions with a major effect on her rights; art. 50(2) lets her sue if the handler refuses her
request; art. 70 lets the procuratorate and designated organisations sue where many people are harmed (K5, lead's
renderings). China is a voice (Table 1, L598). So L79's "only European Union law gives" a record or enforceable remedy
is false as written. Reopened AI Act art. 86(1) and 86(3): an explanation, for Annex III systems except point 2, and
only "to the extent that the right referred to in paragraph 1 is not otherwise provided for under Union law" (K7). It
cannot support "a record she can obtain or a remedy she can enforce" at L80. Reopened GDPR art. 22(3): the contest
right applies "In the cases referred to in points (a) and (c) of paragraph 2" (contract, explicit consent), so L610's
"the right to contest a solely automated decision" needs that scope. What survives (K5, per panel 03, not checked by
me): where she has a record or remedy, law put it there, not a firm's design or terms. US Regulation B, GDPR art. 80
and Directive 2020/1828 were not opened by anyone in this run: VERIFY before use. Korea's route is C24.
*Draft must:* flag L79 (and every "only European Union law") with PIPL as the correct value; flag L80's art. 86
citation; flag L610's art. 22(3) scope. Defining "enforceable" once and making L27, L79, L610 and the Conclusion say
one thing is call 3.

**C4. The five goods. AUTHOR'S CALL.** OUTLINE l. 5–7 records the author's rejection of control, record and recourse;
L26–27, L76–81, L155–159, Table 1's columns, L608–610, §7.2 and L976–978 still use them, and R1–R5 do not answer
record or recourse (G1 §5; G2 §0). C32 and C33 follow from this. Options in call 4.

**C5. Fifteen or fourteen. AUTHOR'S CALL, with one fact fix.** A1 counted Table 1 at fourteen voices; L569–572 reaches
fifteen only with Hassabis "beside Google's"; Table 2 names him (L636). Crossref (fetched): "AI as the Ultimate Tool
for Science: A Conversation with Demis Hassabis", authors Hassabis and Manyika, *Daedalus* 155(1–2): 34–44, 2026. The
count is the author's; the missing reference entry is a fact fix either way while L570 or L636 names him (F9).

### B. Section 5

**C6. The frame as cause. AUTHOR'S CALL.** Reopened Eynon p. 147 (digital-skills initiatives assume competence
suffices) and p. 150 ("the strong presence of commercial actors in the shaping of the debate towards their own needs
and interests"); Tallberg p. 218 (business "more in favor of lax regulation") and its third finding (finding 2);
Keep and Mayhew abstract. Pi p. 11 is on the card. The draft itself explains F1's absence by cost and skill
(L115–116, L828–832). On this evidence the causal wording in Slot 5.4 and OUTLINE l. 96–98 is not supported against
the rivals; the legitimation reading is (G1 §4; RF §5). Tallberg's own country comparison favours interests at the
level of preferences. Options in call 6.

**C7. Street's model and the early cases. NARROWED.** Street p. 77 and Eynon p. 147 support the autonomous model as
the frame of twentieth-century and present skills campaigns; L313's Tehran formula ("literacy combined with
vocational training") fits it. No source in the run applies it to 1543, the Stationers, the Bhats or the Requerimiento,
which the draft itself presents as withholding. *Survives:* the model as the campaign-era and present frame. Slot 5.1's
claim should say so (lead's skeleton; with K3, S8).

**C8. "A system decides what neither party wrote". UPHELD (skeleton).** The draft's own evidence has the deployer
"independently determine what a model can access and what actions it can take" (P17, L436–437, L784–785). Riedl
(reopened) calls actual authority "analogous to specification in computer science". The author's definition (L128–130)
does not contain "neither wrote"; the phrase is the lead's gloss (OUTLINE l. 94–95). Slot 5.3 narrows: one party writes
the limits; the system decides within them and the person cannot read them (S9).

### C. Section 6

**C9. Bainbridge p. 775. UPHELD (skeleton).** Reopened: p. 775 calls the quoted sentence "The second irony" and goes on
"It is this approach which causes the problems to be discussed here, as it means that the operator can be left with an
arbitrary collection of tasks, and little thought may have been given to providing support for them"; same page, "the
operator needs to be more rather than less skilled". p. 777: methods "which the operator can follow", in a sentence
that opens "If the human operator must monitor the details of computer decision making". K1 agrees. The slot uses a
warning as support (S1).

**C10. R1 and the deskilling evidence. NARROWED.** Reopened Bastani: "17% reduction in grades for GPT Base"; "These
negative learning effects are largely mitigated by the safeguards in GPT Tutor"; GPT Tutor indistinguishable from
control (−0.004) (finding 6). Goddard RR 1.26, Berberian, Koppel [ABS] and Vaccaro are on the cards; Budzyń may not be
used (C37). *Survives:* R1 for work the person need not keep (Radley, Jachimowicz on the cards; Radley's mechanism not
measured, per R-3); where she must keep a competence, moving the work erodes it unless the design is built to prevent
that, which makes R1 depend on R2. G1 §5's point that R1 moves work to the party that holds custody (F5) stands as an
argument. Scope is call 7.

**C11. Saenger. NARROWED (skeleton).** L2 read Saenger 1989, *Annales ESC* 44(4), pp. 949–950 on page images and
confirmed the card's quotations. Crossref gives *Viator* 13 (1982): 367–414; the card's OCR of Saenger's own note reads
"Viator 13 1983" (not checked on the image). OUTLINE l. 112's Saenger 1997 book was never read. *Survives:* Saenger
1989 can carry the word-separation lead; L713's "Lead not yet read: Saenger 1982" is out of date (S2). The
physiological half is contested (CONFLICTS C11; Johnson 2000 [BLK], not read). Whether word separation stays in R1 is
part of call 7.

**C12. R2 "not the reader"; Loos. NARROWED.** Reopened *Kásler* and *Van Hove*: both test transparency against "the
average consumer, who is reasonably well informed and reasonably observant and circumspect" (paras. 74 and 47 per the
cards); *Van Hove* para. 48, "The consumer cannot be required … to have the same vigilance". Neither contains "burden"
or "prove". Finding 1: the Directive's own burden rule covers only claims that a term was individually negotiated.
Luzak p. 320 ("may set the bar too high") is on the card. *Survives:* the trader's drafting duty (Art. 5) and a
transparency test wider than grammar; the proof rule rests on Loos alone until the CJEU case he cites is read (LIB-6).
Slot R2 should mark it UNVERIFIED (S4). The slot's title against the benchmark reader is call 8.

**C13. Plain-language count. NARROWED (outline).** Reopened Bowen et al. 1986: "Twenty-eight states have passed
legislation to control the readability … of life, property and casualty, and health insurance contracts"; "Seven
states … have passed legislation aimed at controlling the comprehensibility of consumer contracts. Another fifteen
states have comprehensive legislation pending" (pp. 155, 158 per the card). No current peer-reviewed count exists in
the run (RD §3). DRAFT_v9 prose has no count; OUTLINE l. 121–123 does, on Blasie [LR, A] (S12).

**C14. Persson. UPHELD (skeleton).** Crossref abstract (fetched): "even rules that mandate 'easy-to-understand'
formats can be ineffective against complexification, which may call for regulation of product design"; *BPP* 2(1):
78–106 (K8, A2 R212). L718's "easy-to-read formats" misstates the subject (S3).

**C15. R3's object. NARROWED.** Reopened Sticht p. 27 (the 80% standard "an essentially arbitrary decision") and p. 33.
On the cards: Smith-Greenaway p. 1016 (attainment "a poor proxy"), Markus r = .04 with self-report (p. 7) and Rho 0.31
with education (p. 8), Huang d = 0.814 for a 45-minute training (p. 9). *Survives:* direct measures beat proxies; no
instrument measures ability where a system acts on the person (RM §4); a measure's cut-off is a policy choice. Huang
and Markus concern training and education, not AI credentials, so L372–373 is not falsified. Whether R3 measures the
person or the design is call 9.

**C16. Sticht status. UPHELD (skeleton).** Read in full (pp. 19–34, reopened); journal page "Section Perspectives"
(finding 4). L727's "(abstract)" is wrong; "rival" holds for performance-only measurement (p. 33). Self-assessment,
which Sticht favours for use validity, is what Markus and Fernandes find uncorrelated with performance (cards), so the
rival cuts both ways (S6).

**C17. Darcovich. OVERTURNED.** L5 (lead, publisher's abstract page) confirms the words verbatim; A2's BLOCKED is
superseded. Not reopened by me (no local copy). Affiliation Statistics Canada, an IALS partner: mark [INT] (S5). Full
text needs ILL.

**C18. Belland RER. UPHELD (skeleton).** Reopened the RER text: "leverages what students already know" and "simply
telling" have 0 hits; it gives ḡ = 0.46 for computer-based scaffolding in STEM, the Wood et al. three-part definition,
"Only 16.5% of the 333 outcomes in this study included fading", and "no difference in effect sizes (a) among
scaffolding with fading, adding, fading/adding, or no fading or adding". van de Pol (reopened) makes fading the second
"common characteristic". L4: Wood et al. 1976 p. 90, the adult "controlling" the elements beyond the learner. OUTLINE l.
153 quotes the book: "Support that continues indefinitely does not meet the scaffolding definition either" (page to
confirm). *Draft must (skeleton):* cite the book [BOOK] for the definition and the RER for the effect only (S7). Whether
R4's definition keeps fading, given the RER finding, is call 10.

**C19. R4 against F6. AUTHOR'S CALL.** K11 and reopened Kerssens: "Microsoft's investment in digital literacy can be
understood as a soft power technique of professional certification". L462–463 condemns the seller teaching, testing
and certifying; R4 assigns scaffolding to "the sponsor who profits". Reopened Duus-Otterström: the benefit principle
needs "the involuntary receipt of benefits stemming from injustice" and runs "to the victims" (quoting Butt). Reopened
Helberger 2022 p. 196: dependency as a ground is "one could argue". Livingstone p. 13 (reopened) puts the remedy in
regulation and design. No carded source makes profit alone a ground. Options in call 11.

**C20. Helberger 2022. UPHELD.** The card governs (finding as quoted under C19). RP.md l. 26, l. 39 and l. 56, G2
l. 108 and l. 118, and G1 l. 359 state the dependency ground as Helberger's finding; it is a suggestion. pp. 177–194
unread (LIB-13). DRAFT_v9 cites only Helberger et al. 2018 (L733–734), so nothing in the draft changes.

**C21. R5 "teach". AUTHOR'S CALL, with a skeleton fix.** Reopened Busch p. 1381: after the slot's quotation, "Therefore
consumer protection has to step in at an earlier stage and it must address the design requirements for AI agents. As
a consequence, we might see a shift of focus away from consumer contract law towards a design-based approach to
consumer protection." His consumer is the one who "deploys the AI agent". K6 agrees. Reopened Köbis pp. 132–133
(no-delegation option or default; avoid interfaces that let principals "claim ignorance"). The slot cites Busch as an
anchor for "teach"; Busch concludes for design (S10). R5's person is the principal, not §1's affected person
(L138–139). Options in call 12.

**C22. Weitzenboeck and "does not bind her". OVERTURNED.** The card is abstract only and ends "Bearing: none
established". Riedl (reopened) states that a human agent acting beyond authority "becomes liable for the acts beyond
their authority" and may be sued under a warranty of authority; the step to software agents is not in the source.
Đurović (reopened) says protective rights "should be legally mandated". Held L789–791 defines what the proposed duty
would mean ("Binding means…"); it does not claim present law. No source in the run contests it. G2 l. 136 ("binds the
user to her agent's outward acts", "card, abstract") is superseded. Whether held text stays at all is part of call 4.

**C23. Busch's route. UPHELD.** Reopened n. 5: "This Article chooses a different perspective", EU consumer law.
Settled by R-2.

### D. Sections 3 and 4

**C24. Korea. NARROWED.** Reopened KLRI text: art. 34(1)2 obliges the operator of high-impact AI to establish
"explanation measures regarding … the main criteria utilized to derive the final results"; art. 40(1)2 lets the
Minister investigate "Where a report is received or a complaint is filed" about an art. 34(1) violation; art. 40(3)
allows an order "to cease or correct the violation"; art. 43(1)3 fines "A person who fails to comply with an order to
cease or correct a violation issued under Article 40(3)", up to 30 million won. *Survives:* she has no procedure,
objection right or private remedy of her own, and no fine attaches to art. 3(2) directly. "Its fines do not reach the
duty" (L614–615) misdescribes the Act; the comment at L622–624 cites arts. 34(1)2, 40(1)2 and 43(1) for "No
procedure, objection or remedy for her", which they do not show (F4). Whether the complaint route moves Korea's
recourse cell to "partial" under the on-her-behalf ruling, and whether the government and the Assembly are one voice
(G1 §3), are call 13.

**C25. F4a. AUTHOR'S CALL.** L368 "none has yet failed" against five "Made by" voices at L636; the historical case is
judged by a failed promise (L364). Author's calls 4 and 5 of v9 (L379–380) stand as call 14.

**C26. "Every control". UPHELD.** Reopened Microsoft Product Terms, Acceptable Use Policy: "violations of the Acceptable
Use Policy in this section may result in suspension of the Online Service. If Microsoft suspends the Online Service,
Microsoft will suspend only to the extent reasonably necessary." L658 ("every control it moves outside the model goes
to the deployer"), L663 ("holds every control") and L984 ("puts every control it gains on one side") overstate what
the terms show (F8). The narrowing strengthens the point that the person holds none.

**C27. F8c. AUTHOR'S CALL.** L563–564 against in-part cells at L643. Livingstone (reopened) reports self-blame
("tended to blame themselves", p. 1) under "an individual-responsibility model of literacy development" (p. 13): blame
induced by a model, not voiced by a voice. Call 15.

**C28. F7. AUTHOR'S CALL.** L29 "priced by class", L486 "by class of licence", L979 "priced by tier"; Nadella's word is
"tier" (L487). One term, and a Bartha second-condition paragraph for F7 (G1 §2). Call 15.

**C29. F2. AUTHOR'S CALL.** Folded into call 1.

**C30. Gädeke. UPHELD.** Reopened p. 200 (the quotation at L220–221 is exact) and p. 214: "episodic forms of power are
only instances of domination when the relevant power is itself structurally enabled. If they are based on a mere
opportunistic capacity to interfere, they are not cases of domination". K4 and A1 R057 agree. L221–222's "a single
refund … is an episode" and "therefore applies only where the relation lasts" do not follow; L224–225 depends on them.
Flag only; the sentences are the author's (F6). Which way the standard then reaches the one-off case is call 3b.

**C31. Microsoft's Standard. UPHELD.** Reopened the 2026 Transparency Report text: "This year, we re-engineered our
Responsible AI Standard"; "New chapters in the Standard clearly distinguish developer and deployer responsibilities";
"The Standard was updated in 2022". A1 gives pp. 7, 19–20; my extraction puts the first on PDF p. 4 and the second on
PDF p. 11, so the printed pages are A1's and UNVERIFIED by me. A1 found no published re-engineered text. *Survives:* the
2022 Standard is the last published in full; it is no longer the Standard in force (F5).

**C32. §7.2 and the Conclusion. AUTHOR'S CALL.** L960 ("the duties move work and records toward the person"), L972
("Section 6 marks where design stops and law must act") and L991 ("A deployer can begin each of the remedies") describe
v8's duties; R1 moves work into the deployer's system, no R gives a record, and only held L771–778 divides firm from
law. These cross-references are false of v9's §6 as it stands and must be resolved in v10; how depends on call 4.

**C33. Duties or remedies. AUTHOR'S CALL.** L29–30 "five duties for those who build, deploy and fund AI, marking which
need law" against §6's "FIVE REMEDIES". Kaptein p. 153 and Ferretti §1 (G2-opened; Ferretti's page not read). Call 4.

### E. Prior work

**C34. Kamperman and Graff, Oleart, Nama. NARROWED.** Reopened the saved Springer page for `nama2026from`: "Because most
users will predictably remain at a baseline level of agentic competency, system design must compensate rather than
push the burden further onto them" ("From evaluator to principal", *AI and Ethics* 6, art. 299). L96–97 quotes this
paper correctly; STATUS l. 37's "wrong Nama paper" is overturned. Reopened `nama2026agentic` (arXiv AAM): the debt "is
incurred by the organizations that deploy agents but paid by the users", the closer and uncited work. Kamperman and
Graff p. 36 is already cited at L89–90 and L365. *Survives:* Nama 2026a and Oleart and Flores Moleón (p. 1, G2
re-matched) are uncited; if both Nama papers enter, they need a/b labels; the [NEEDS] at L97–102 overstates OpenAlex
coverage (A1 R032) and omits the 4–5 Dec nearest works (S11). *Change*'s review policy unchecked (LIB-24). The novelty
sentence is the author's (call 15b).

### F. Stage against stage, and source versions

**C35. Fernandes. UPHELD.** Card: arXiv v2; overestimation narrowed to the factors named (V-2, R-2). Not in DRAFT_v9.
**C36. Martinez; Becker. UPHELD.** Preprint and manuscript wording; versions of record unread (LIB-16, LIB-34). Not in
DRAFT_v9.
**C37. Budzyń. UPHELD.** The card forbids any figure until 10(11) e12 is read. G2 l. 41 and RW.md l. 31 quote 28.4% →
22.4%; G1 does not (finding 5).
**C38. Kirsch and Lennon. UPHELD.** pp. 9, 11; "ETS authors" (R-2; RM erratum l. 79).
**C39. Tallberg. UPHELD.** Reopened p. 227 (index "analogously created as the unweighted mean of the responses to
questions F39–44"). The items (p. 226, card) also include training-data quality, purpose information and robustness.
No item-level result was read; the text points to robustness checks with "constituent comp[onents]" in material not
opened (LIB-2).
**C40. Keep and Mayhew; Pi. UPHELD.** Keep abstract reopened: skills policies "act as a substitute for other social and
economic measures"; which measures, and "cheap" or "binding", are RF's. Pi: competence not measured (R-1).

## Places where G2 or a facet report still carries a corrected reading

| File, line | Reading still there | What the card (or erratum) says |
|---|---|---|
| G2 l. 41 | Bastani: "a design guardrail, not training, removed the harm" | "largely mitigated" (abstract); exam −0.004, indistinguishable from control (results) |
| G2 l. 41 | Budzyń 28.4% → 22.4% | No figure until the correction notice is read |
| G2 l. 75 | Tallberg: "business preferring laxer rules on records, oversight and liability (pp. 218, 229)" | Composite of F39–F44 (p. 227); no item-level result read |
| G2 l. 149 | Tallberg: "their stringency items are records, human oversight and liability (p. 226)" | Six items, three others besides (p. 226) |
| G2 l. 108, l. 118 | Helberger 2022 "grounds duties in 'creating digital dependencies'" | "one could argue" (p. 196) |
| G2 l. 136 | Weitzenboeck: the objective theory "binds the user to her agent's outward acts" | Abstract only; "none established" |
| G1 l. 359 | Helberger 2022 created dependency as R4's ground | "one could argue" |
| RW.md l. 30, l. 64 | Bastani "removed the harm"; "fixed the harm" | As G2 l. 41 |
| RW.md l. 31 | Budzyń figures | As G2 l. 41 |
| RP.md l. 24, l. 37 | Bastani "−17% vs. no loss"; "removed a 17% loss" | As G2 l. 41 |
| RP.md l. 26, l. 39, l. 56 | Helberger 2022 dependency ground as a finding | "one could argue" |
| RF.md l. 42 | Pi: "competence present" | Not measured (R-1) |
| RF.md l. 50, l. 82–83 | Tallberg: fewer duties on "exactly the goods" (records, oversight, liability) | Composite only |
| RF.md l. 86 | Keep and Mayhew: "a cheap substitute for binding measures" | Abstract: "a substitute for other social and economic measures" |
| RG.md l. 28, l. 46, l. 51 | Weitzenboeck as counter to L789–791 | Lead's erratum at RG l. 74 governs; card "none established" |
| RM.md l. 17 | Kirsch and Lennon "the surveys' designers" | Lead's erratum at RM l. 79 governs; "ETS authors" |
| cards/sticht2001international.md, Critical notes | "Peer-reviewed journal article" | "Section Perspectives"; not established (finding 4) |
| CONFLICTS C37 | "G1 §5 … quote the figures" | G1 has no Budzyń figure (finding 5) |

## Fact fixes for DRAFT_v10

### In the author's text (flag; marked edits only; the wording is Roger's)

| # | Location | What is wrong | Correct value and source |
|---|---|---|---|
| F1 | L79 (and any "only European Union law") | False absence: EU law is not the only law among the voices giving a record or remedy | China's PIPL art. 24(3) (explanation; refusal of solely automated decision), art. 50(2) (suit if refused), art. 70 (suits on behalf of many), art. 69 (damages, burden on handler): official text, lead's file `lead/pipl/pipl.html`, sha256 23eeb747cb57b852… (K5; reopened; art. 69 my reading) |
| F2 | L80, citation of Regulation 2024/1689 art. 86 | Overstated: art. 86 gives an explanation, not a record or remedy, and is residual | Art. 86(1) "clear and meaningful explanations of the role of the AI system…", Annex III except point 2; art. 86(3) "only to the extent that the right … is not otherwise provided for under Union law" (K7; reopened) |
| F3 | L610, "the right to contest a solely automated decision (art. 22(3))" | Scope missing | Art. 22(3) applies "In the cases referred to in points (a) and (c) of paragraph 2" (contract, explicit consent) (A2 R186; reopened) |
| F4 | L614–615 "no remedy, and its fines do not reach the duty"; comment L622–624 | Misdescribed statute | No private remedy or procedure of her own, and no fine on art. 3(2); but the operator's art. 34(1)2 explanation duty is enforceable on complaint (art. 40(1)2) by correction order (40(3)) and a fine of up to 30 million won for disobeying it (43(1)3) (A2 R188; KLRI text reopened) |
| F5 | L202–203 "the last version the company has published" | Incomplete in a way that misleads: the 2022 Standard has been replaced | Microsoft 2026 Responsible AI Transparency Report: "This year, we re-engineered our Responsible AI Standard"; new chapters "distinguish developer and deployer responsibilities"; re-engineered text unpublished (A1 R048, pp. 7, 19–20 per A1; text reopened) |
| F6 | L221–225 | Wrong inference from Gädeke (duration for structure) | Gädeke 2020 p. 214: episodic power dominates "when the relevant power is itself structurally enabled" (K4; A1 R057; reopened) |
| F7 | L315–317, Salame | Quotation begins mid-sentence and drops "There is a risk that", turning a warning into a prediction | UNESCO and UNDP 1976, p. 121: "Salame, for one, concluded that: There is a risk that functional literacy will supply the economy…" (K2; reopened) |
| F8 | L658, L663, L984 "every control" | Overstated | Microsoft Product Terms, Acceptable Use Policy: violations "may result in suspension of the Online Service" (A2 R193; reopened) |
| F9 | L570, L636; reference list | Hassabis cited with no reference entry | Hassabis, Demis, and James Manyika. 2026. "AI as the Ultimate Tool for Science: A Conversation with Demis Hassabis." *Daedalus* 155(1–2): 34–44. doi 10.1162/daed.a.971 (K9; Crossref fetched). Interview form |

### In the lead's skeleton and notes (may be corrected directly)

| # | Location | What is wrong | Correct value and source |
|---|---|---|---|
| S1 | Slot R1, L708–711 | Bainbridge p. 775 used as support for R1 | p. 775 is "The second irony" and a warning ("arbitrary collection of tasks"; "more rather than less skilled"); p. 777 is the design rule (K1; reopened) |
| S2 | Slot R1, L713 "Lead not yet read: Saenger 1982" | Out of date | Saenger 1989, *Annales ESC* 44(4), pp. 949–950, read on page images (L2). *Viator* 13 (1982): 367–414 per Crossref; OUTLINE l. 112's 1997 book unread |
| S3 | Slot R2, L718 "easy-to-read formats" | Misquoted subject | "rules that mandate 'easy-to-understand' formats" (Persson 2018, *BPP* 2(1): 78–106, abstract; K8; Crossref fetched) |
| S4 | Slot R2, L715–717 Loos | The CJEU holding behind "up to the trader to prove" is unidentified | Not in *Kásler* or *Van Hove* (0 hits "burden", "prove"; reopened); the Directive's burden rule is Art. 3(2), individually negotiated terms only (reopened). Mark UNVERIFIED until the case Loos cites is read (LIB-6) |
| S5 | Slot R3, L725–726 Darcovich | Interest unmarked | Statistics Canada, IALS partner: [INT] (L5) |
| S6 | Slot R3, L727 "Sticht 2001 (abstract)" | Status wrong | Read in full, pp. 19–34; "Section Perspectives", refereed status not established (A2 R216; reopened) |
| S7 | Slot R4, L732–733 "journal anchor Belland et al. 2017, *RER*" | The RER does not carry the quoted definition | Definition: Belland 2017 book pp. 5–6 [BOOK]. RER 87(2): 309–344 carries ḡ = 0.46 for computer-based scaffolding in STEM only (A2 R218; reopened) |
| S8 | Slot 5.1, L670–674 | Graff 2013 hope attributed to distributing institutions; model claimed for all cases | Graff attributes the hope to Literacy Studies as a field (K3); the autonomous model fits the campaign era (C7) |
| S9 | Slot 5.3, L683–684 "a system decides what neither party wrote" | Contradicted by the draft's P17 | The deployer writes the envelope (L436–437, L784–785); Riedl "analogous to specification" (C8) |
| S10 | Slot R5, L737–739 | Busch cut before his conclusion; his consumer is the principal | Busch p. 1381: "a design-based approach to consumer protection"; "when the consumer deploys the AI agent" (K6; reopened) |
| S11 | [NEEDS] L97–102 | "OpenAlex" overstated; nearest works omitted | OpenAlex blocked (HTTP 429) on 2–3 Dec; 4–5 Dec nearest works: Knaus 2025, Balán 2026, Domínguez Figaredo and Stoyanovich 2023, Maas 2022, Nama 2026a, Oleart and Flores Moleón 2026 (A1 R032; G2 §3) |
| S12 | OUTLINE l. 121–123 "over seven hundred plain-language laws" | Count rests on a law review, abstract only | Blasie 2023 [LR, A]; Arbel 2024 abstract "nearly 800" [ABS]; the only peer-reviewed count is Bowen et al. 1986 (28 states insurance; 7 consumer contracts; 15 pending; reopened) |

### Other audit rows for v10, not raised as conflicts (on the audit's record; not reopened by me)

A1 R096 (L328–330 [NEEDS]: aft2026ai pp. 7–8, not p. 14); A2 R181 (L572 "between one and ten dated texts" fails for
Microsoft); A2 R183 (L596–599: no reference entries for the OECD, China and India rows); A2 R276 (L909: the low-demand
clause is not in Coşgel et al.); A1 R134, A2 R250, A2 R274 (L438, L838, L902: uncited factual sentences); A1 R146 (L478
"colleague" is a gloss). A1 R118 (Arnold p. 110) is **not** a fix: K10 found p. 110 is Arnold's own index entry.

## Author's calls

1. **The rule for "repeated" (C1, C29).** (a) "Made by" at the failure level: F3–F8 everywhere; costs L649 and the
   abstract's list. (b) Reclassify F8b "in part": F3–F7 everywhere; costs Table 2 against the F8b prose (L533–535).
   (c) Count in-part cells: F1 joins, which breaks Slot 5.4's prediction. Also: whether a non-voice (the AI-ethics
   remedy, L303) can repeat a failure. Every option requires L28–29, L114–116, L649–650, L693 and L978–980 to agree.
2. **F1 at the decision (C2).** (a) Split F1a into a gate on the tool (absent) and a gate at the decision (in part);
   costs Slot 5.4's "F1 does not recur". (b) Cut or narrow the agent-as-registrar paragraph (L268–272); costs the
   paper's most concrete present case and L826–827's shared property.
3. **The central finding (C3).** Define "enforceable" once (on her behalf counts, per the 5 Dec ruling). (a) "Only
   law", any jurisdiction, with China's PIPL and Korea's complaint route admitted; cheapest and true on the evidence.
   (b) Keep "only EU law" and show PIPL and Korea fail the test; costs an argument the run cannot yet support (PIPL
   gives a private suit). (c) Drop the claim for the recurrence pattern; costs the abstract's main sentence.
   **3b (C30):** after the Gädeke fix, whether the one-off refund falls under the republican standard by structural
   enablement (K4 suggests it helps the paper) or the paper stays with the actor's own standard for it.
4. **The five goods and what follows (C4, C32, C33).** (a) Keep them; then a remedy must answer record and recourse,
   and R1–R5 or the held v8 duties must supply it. (b) Drop them; then the abstract, L76–81, L155–159, Table 1, L608–610,
   §7.2 and the Conclusion must be restated (e.g. as the recurrence pattern). Either way, say which remedies are firm
   duties and which public ones (C33), and repair L960, L972, L991.
5. **Fifteen or fourteen (C5).** Restore a Hassabis row (VOICES_MAP §7 has one) or say fourteen at L26, L78, L122,
   L306, L569 and move his cell into Google's. Costs one table row or five edits.
6. **§5's causal claim (C6, C7).** (a) Narrow to legitimation: the frame accompanies and describes the omission;
   supported by Eynon, Street, Oleart. (b) Run one separating test (a frame user compelled to give record or recourse;
   a non-frame voice withholding them; or extend Tallberg's country comparison to what voices give). (c) Keep the
   causal wording and answer the rivals in §7.2; the evidence does not yet support this. (a) also meets the novelty
   objection (G2 §4.1) at least cost.
7. **R1's scope (C9, C10, C11).** (a) Narrow to work the person need not keep, with p. 775 as the problem and p. 777 as
   the bound. (b) Keep it general and concede deskilling, with R2 regulating which work moves. (c) Drop word separation
   or carry it on Saenger 1989. (a) costs the slot's title.
8. **R2's title (C12).** Keep "not the reader" and concede the CJEU's benchmark consumer, or retitle to regulate the
   design against a benchmark reader. Also whether R2 cites any count of plain-language laws (C13).
9. **R3's object (C15).** (a) Measure the person, conceding no in-situ instrument exists and saying what stops the
   measure becoming a target (Lowe). (b) Re-aim R3 at testing whether the design lets her do what it asks (Felt et al.
   2015 in the draft); keeps R3 inside "regulate the design", costs the link to F4's measured-progress history.
10. **R4 and fading (C18).** Keep fading in the definition (van de Pol p. 275; the book) despite the RER's null result
    on fading, or drop it and lose the handover that separates scaffolding from a permanent seller dependency.
11. **R4's ground and condition (C19).** (a) Created dependency (Helberger 2022, a suggestion only; Ó Laoghaire p. 744,
    G2-opened), knowledge and position (Martin 2019 p. 844, G2-opened), or benefit from injustice (Duus-Otterström,
    which needs an injustice). (b) Condition: funded by the sponsor, delivered by a party independent of it (the held
    VRA s. 208 logic, L759–762). Without both, R4 prescribes F6.
12. **R5 (C21).** (a) Recast as design at the moment of delegation (no-delegation default, declared limits), merging
    toward R1/R2; Busch, Köbis and Jachimowicz support it. (b) Keep "teach" and say whom R5 serves (the principal) and
    why the triad includes her; no journal test of teaching at configuration exists (RG).
13. **Korea (C24).** Move the recourse cell to "partial" on the complaint route, or keep "no" because the route is not
    hers by right. Name the government (F4a, the textbook plan) and the Assembly (Table 1's row) as separate actors or
    one.
14. **F4a (C25).** Move present cells to "in part", or define "oversold" for pledges not yet tested.
15. **F8c and F7 (C27, C28).** F8c: redefine as self-blame induced by a responsibility model (Livingstone) or
    allocation by contract, or empty the in-part cells. F7: one term ("tier" is Nadella's) and a second-condition
    paragraph. **15b (C34):** the novelty sentence (v9 call 9), citing Kamperman and Graff (already in), Nama 2026a,
    Oleart and Flores Moleón, and the 4–5 Dec nearest works, with the search limits dated.

*Choices left inside UPHELD or NARROWED rulings (counted above where they need a decision):* C3 definition and
statement; C5 count; C18 fading; C24 recourse cell; C30 direction.
