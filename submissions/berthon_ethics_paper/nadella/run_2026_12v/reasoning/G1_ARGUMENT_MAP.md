# G1: argument map and reasoning audit of DRAFT_v9 (run_2026_12v, stage G)

*Claude (Opus 5.5), auditor G1, 5 Dec 2026. These are research notes for the lead. None of it is text for the
paper, and the author has not reviewed it. I read DRAFT_v9 whole, with the struck parts removed. "L" numbers are
DRAFT_v9 lines, and every quotation was copied from the file. I also read OUTLINE_v9 whole, A1 and A2, and the
facet reports RW, RD, RM, RP, RG and RF. Facet findings are cited by their own row or section. Where a judgment is
mine and not the draft's or a facet's, it is labelled **[G1]**. Nothing here comes from model memory. I edited no
file other than this one and ran no git command. The repo's CLAUDE.md asks for branching and pushing, but the run
brief forbids git, and the brief governs this stage.*

---

## 1. The argument as numbered steps

Status key: **S** stated in the draft; **I** implied (the draft relies on it but does not say it); **M** missing
(the argument needs it and the draft has neither the sentence nor a [NEEDS] that states the claim); **N** a [NEEDS]
skeleton that states the claim but has no sentences yet.

| # | Premise or inference | Carried by | Status |
|---|---|---|---|
| 1 | Firms and states distribute AI by handing out the tool and a course in using it. | L39–50 (Nadella, OpenAI, Pichai, EO 14277, art. 4); L76–78 | S |
| 2 | AI ethics offers a remedy that informs the affected person: disclosure, a right to explanation, and "AI literacy". | L58–62 | S |
| 3 | Microsoft's "trust architecture" is the other half: controls outside the model, held by the organization. | L66–74 | S |
| 4 | Algorithmacy is "the relational competence demanded when human agents must coordinate with one another through an automated third party that processes, evaluates, and enforces outcomes binding on both sides". | L128–130 (author's wording) | S |
| 5 | Three positions are always present: deployer, system, affected person, and the affected person is not the user. | L136–139 | S |
| 6 | Because the outcome binds, the competence is demanded, and the questions it raises are questions of design, not skill. | L147–153 | S |
| 7 | So an arrangement that demands algorithmacy distributes five goods: tool, competence, control, record, recourse. | L155–159 | S (but see §6.1: OUTLINE_v9 L6–7 records that the author rejected control, record and recourse) |
| 8 | Whether the competence is handed out or demanded by the arrangement. | L159–161 [NEEDS, call 12] | N. Steps 22–26 depend on this answer (§5 below). |
| 9 | Literacy is the precedent because writing stood between parties in the same institutional position, and the errors lay in how institutions distributed it. | L163–179 | S |
| 10 | A past practice counts as an error if it meets at least one of three tests: an objector at the time, a broken professed standard, or a failed promise. | L193–195 | S |
| 11 | A present design repeats an error only if it meets Bartha's two conditions, a "clear connection" and "no critical disanalogy". Meeting them makes the charge plausible but does not show it. | L195–200 | S as a rule. Applied to each failure: M. It is applied once, negatively, to exclude the accommodated veto (L874, L890). |
| 12 | The verdict that a repeated error is wrong needs a present standard: first the actor's own (L202–212), then the republican standard for lasting relations (L217–225). | L202–225 | S as a rule. Applied cell by cell: M. It is explicit only for F4b (L406, Nadella's "widely shared") and implied for F1a (L261). The republican restriction rests on an inference from Gädeke that A1 R057 marks UNSUPPORTED. |
| 13 | Section 3 groups the thirteen errors into eight failures (F1–F8). | L239 [NEEDS] | N (the reason for the grouping and its order is missing) |
| 14 | Every error shares one pattern: the institution put the work, the record or the risk on the weaker party and kept the matching control. | L243–244 | S |
| 15 | Each error has a historical instance that passes step 10, and a present form. | §3, L246–565 | S, with exceptions (§2 below) |
| 16 | Table 2 records which voices make each error. | L627–647 | S. The cells rest on VOICES_MAP and its rulings (A2 R190). |
| 17 | The errors that repeat are F3 to F7. F1a, F1b and F2 do not repeat. | L649–650 | S as a verdict. The rule behind it is I (at least one "Made by" voice), and it is inconsistently applied (§3). |
| 18 | The voices fill the first two goods and leave the last three nearly empty. Only EU law gives an enforceable record or remedy. | L608–618; L27; L79–81 | S, but stated three incompatible ways (A1 R003/R023) |
| 19 | Microsoft's architecture sends every control it moves outside the model to the deployer. | L656–663 | S, overstated: Microsoft keeps a suspension power (A2 R193) |
| 20 | The literacy model: competence is one person's neutral skill, delivered by access, teaching and texts. | Slot 5.1, L670–675 | N |
| 21 | The voices use that model; "AI literacy" carries it. | Slot 5.2, L677–680 | N |
| 22 | The model does not fit algorithmacy, because a system "decides what neither party wrote and binds both". | Slot 5.3, L682–690 | N |
| 23 | Therefore the model predicts which failures recur: F1 and F2 do not, F3–F8 do. | Slot 5.4, L692–696 | N. The step from 20–22 to 23 is causal, and the evidence that would separate it from rivals is M (§4). |
| 24 | Seen as algorithmacy, the failures call for remedies different in kind. | Slot 6.0, L704–706 | N. How 22 yields each remedy is M (§5). |
| 25 | R1–R5, each answering named failures. | L708–740 | N. The anchors are listed but not argued. |
| 26 | Design has limits, and law must close some gaps. | Held v8 text, L771–778, L816–817 | S in held text only. R1–R5 do not mark which remedies need law, though the abstract (L29–30) says the paper does. |
| 27 | The comparison breaks in four places, and four candidate errors fail. | §7.1, L823–917 | S |
| 28 | Eight objections are answered. | §7.2, L924–972 | S. Replies 5 and 8 refer to the held v8 duties, not to R1–R5 (§6). |
| 29 | Conclusion: the voices hand out tool and course and keep control, record and recourse. Five errors have returned. A deployer can begin every remedy in its own design. | L976–992 | S. Steps 20–25 (the why) are not carried into the conclusion: M. |

**The spine's two weakest joints [G1].**
- Steps 11–12 → 17. Recurrence is declared from Table 2 cells without running the analogy and present-standard
  tests that Section 2 says a verdict needs.
- Steps 20–22 → 23 → 24. The causal claim is the paper's new contribution, and the move from that diagnosis to the
  remedies is not yet argued anywhere.

---

## 2. F1–F8 against the paper's own tests

**The tests the draft sets itself.**
- Step 1, L193–195: "I count a choice in literacy's history as an error when it meets at least one of three tests:
  someone at the time objected to it, it broke a standard the institution itself professed, or it failed a promise
  the institution had made."
- Step 2, L196–199: Bartha's "clear connection" and "no critical disanalogy"; "A present design repeats a historical
  error, then, only if it shares the property on which that error was judged ... and only if the differences leave
  that property untouched."
- L200 adds that meeting both "makes the charge plausible. It does not yet show the present design wrong."

**A general weakness of step 1 [G1].** The tests are disjunctive, and the first test is weak. "Someone at the time
objected" is met by almost any contested practice, and the draft does not require that the objection was the
ground on which the practice was later condemned. Under step 1, a time-of-period standard means that one person
objected. It does not mean the standard was broadly held. This blocks the presentism objection (L936–939) only if
the objector's ground is the same property that step 2 projects, and the draft never ties the two together.

| Failure | Time-of-period test met, and by what | Property judged (the draft's words) | Bartha: connection and disanalogy as the draft handles them | Verdict **[G1]** |
|---|---|---|---|---|
| F1a gate | Objector: Boutwell, Jan 1866, *Globe* p. 310 (L255; A1 R065 confirmed). Washington 1899 (L256–259). *Davis* 1949 is a later court. | "power with no standard the person could see" (L261) | Connection explicit. A disanalogy is named ("A brake is not a turnstile", L272) and discussed in §7.1 (L823–828), which concludes the brake *shares* the property (L826–827). | Passes. But the paper then counts F1 as not recurring (see §3 and weak link 2). |
| F1b self-justifying gate | Objector: Scofield, Jan 1866 (L281–282; A1 R075). | an institution withholds a competence and cites its absence (L283) | The draft finds only half the loop in the present (L285–291). | Passes historically. No present repetition is claimed, which is consistent. |
| F2 withheld competence | Phule 1873 is an objector (L295–297). The New England partial form is judged by Chamberlain 2014, a modern historian (L299–300). Antonio's c. 1648 complaint is Spanish (L301–302). | the person can take in the texts but cannot answer them (L301–302) | The present form is located in "the AI-ethics remedy" (L303–304), not in a voice. | Phule's case passes. The New England instance borrows its objector from another country and century. The present comparison changes target (see §3). |
| F3a selective provision | Salame "at the time" (L315–317). Du Bois 1903 (L319–321). The Colombia 1934 figures have no objector. | competence taught to those who serve the economy (L311–312) | Connection clear. Disanalogy not discussed. Present provision is open to all ("Nothing is withheld from anyone", L327), where EWLP's selectivity withheld. | Passes the time test. One disanalogy goes undiscussed: open provision shaped to use versus selective provision. |
| F3b literacy for docility | Zitkala-Ša, a pupil, names the price (L343–344). The Bristol 1815 and Soviet 1918 instances have no objector in the text. Murray 1929 is a "Critical Study" but is not presented as an objector. | competence shaped "to fit people to their place" (L339) | "Among the voices the evidence is thin" (L346). [NEEDS] keep or drop (L348). | Passes on Zitkala-Ša only. The present side is weak by the draft's own account. |
| F4a oversold promise | Failed promise: Dakar's target was not met (L364–365). Boughton (2023) and Kamperman and Graff (2026) are modern. | "the promise excuses the institution from changing anything else" (L360–361) | The failure is judged against "the measure UNESCO later gave it" (L364), not the 2000 text's "50 per cent improvement in levels" (L360). The present pledges "promise reach rather than results, and none has yet failed" (L368). | Passes historically, but the failed-promise test runs against a restated promise. The present side fails the draft's own test: no present promise has failed (weak link 10). |
| F4b mismeasured progress | Arnold 1867, an inspector inside the system (L390–393). Lowe's own promise (L388–389). Contested by Cowie (L913–915). | "count what is easy to count and report it as success" (L393) | Connection clear (credential counts, art. 4 "internal record of trainings", L406–413). Present standard stated: Nadella's "widely shared" (L406). | Strongest case. The only one where steps 1, 2 and the present standard are all run. |
| F5 custody of the medium | Printers' protest of 1559 (L427). The Commons' "eighteen reasons", 1694 (L428–429). | "The party that holds the medium decides what passes through it" (L421) | §7.1 L837–839 handles scale (one firm among several). The analogue moves from supplier to deployer (L436–441). | Passes. A2 R250: the Stationers' charter sentence (L838) is uncited, and the "model weights" clause (L438) is UNSUPPORTED (A1 R134). |
| F6 capture by intermediaries | Padwal 1865 (L453–454). Phule 1873 (L454–455). | the intermediary "works for the stronger side" (L452–453) | Connection clear. Phule's quotation concerns the monopoly of "higher offices", which is broader than intermediaries. | Passes on Padwal. |
| F7 restriction by reader class | 1543 Act: no objector given. 1807: Giddy is the *proponent* of restriction (L480), so the instance has no objector since Wharton was cut. Madras 1841: Mr Thomas "entirely disapproved" (L478). | not stated in one sentence. The implied property is access to the medium graded by social rank. | The present form is graded by price tier (L486–495). The draft does not discuss whether a purchasable tier and an ascribed rank differ critically. The abstract's "protection priced by class" (L29) runs the two senses of "class" together. | Passes on Thomas alone. Bartha's second condition is unexamined, and it is the likeliest critical disanalogy in Section 3 **[G1]**. |
| F8a record over the voice | 1522 burning and the 1849 census: no objector. The draft supplies Teedyuscung 1757 as "The objection on record from the time" (L503–504), but he belongs to another place, century and record. | "The stronger party keeps the record" (L499) | Connection clear (Purview, the Anthropic harness, L506–511). | Passes only with a borrowed objector. Neither instance has its own. |
| F8b notice she cannot answer | Las Casas and Oviedo on the Requerimiento (L522–527). *L'Estrange* 1934 is the doctrine itself and has no objector. | notice "in a form the person cannot understand or answer", then binding (L520–521) | Connection clear (Microsoft terms, consent fatigue, *Moffatt*). | Passes. |
| F8c blame and stigma | Kozol on US adult literacy programmes (L559–561). Coolidge 1926 and the Soviet planners are instances, not objectors. | "Those without the competence are blamed for their condition" (L556) | "No voice I read blames people without the competence" (L563–564). [NEEDS] redefine (L564). | Passes historically. No present repetition, by the draft's own account. |

**Analogy summary [G1].** Bartha's first condition (connection) is met in the prose for every failure except F7,
where no property is stated. The second condition (no critical disanalogy) is examined for F1a (the brake), for
scale (F5) and for the accommodated veto. It is not examined for F3a (open versus selective), F7 (price versus
rank) or F8b (a contract signed by a user versus a summons read to a people). L200 says the analogy alone "does not
yet show the present design wrong". Every recurrence verdict in Table 2 therefore still needs a present standard
for each cell, and the draft supplies one only for F4b.

**Present standards (step 12) as drafted [G1].**
- Microsoft's standard. A5.4 concerns stakeholders "responsible for troubleshooting, managing, operating,
  overseeing" (L206), so it does not reach the affected person. T1.3 does reach those "subject to decisions"
  (L204). A1 R048 adds that the 2022 Standard is no longer the one in force.
- The republican standard. It is limited to lasting relations (L221–224) on an inference A1 R057 finds
  unsupported. Gädeke's test is structural enablement, not duration.
- Consequence. For the draft's lead example, a one-off airline refund, the verdict rests on T1.3 alone.

---

## 3. The "repeated" rule

**What the draft states.** No rule is stated. OUTLINE_v9 L81: "The rule for 'repeated' is still your call (Fable:
at least one voice in Table 2 does it, cited)." Slot 5.4 lists it as open (L694).

**The rule the draft applies [G1, inferred from L649–650].** "Repeated" means at least one voice in Table 2's "Made
by" column, and "in part" cells do not count. L649–650: "The errors that repeat lie in failures F3 to F7 ... The gate
does not repeat, nor do the self-justifying gate or withheld competence." F1a has two "in part" cells and is
declared not repeated, which fixes the exclusion of "in part" cells.

**The rule applied to every error.** Rule A is at least one "Made by" voice. Rule B also counts "in part" cells.
Table 2 is at L631–643.

| Error | Made by | In part | Rule A | Rule B | §4 (L649) | Abstract L28–29 / Concl. L978–980 | Intro L114–115 | Slot 5.4 (L693) |
|---|---|---|---|---|---|---|---|---|
| F1a | — | Anthropic; Microsoft (P19) | no | **yes** | no | no ("the gate is not") | no | no |
| F1b | — | — | no | no | no | — | — | no |
| F2 | — | — | no | no | no | — | — | no |
| F3a | MS, OpenAI, US, India | Anthropic | yes | yes | yes | yes | no | yes |
| F3b | China (2025 guide) | US; EU (critics) | yes | yes | yes | **no** | no | yes |
| F4a | OpenAI, Meta, US, India, Korea | MS, Anthropic, Hassabis | yes | yes | yes | **no** | yes ("promised") | yes |
| F4b | 8 voices | UNESCO | yes | yes | yes | yes | yes ("counted") | yes |
| F5 | MS, Nvidia, Meta 2025 | Anthropic; US | yes | yes | yes | yes | yes ("holds the medium") | yes |
| F6 | MS, OpenAI, Google, US | Meta; OECD; union | yes | yes | yes | yes | yes ("stands between") | yes |
| F7 | Nvidia, China | MS; Anthropic; Meta | yes | yes | yes | yes | no | yes |
| F8a | — | MS; China | no | **yes** | no | no | no | yes (as F8) |
| F8b | **Microsoft** | union | **yes** | yes | **no** | no | no | yes (as F8) |
| F8c | — | Anthropic; EU (critics) | no | **yes** | no | no | no | yes (as F8) |

**Inconsistencies at the error and failure level.**
1. **F8b.** It has a "Made by" voice (Microsoft), so Rule A makes it repeated. §4 still says the repeats are "F3
   to F7" (L649). The prose agrees with the table: F8b is the section where Microsoft's terms make the user "solely
   responsible" (L533–535). §4's range therefore contradicts the rule §4 itself applies.
2. **F1a.** Under Rule B it repeats, and under Rule B F8a and F8c repeat too. A2 R204 makes the same point. No
   single rule gives F1 "no" and F8 "yes" at the sub-error level. Rule A gives F1 no and F8 yes only if a failure
   counts as repeated when any one sub-error repeats. That is the only rule under which Slot 5.4's "F3–F8" holds.
3. **Five versions of the list.**
   - §4: F3–F7, all seven errors.
   - Slot 5.4: F3–F8.
   - Abstract and conclusion: five errors only (custody, capture, class pricing, selective provision,
     credentials), which drops F3b and F4a.
   - Introduction (L114–115): "who holds the medium and stands between the parties, and ... what was given is
     promised and counted", which is F4–F6 and omits F3, F7 and F8.
   - OUTLINE_v9 Step 3: F3–F8.

**Reconciling "F3–F7" (§4) with "F3–F8" (Slot 5.4) [G1].** Both apply Rule A at the failure level. §4 drops F8
although F8b meets the rule, probably because §4's sentence was carried over from v8's "third and fifth families"
(struck at L649) and renumbered without rechecking the F8b row. Under Rule A, F3–F8 is the consistent reading.
Either way, three changes follow, and each needs the author:
- Amend L649 to F3–F8, or reclassify F8b as "in part".
- Bring the abstract and conclusion lists into line.
- State the rule in §4. It is the author's call 2.

**Inconsistencies at the voice level.** Rule A was applied to each voice's cells, checked against the prose. Cell
provenance is VOICES_MAP (A2 R190). I did not reopen the cards.

| Voice | Issue **[G1]** |
|---|---|
| OpenAI, Meta, US, India, Korea (F4a "Made by") | The F4a prose says "The firms' pledges promise reach rather than results, and none has yet failed" (L368). The historical case was judged by a failed promise (L364–365). The rule counts these voices as making the error, while the prose and the step-1 test say no present promise has been shown to fail. A2 R190 flags the same tension. |
| Korea (F4a "Made by" and "Corrected by") | Table 1's row is "South Korea (legislature)" (L600). In the prose the *plan* met resistance and "the National Assembly made them optional" (L376–378). The legislature corrected the plan and did not make it, so attributing the plan to the same voice conflates the government and the Assembly. |
| Anthropic | It has six "in part" cells (F1a "between states", F3a, F4a, F5, F7, F8c). The §3 prose supports none of them except F4a, and there Amodei's words are used as a *hedge* that tells against the error (L374–375). F8c's prose says "No voice I read blames people" (L563–564), yet Anthropic sits "in part" in F8c. |
| Google | It is "Made by" for F4b and F6. Its cells for F3a and F4a are held back pending admission (L646–647), yet the F3a prose relies on Pichai P31 and P38 (L326–327) and the F4a prose uses Pichai P13 (L373–374). The prose admits evidence the table excludes. |
| Nvidia | It is "Made by" for F5 and F7, but neither section's prose mentions Nvidia. Huang appears only in §7.1, on cost. |
| China | It is "Made by" for F3b on "thin" evidence (L346). A1 R103: the 2025 guide also tells students to use GenAI "critically". F7 "Made by" and F8a "in part" have no prose. |
| India, OECD | Several "Made by" cells (India: F3a, F4a, F4b; OECD: F4b) with no prose anywhere and no reference entry (A2 R183). |
| EU | "In part" for F3b and F8c on "critics' reading". The table's other cells rest on the voice's own texts (L574: "An empty cell records what I read"; L212: "judged first by what it says it holds itself to"). This evidence standard is different. |
| Microsoft | F7: the prose analyses Microsoft alone (L486–495), yet Microsoft is "in part" (ruling 1) while two voices without prose are "Made by". This is consistent with the ruling, but the reader sees the strongest prose case placed in the weaker column. |
| Hassabis | "In part" for F4a, with no Table 1 row (A1 R002; A2 R180). |
| Teachers' union academy | "Made by" for F4b (L637), not mentioned in the F4b prose. |

**Second comparand [G1].** F1b and F2 compare history with "the AI-ethics remedy" (L285, L303), and the remedy is
not a voice. For F2 the draft says "The AI-ethics remedy repeats the partial form" (L303), while Table 2 and §4
count F2 as not repeated (L650). OUTLINE Step 3 gives "No, in form". The rule should say whether only the voices
count. If the remedy counts, F2 repeats.

---

## 4. The causal claim of Section 5

**What it asserts** (Slot 5.4, L692–695, with OUTLINE_v9 L96–98):
- The voices distribute AI on the literacy model. That model gives tool and skill and hands out texts.
- *Therefore* F1 and F2 do not recur and F3–F8 do.
- The proposed wording is causal: "the literacy frame leads them to give what literacy gave and miss what
  algorithmacy demands" (L694–695).

The claim has two parts: (a) the frame is present, and (b) the frame produces the pattern of recurrence.

**What the current evidence shows.**
- (a) is supported for states and for Microsoft (RF §3, slot 5.2: Eynon 2020, Radu 2021, Oleart 2026, Balán 2026).
- (b) is unsupported. RF §5: "no source shows the frame causing the omissions, and the interest sources predict the
  same pattern". RF §3 on slot 5.4: "every rival below predicts the same F3-F8 pattern". A2 R204 agrees.

**Problems internal to the draft [G1].**
1. **The draft already gives a rival cause for F1.** "The gate is not repeated, because the tool is cheap and asks
   little skill of its user" (L115–116). §7.1 repeats the point: falling cost and skill (L828–832). That is a
   cost-and-capability explanation, not a frame explanation. Slot 5.4 credits the frame for the same non-recurrence.
2. **The "prediction" is post hoc.** The F grouping (v9, 5 Dec) and Table 2 existed before the model was proposed.
   OUTLINE Step 3 lists the outcomes first and Step 4 then explains them.
3. **The draft contains a discriminating case and does not use it.** The EU uses the literacy frame (art. 4, L47–50,
   L408–411). EU law also gives a record and a remedy (GDPR arts. 15(3), 22(3); AI Act art. 86; L79–80, L610).
   Under RF §4's first test ("the frame stays, the omission goes"), this case favours the interest-and-compulsion
   account. The frame does not prevent record and recourse where law compels them.
4. **The draft also has the converse case.** Microsoft's Services Agreement and Product Terms (L539–545, L615–618)
   withhold recourse from the third person in texts that contain no literacy talk. That fits the interest rival.
5. **Several of the voices' own justifications are employability claims**: "an AI-ready workforce" (L47, L326),
   "skill up and empower workers" (L327). RF §4 says coding those justifications separates the human-capital rival
   from the frame. The draft's own quotations lean toward human capital.
6. **The literacy model's scope.**
   - Slot 5.1 takes Street's "autonomous model" (a "technical and neutral skill") as the model literacy was spread
     on (L670–674). Several historical failures were not cases of competence treated as neutral skill. The 1543 Act
     forbade reading by rank (L473–476). The Stationers controlled what was printed (L421–423). Phule's Bhats
     "forbade the Shudras ... any access to learning" (L295–297). These are withholding as power.
   - So the autonomous model fits the twentieth-century campaigns (EWLP L311–317, Dakar L359–365) far better than
     F1, F2, F5 or F7 **[G1]**.
   - If the model does not explain the historical failures, it cannot be "the same model" carried forward to
     explain their recurrence.
7. **Slot 5.3 and the deployer.**
   - Slot 5.3 says the system "decides what neither party wrote" (L683–684).
   - The draft also says the deployer "should be able to independently determine what a model can access and what
     actions it can take" (P17, L436–437, L784–785), and the held text calls that the envelope the deployer sets.
   - On the draft's own evidence, one party (the deployer) writes the limits of what the system may decide. The
     literacy picture (one party writes, the other must read) then fits better than Slot 5.3 allows **[G1]**.

**What evidence would discriminate** (from RF §4, applied to this draft):
- *Frame versus firms' interests.* Find voices that use "AI literacy" but are compelled to give a record or
  recourse (EU law), and voices without literacy talk that still withhold them (terms of service). If the omission
  follows cost and compulsion rather than vocabulary, interests win. On the draft's own material, both cases point
  to interests.
- *Frame versus states' substitution.* Compare jurisdictions by industrial stake. RF did not check this.
- *Frame versus human capital.* Code each voice's justification as access or understanding (frame) or as
  employability or productivity (human capital). This has not been done. The quotations already in the draft lean
  toward human capital.
- *Frame versus capability limits.* Purview shows the record already exists for the deployer (L507–509). A record
  that is cheap to give and still withheld counts against capability. The draft has this evidence, and it
  eliminates the capability rival for the record.
- *Frame versus path dependence.* Timing: do late entrants copy early programmes? This has not been done.

**The strongest claim the evidence supports, as a proposition [G1]:**

> Among the voices read, the goods handed out (tool, training, credential) are those an "AI literacy" frame names,
> and the goods withheld from the affected person (control, record, recourse) are given only where law compels
> them; the frame accompanies and describes this allocation but is not shown to cause it, and deployers' and
> states' interests predict the same pattern.

A narrower causal form the evidence could reach with one more step: where a voice frames distribution as "AI
literacy", the remedy it offers the affected person is training or information rather than a record or recourse.
That is a claim about content, not cause. Coding Table 1 rows by frame would check it.

---

## 5. R1–R5: does each answer its failures and follow from algorithmacy?

OUTLINE_v9 mapping (L173): F1 R2; F2 R4; F3 R1; F4 R3; F5 R2, R4; F6 R4, R5; F7 R3; F8 R1, R2.

**Preliminary [G1].** F1 and F2 do not recur (L650), yet they receive R2 and R4. Remedies for failures the paper says
are not repeated need a reason, for example prevention.

| Remedy | Answers its mapped failures? | Facet verdict | Follows from algorithmacy (L128–130), or generic? **[G1]** |
|---|---|---|---|
| **R1** Move the work into the system (F3, F8) | **F8b, yes:** it reduces the understanding the notice demands. **F8a, no:** moving work does not give her a record. **F8c, partly:** less demanded means less ground for blame, but F8c does not recur. **F3, weakly:** F3 concerns whose ends the teaching serves (L311–317, L337–339), and R1 does not change who sets those ends. | RW §4: **narrows.** It supports moving work for checks and defaults (Radley, Jachimowicz), but taking work over deskills (Bastani −17%, Budzyń 28.4% → 22.4%), and a human final check over a better system does worse (Vaccaro). Koppel: moving work moves the errors into the design, "an argument for regulating design (R2)". | Mostly generic human-factors practice (Bainbridge, CPOE). It reduces the competence demanded. It does not address the relation between the parties. Moving work "into the system" moves it to the party that holds custody (F5) and the middleman (F6), so R1 alone strengthens two failures the paper says recur. R1 needs R2 to be safe. |
| **R2** Regulate the design, not the reader (F1, F5, F8) | **F8b, yes.** **F1, only through discretion** (RD §5). **F5, no:** "Nothing found on F5 (custody of the medium)" (RD §5). | RD: **narrows.** EU unfair-terms law regulates the document *against a benchmark reader* ("average consumer", Kásler para. 74). It does not drop the reader. Plain-language rewording has weak effects (Masson and Waldron; Ben-Shahar and Chilton; Martinez). Product and structure regulation holds (Persson; Van Hove para. 48). | Its precedents regulate *drafted texts* in a two-party contract. Slot 5.3's diagnosis is that under algorithmacy no one drafts the decision ("neither party wrote", L683–684). Either R2 regulates the envelope the deployer *does* write, which concedes point 7 of §4, or its precedents do not reach the case. This is the remedy most open to the charge that it is the literacy model's remedy (better texts). |
| **R3** Measure what people can do where the system acts on them (F4, F7) | **F4, yes:** it is the inverse of F4b and corrects F4a's promise. **F7, no:** measuring ability does not remove price tiering. At most it would reveal unequal outcomes by tier, and the draft does not say so. | RM: **supported in direction, narrowed in reach.** Self-report does not track ability (Markus r = .04; Fernandes r = −.06 to .12). 13 of 16 scales are self-report (Lintner). "None of the ten sources measures ability in situ", so the "where the system acts" clause is UNSUPPORTED (RM §4). Cut-offs are policy choices (Sticht pp. 26–27). | It measures the person's competence, which is the literacy model's object (individual skill, Slot 5.1). It follows from algorithmacy only if it measures the arrangement: whether the person *could* contest, stop or obtain a record. The slot wording ("what people can do") keeps the focus on the person. |
| **R4** The sponsor who profits owes scaffolding (F2, F5, F6) | **F2:** answers a failure that does not recur. **F5, no:** scaffolding does not return custody. **F6, contradicts:** F6 condemns the arrangement in which "The firm that sells the tool teaches its use, sets the test and issues the credential" (L462–463). R4 assigns teaching to that firm. | RP: **narrowed and contested.** Profit alone grounds no duty in any carded source. Created dependency does (Helberger 2022, p. 196), and so does benefit from injustice (Duus-Otterström, p. 1067). Seller-supplied literacy and certification are read as capture (Kerssens 2024 on Microsoft's certification ladder, pp. 69–70; Luchs 2023). Fading is rare and made no measured difference (Belland 2017). The RER article does not carry the quoted definition (RP §4). | It is a teaching remedy, the response Slot 5.1 attributes to the literacy model (competence "delivered by ... teaching"). Brandt's sponsorship (L92–94) is literacy-era theory. So R4 follows from the literacy precedent, not from algorithmacy's triad. To escape F6, R4 needs a condition separating owed scaffolding from seller training, for example "funded by the sponsor, delivered by someone independent of it" (the VRA s. 208 logic in the held text, L759–762). |
| **R5** Teach at the moment of delegation (F6) | **F6, partly:** the Riedl and Desai "agentic loyalty problem" supports the diagnosis (RG §F6). The remedy reaches the person who *delegates* to her own agent (Busch p. 1381, "when the consumer deploys the AI agent"). | RG: **narrows.** The location (the moment of delegation) is supported. The means (teaching) is contested: what helps is system-supplied information (Spitzer), defaults (Jachimowicz d = 0.68), a no-delegation option (Köbis), and legal rules (Riedl and Desai). "No peer-reviewed journal article was found that tests teaching a consumer at the moment she configures an AI agent." | **It addresses a different person.** §1 defines the affected person as the one the deployer's system acts on: "She is not the deployer's employee who instructs the system, and she is not a user" (L138–139). R5's figure is a principal who instructs her own agent. A2 R235 makes the same point for AP2: its receipts serve "the user who sends the agent", not "a third person whom a deployer's agent acts on". OUTLINE calls R5 "the case literacy never faced" (L159), so it has no historical correction behind it. That breaks the method of L183 ("the corrections show that the other course was open at the time"). |

**Overlaps and subsumption [G1].**
- **R1 and R2.** If R2 regulates product design (the reading RD and RW both support), it includes the decision about
  which work the system takes over. Koppel and Bastani show the R1 decision must itself be regulated. R1 is then a
  design rule R2 enforces.
- **R5 and R1/R2.** RG's evidence turns R5 into design at the moment of delegation: defaults, a no-delegation option,
  information supplied with the choice. That is R1 or R2 applied to one moment. Only the "teach" verb keeps R5
  separate, and that is the part the evidence contests.
- **R3 and the held v8 Table 3.** R3 restates the v8 "measure" clause (L754) and adds nothing about the five goods.
- **R4 against R1.** R1 moves the work away from the person, and R4 makes the sponsor teach the person to do it. The
  two pull in opposite directions unless R4 is limited to the work R1 cannot move. RW §4 supplies that list
  ("Work the person must still do or learn").
- **Coverage gap.** The held v8 duties (a record owed to the affected person, a reader she chooses, a declared
  envelope that binds toward her, a route around the agent; L753–757) answer F8a and recourse directly. None of
  R1–R5 gives the affected person a record or a remedy. Yet the abstract, Table 1 and the central finding (L27,
  L79, L610) still turn on record and recourse. The remedies no longer answer the paper's central finding.

---

## 6. Internal consistency

1. **The five goods against the author's ruling.** OUTLINE_v9 L6–7: the author "rejected control, record and
   recourse ('idiotic and derivative')". DRAFT_v9 keeps them as the frame of the abstract (L26–28), the
   introduction (L76–81), §1 (L155–159), Table 1, §4 (L608–610) and the conclusion (L976–978). R1–R5 are not
   organized by them. The author must decide whether the five goods stay. If they go, the central finding must be
   restated.
2. **The central finding, stated three ways** (A1 R003/R023):
   - L27: "only law gives the person a system acts on an enforceable record or remedy".
   - L79: "only European Union law gives", which counts EU law among the fifteen voices.
   - L610: "No row gives ... European Union law, outside the Article 4 row, does", which places EU law outside the
     voices.

   The abstract says "only law", which would also cover Korea's art. 3(2) entitlement under the 5 Dec "on her
   behalf" reading. A2 R188: a complaint route leads to a correction order and then a fine. "Enforceable" is used
   without a definition in the text (only in the comment at L84–85).
3. **Fifteen voices against fourteen.** L26, L78, L306 and L569 say fifteen. Table 1 has fourteen distinct voices
   and no Hassabis row (A1 R002; A2 R180).
4. **Which failures recur.** §4 says F3–F7. Slot 5.4 says F3–F8. The abstract and conclusion name five errors. The
   introduction names "two places" (L114–115). See §3.
5. **The gate.**
   - The introduction says "The gate is not repeated" (L115–116), §4 says "The gate does not repeat" (L650), and
     the conclusion says "The gate has not returned" (L977–978).
   - Against that, §3 says "An agent now stands where the registrar stood" (L268) and "Where a gate exists, it
     stands between the person and a decision about her" (L275–276). §7.1 says the brake shares the condemned
     property: "power with no standard the person can see, no record she holds and no review she can seek"
     (L826–827).
   - The draft keeps the gate on the *tool* and the gate at the *decision* apart only in §3 and §7.1. The
     recurrence verdicts and Slot 5.4 treat F1 as wholly absent.
6. **"Duties" against "remedies", and who can act.**
   - The abstract promises "five duties for those who build, deploy and fund AI, marking which need law"
     (L29–30). §6 has "five remedies", and R2 is addressed to regulators. The marking of which need law survives
     only in held v8 text (L771–778).
   - The conclusion says "A deployer can begin each of the remedies in Section 6 in its own design" (L991). R2
     (regulate) and R3 (where public money sets the measure, L777–778) cannot be begun by a deployer.
7. **The fifth objection.** The reply says "the duties move work and records toward the person, not choices away
   from her" (L960–961). R1 moves work *into the system*, away from the person, and no R gives records. The reply
   answers the v8 duties, not R1–R5.
8. **The eighth objection.** "Section 6 marks where design stops and law must act" (L972). Only the held v8 text
   does this (L771–778, L816–817).
9. **The source of the remedies.** The abstract says "From literacy's corrections I derive" (L29), and L183 says the
   corrections show the other course was open. R1 (Bainbridge), R4 (Belland, Helberger) and R5 (Busch) are not
   literacy's corrections. R2 (plain-language law) and R3 (IALS) are, in part. The held v8 precedents (Easton, VRA
   s. 208, the 1883 affidavit rule, *Jones v. Meehan*) were literacy's corrections and are now held outside R1–R5.
10. **Who holds the controls.** L658 says "every control it moves outside the model goes to the deployer", and L663
    and L984 say "every control". Microsoft keeps a suspension power (A2 R193), and EU law gives the person some
    controls (L610).
11. **The second objection.** It relies on "Table 1 shows they do not differ" between deployers (L932–934). Table 1
    lists suppliers, states and IGOs, not deployers a customer could leave (A2 R282).
12. **F8c.** The prose says "No voice I read blames people without the competence" (L563–564). Table 2 lists two
    "in part" voices (L643).
13. **"Class".** The abstract's "protection priced by class" (L29) and the conclusion's "protection priced by tier"
    (L979) use two words for the same claim. "Class" invites the F7 equivocation (§2).
14. **Section 1's open call** (L159–161, whether algorithmacy is handed out or demanded) decides whether R4 and R5
    (teaching) or R1 and R2 (reducing the demand) follow from the definition. The remedies section is written as if
    both answers held.

---

## 7. The ten weakest links, ranked

| # | Location | The gap | What would close it |
|---|---|---|---|
| 1 | Slot 5.4 (L692–696); intro L115–116 | The causal claim (the frame causes the pattern) does not discriminate from rivals. Every rival in RF predicts F3–F8. The draft's own cause for F1's absence is cheapness, not the frame. The EU (frame plus law-given record) is a case against frame sufficiency. | *Narrower claim:* the frame accompanies and describes the allocation (the proposition in §4). Or *evidence:* code the voices' justifications, and compare frame users who are and are not compelled by law. The causal wording is the author's call 3. |
| 2 | L649–650, L115, L977 against L268–276, L826–827 | F1 is counted as not recurring, yet §3 and §7.1 argue that the agent at the decision shares the gate's condemned property. Slot 5.4's prediction needs F1 to be absent. | *Decision:* split F1a into a gate on the tool (absent) and a gate at the decision (in part, recurring), and revise the prediction. Or drop the agent-as-registrar paragraph. |
| 3 | §4 L649; Slot 5.4 L693; abstract L28–29; conclusion L978–980 | The "repeated" rule is unstated and inconsistently applied. F8b has a "Made by" voice but is excluded at L649. Four versions of the list. | *Decision:* state the rule (Rule A at the failure level gives F3–F8), then align the abstract, intro, §4, conclusion and Slot 5.4 (call 2). |
| 4 | L27, L76–81, L155–159, Table 1, L608–610, L976–978 against OUTLINE_v9 L6–7 | The five goods (control, record, recourse) still frame the central finding, which the author rejected on 5 Dec. R1–R5 do not answer it. The finding is also stated three incompatible ways. | *Decision:* keep the goods and give them a remedy (restore the held record/reader/envelope duties into R1–R5), or drop them and restate the finding as the recurrence pattern. Either way, one statement of "only law" and of "enforceable". |
| 5 | R4 (L729–735) against F6 (L462–463) | R4 assigns teaching to the profiting seller, which is the arrangement F6 condemns. Profit grounds no duty in the sources (RP). Seller scaffolding is read as capture (Kerssens; Luchs). | *Narrower claim:* the sponsor funds scaffolding delivered by a party independent of it, with the duty grounded in created dependency (Helberger 2022, p. 196). The VRA s. 208 exclusion in the held text is the precedent. |
| 6 | R5 (L737–740) against §1 L136–139 | R5 serves the principal who delegates to her own agent, not the affected person the paper defines. Teaching at delegation is untested, and design is what is supported (RG). There is no literacy correction behind it. | *Decision:* recast R5 as design at the moment of delegation (merging it into R1/R2), or state which person it serves and why the paper's triad includes her. |
| 7 | Slot 5.3 (L682–684) against P17 (L436–437, L784–785); R2 (L715–721) | "A system decides what neither party wrote" conflicts with the draft's evidence that the deployer sets what the model may do. R2's precedents regulate drafted texts, which is the literacy model's remedy. | *Narrower claim:* the deployer writes the envelope, and the system decides within it unread by the person. R2 then regulates the envelope, and the held "declared envelope" text is its anchor. |
| 8 | Slot 5.1 (L670–675) | The "literacy model" (Street's autonomous model) fits the twentieth-century campaigns (EWLP, Dakar) but not the 1514, 1543, 1662 or Bhat cases, which were withholding as power. It cannot be the model whose recurrence explains F1, F2, F5 and F7. | *Narrower claim:* restrict the model to the campaign era and to F3 and F4. Or *evidence:* a source applying the autonomous model to early modern distribution. RF found Eynon 2020 for the digital case only. |
| 9 | §2 L196–212 against §3–§4; L221–225 | Bartha's second condition and the present-standard step are never run failure by failure. The republican limit rests on a misreading of Gädeke (A1 R057). Microsoft's A5.4 covers operators, not the affected person, and the 2022 Standard is superseded (A1 R048). So the one-off customer case has a thin present standard. | *Evidence and text:* one disanalogy check and one present standard per failure, perhaps as a Table 2 column. Restate the republican scope on Gädeke's structural test (p. 214). Cite the 2026 Transparency Report pp. 19–20. |
| 10 | F4a, Table 2 L636 against L368 | Five voices are listed as "Made by" an "oversold promise", while the prose says no pledge has failed and the historical test was a failed promise (itself judged against a later restated measure, L364). | *Decision:* move F4a's present cells to "in part", or define "oversold" for pledges not yet tested (calls 4 and 5 at L379–380). |

**Next in line (not ranked):**
- F7's price-versus-rank disanalogy, and the 1807 instance now lacking an objector (§2).
- F8a's borrowed objector (§2).
- Fifteen against fourteen voices (§6.3).
- The conclusion's "A deployer can begin each of the remedies" (§6.6).
- Objection 5's reply contradicting R1 (§6.7).
- The F2 partial form, repeated by the AI-ethics remedy yet counted as not repeated (§3).
