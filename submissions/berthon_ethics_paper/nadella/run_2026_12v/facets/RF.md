# Facet RF report (run_2026_12v, stage D)

Agent-drafted. The author has not reviewed it and none of the text is his.

Question: Section 5 says the failures recur because firms and states distribute AI on a "literacy model". (a) Critiques
of AI literacy as a frame; (b) rival explanations that do not depend on the frame, and what would tell each apart from
it; (c) novelty. Log: `RF.log.md`. Leads already checked by the lead were not re-carded.

## 1. Counts

| Read status | Cards |
|---|---|
| full-text (whole or the sections that matter) | 7: tallberg2024ai, radu2021steering, eynon2020becoming, huhta2026constituting, becker2025policies (author manuscript), bareis2021talking (OnlineFirst), pi2026push (arXiv; conference paper) |
| abstract only | 2: keep2010moving, wheelahan2022challenging |
| already carded, used here without a new card | oleart2026why, nama2026agentic, balan2026skills, shapiro2026metacognitive, rudin2019 |
| blocked, not carded | Allmann and Blank 2021; Weninger 2023; Buckingham 2006 (see section 6) |

Precheck, run on a copy in the scratchpad (nothing written to `verify/`): field checks ok on all 9 cards; sha256 match
9 of 9; 46 of 47 quotations located. The one miss (radu2021steering, abstract) is a soft hyphen at a line break; the
words were confirmed in a second extraction and the card says so.

## 2. Entries

| Citekey | Record verified by | Read | Type | Tags | Bearing |
|---|---|---|---|---|---|
| tallberg2024ai | Crossref | full | journal | rival; why; F3; F5 | contests (why); supports F3, F5 |
| radu2021steering | Crossref | full | journal | rival; why; F5 | contests (why); supports F5 |
| eynon2020becoming | Crossref | full (part) | journal | why; rival; F3; F7; programme | supports (why, F3); narrows (why) |
| huhta2026constituting | Crossref | full (part) | journal | rival; why; F8; programme | contests (why); narrows isomorphism rival; supports F8 |
| becker2025policies | Crossref | full (manuscript) | journal | rival; why; F8 | narrows (why); supports F8 |
| bareis2021talking | Crossref | full (part; OnlineFirst) | journal | rival; why | contests (why) weakly; narrows |
| pi2026push | OpenAlex | full pp. 1-11 (arXiv) | conference | rival; why; F8; counter | supports Slot 5.3; contests (why) on cause |
| keep2010moving | Crossref | abstract | journal | rival; why | contests (why) |
| wheelahan2022challenging | Crossref | abstract | journal | why; rival | narrows (why) |

## 3. What each Section 5 slot can rest on

| Slot (DRAFT_v9 line) | Cards | Verdict |
|---|---|---|
| 5.1 The literacy model (l. 670) | eynon2020becoming (full: digital-skills policy assumes competence suffices, set against literacy "as a social practice", pp. 147, 156); wheelahan2022challenging (abstract: individualism in skills policy); plus the lead's Street 2003, Graff 2013 | supports. Eynon is the journal anchor found for the autonomous/ideological contrast applied to digital competence. No journal article was reached that applies Street's "autonomous model" by name to AI literacy (Weninger 2023 does so for digital literacy; blocked). |
| 5.2 The voices use the model (l. 677) | eynon2020becoming (state programme run with Google, IBM, Cisco and others, p. 149); radu2021steering (states' strategies stress skills and talent, p. 186); carded oleart2026why (EU AI literacy shifts responsibility to citizens) and balan2026skills (Microsoft skilling) | supports for the state and Microsoft cases; the cards show the voices give skills, not that a literacy model is why |
| 5.3 Why the model does not fit (l. 682) | pi2026push (contesters with lawyers, regulators and coalitions still met resistance; outcomes turned on cost, sunk investment and enforcement, pp. 10-11) | supports: competence present, control and recourse still withheld |
| 5.4 Prediction and rivals (l. 692) | tallberg2024ai, radu2021steering, keep2010moving, huhta2026constituting, becker2025policies, bareis2021talking, wheelahan2022challenging; carded rudin2019 | contested: every rival below predicts the same F3-F8 pattern. The prediction "F1 and F2 do not recur, F3-F8 do" does not by itself favour the frame. |
| §4 "The errors that repeat" (l. 649) | becker2025policies (4 of 52 guidelines name any enforcement, p. 11); huhta2026constituting (accountability rhetorical, p. 9) | supports the recurrence of the record-and-recourse gap outside DRAFT_v9's voices |

## 4. Rivals and what would tell each apart from the frame

| Rival | Peer-reviewed statement found | Its prediction | What separates it from the literacy-model account |
|---|---|---|---|
| Political economy: firms' interests | tallberg2024ai (business wants fewer mandatory duties on records, oversight and liability, pp. 226, 229); huhta2026constituting (vagueness on accountability "a feature", p. 15); pi2026push (cost-benefit decides) | deployers give what is cheap or profitable (tool, product training) and withhold what binds them (record, control, recourse) | Cases where a deployer uses the literacy frame but is legally compelled to give record or recourse (the frame stays, the omission goes), or a deployer with no literacy talk that still withholds them. If the omission tracks cost and compulsion rather than vocabulary, the interest account wins. |
| Political economy: states' interests (substitution) | keep2010moving (skills policy as substitute for other measures, abstract); radu2021steering (ethics over rules and undefined roles chosen deliberately; state and industry interests aligned, pp. 178, 190-191); eynon2020becoming (commercial actors shape the narrow framing, pp. 150, 158) | states fund skills where binding duties on industry are politically costly | Compare jurisdictions: where the state's industrial stake is weak or rights law binds it, record and recourse duties should appear despite literacy talk (the run's law cards would show whether the EU's AI-literacy duty sits beside binding duties of record and oversight; not checked here). The frame account predicts the same omissions wherever the frame is used. |
| Ideas other than literacy: human capital theory | wheelahan2022challenging (abstract) | individualised, generic, trainable skills justified by employability | Code the voices' justifications: employability and productivity point to human capital theory; access, understanding and "literacy" point to the frame. |
| Institutional isomorphism | becker2025policies (news AI guidelines converge under uncertainty; causality not shown, p. 16); huhta2026constituting (convergence but little within-sector mimicry, pp. 3, 14) | sameness across organisations, fastest under uncertainty, whatever the content | Isomorphism explains why the voices look alike, not what they leave out; it could carry the literacy frame. Test: the content should follow the field's leaders; if leaders had copied a rights-and-recourse template, that would spread instead. Huhta's finding of little within-sector mimicry counts against isomorphism as the main driver for firms. |
| Path dependence / lock-in | bareis2021talking (inevitability narratives and funding start national paths, possible lock-in, p. 20); pi2026push (a system kept because of "prior investment", p. 11) | early choices persist; sunk investment resists change | Timing: programmes set early should persist and late entrants copy them; the frame account predicts the omission regardless of start date. Bareis's inevitability narrative may also be a cause of the frame (as `oleart2026why` argues), not a rival to it. Classic statements (Pierson 2000) were not opened. |
| Capability or cost limits | carded rudin2019 (interpretable models exist for high-stakes decisions); the lead's Burrell 2016 (opacity, including intrinsic opacity) | record and explanation are withheld because they cannot be given or cost too much | Where the record or a stop is technically trivial (a log, a human review) and still withheld, the capability account fails. Rudin argues against it for explanation; Burrell supports it in part (intrinsic opacity). Weakest rival for record and recourse, stronger for "understanding". |
| Regulatory capture | only conference papers found (Wei et al. 2024, AIES; Birhane et al. 2026, FAccT), not carded | weak or absent duties in law | A sub-case of the firms' interest rival operating through the state; same test. No journal article carded. |

## 5. Claims the sources contradict or narrow

- Slot 5.4's causal wording ("the literacy frame leads them to give what literacy gave"): no source shows the frame
  causing the omissions, and the interest sources predict the same pattern. Eynon (p. 158) and Oleart (carded) both
  make the frame partly a product of commercial interest. On present evidence the frame is best supported as the
  vocabulary through which interests are pursued, not as an independent cause. A causal claim would need one of the
  separating cases in section 4.
- Slot 5.4's test (F1, F2 do not recur; F3-F8 do): consistent with every rival, so it does not discriminate.
- Becker and Huhta narrow the "voices" claim: AI governance texts across sectors share the accountability gap, which
  suggests a field-wide pattern, not something specific to voices using the word "literacy".

## 6. Gaps and blocks

| Item | Why | Where a library user would find it |
|---|---|---|
| Wheelahan, Moodie and Doughney 2022 (full text) | bot checks at tandfonline.com and vuir.vu.edu.au; Melbourne repository script-only | British Journal of Sociology of Education 43(3) 475-494 |
| Keep and Mayhew 2010 (full text) | closed access | Work, Employment and Society 24(3) 565-577 |
| Allmann and Blank 2021 | bot check at tandfonline.com, no other copy | Information, Communication & Society 24(5) 633-648 |
| Weninger 2023, "Digital literacy as ideological practice" | no open copy | ELT Journal, doi 10.1093/elt/ccad001 |
| Buckingham 2006 | bot check at Idunn; other copy is a course upload of doubtful origin, not used | Nordic Journal of Digital Literacy 1(4) 263-277 |
| Pierson 2000; DiMaggio and Powell 1983 | not attempted (classic theory statements; cap); records not checked this run | records to be verified before any use |

## 7. Ranked rivals (strongest first)

1. **Political economy, firms' interests.** Journal evidence that business wants fewer duties on exactly the goods at
   issue (tallberg2024ai), firm texts that keep accountability vague on purpose (huhta2026constituting), and case
   evidence that recourse turns on cost and enforcement even when the person is competent (pi2026push). It predicts
   the whole F3-F8 pattern without the frame.
2. **Political economy, states' substitution and alignment.** Skills as a cheap substitute for binding measures
   (keep2010moving, abstract), deliberate soft governance aligned with industry (radu2021steering), commercial actors
   shaping the skills frame itself (eynon2020becoming). Strong, and it can absorb the frame as its instrument.
3. **Human capital theory as the operative idea.** An idea-based rival with the same structure as the frame account
   (wheelahan2022challenging, abstract only), separable by coding the voices' justifications.
4. **Institutional isomorphism.** Explains sameness across voices, not the content withheld; Huhta finds little
   within-sector mimicry.
5. **Path dependence.** Plausible (sunk investment, early national paths), but the journal statement found
   (bareis2021talking) asserts lock-in without measuring it and may sit upstream of the frame.
6. **Capability or cost limits.** Weakest for record, stop and recourse, which are cheap where withheld; some force
   for explanation (Burrell's intrinsic opacity), against which rudin2019 argues.

## 8. Novelty verdict

I found no peer-reviewed work, in Consensus, Crossref and the run's card index (searches of 5 Dec 2026, log rows 2-11
and 27), that explains why AI distribution failures recur by a literacy model carried over from literacy's history,
or that predicts which literacy failures recur and which do not. The nearest are already carded:

- `oleart2026why` (journal): EU AI-literacy policy shifts responsibility from platforms to citizens and suits Big
  Tech; no historical analogue; claims legitimisation, not cause.
- `nama2026agentic` (journal correspondence): agentic AI makes user-side literacy insufficient; the deployer incurs the
  debt and the user pays; names "institutional path dependence"; no history.
- `balan2026skills` (journal): Microsoft's skilling as product entrenchment; one colonial-education analogy.
- Lund and Teel 2026 (conference, already in the draft) and `eynon2020becoming` (journal, 2020) make the
  individual-skill critique of the frame.

Verdict: the critique of the frame (AI literacy individualises and suits the firms) is published and should be
cited as prior work; the historical "why" (literacy's distribution errors as a model that predicts which failures
recur) appears open. The open part is also the part the rivals in section 7 contest most, so its novelty rests on
showing the frame does work the interest accounts do not.
