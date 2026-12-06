# FABLE_READ_D1: the Fable read of facet D1 (diffusion and counter-evidence)

*Agent-written (Fable reader, sitting D1, Claude, 2-3 Dec 2026). The author has not reviewed it and none of the text
is his. Nothing here is written for the manuscript. The reader drafted and verified none of these cards.*

## How each card was read

- I recomputed the sha256 of the file at `local_path` for all ten cards and compared it with the card (all ten
  match; command: `shasum -a 256 <local_path>`).
- I opened the saved text of the source at every locator the card cites and read the passage around each
  quotation. "Exact" means the words and punctuation match the saved file after line breaks and line-end hyphens
  are joined.
- I read the opening, the close and the sections the Summary describes, to test the Summary, the receiving-end
  line and the bearing.
- Every number was looked up at the page or table the card names. Every derived figure was recomputed with a
  command; the commands and their output are under "Commands" below the table.
- I read the verifier's row in `VERIFY_V-2.md` after my own read of the source, and settled each FIX and
  OVERSTATED against the source, not against the row.
- Anything I could not check is marked UNVERIFIED on the card and in the row.
- No git command was run. Only the ten D1 cards and this file were written.

## Rows

| citekey | verdict | passages opened (locators) | what changed and why | for the author's eye |
|---|---|---|---|---|
| desimone2025from | corrected | `wps11125.txt` (sha256 of the PDF matches): cover, abstract page, title page and its two notes; printed pp. 2-23 read whole (page footers confirm each locator); Tables 1-4 (printed pp. 29-32), Table 8 (p. 36), Table 10 (p. 38), Table 11 (p. 39), Table 12 (p. 40); `pdfinfo` on the PDF (51 pages, modified 12 Dec 2025). All 21 quotations exact at the printed page given. Every number matches Tables 2, 3, 4 and 10 and the text; all computed figures recomputed (command 1). | (1) Bearing rewritten: the first sentence claimed "experimental evidence that instruction and guidance around the tool, not the tool handed over, produced the gain". The trial sets the whole package against no programme and has no separating arm (p. 20). The bearing now says the package beat no programme, that the trial does not show which part did the work, and that the card is not evidence for guidance over tool. (2) The verifier's replacement wording was not taken as written: it calls "guidance and not the tool" the authors' interpretation, but p. 21 says "the intervention as a whole" drives the results. (3) Summary: "not to the tool alone" (the drafter's gloss) replaced by the authors' two claims, pp. 21-22. (4) Interested-source line: "World Bank colleagues supported (title-page note)" is not in the note, which gives no affiliation for the three people thanked for support; replaced by "our pilot program" (p. 18) and what the note says. (5) Two notes reworded to the page ("only the treated were taught"; "a third of the treated"). (6) Table 11 added: after reweighting for attrition the school-exam effect is 0.134 (SE 0.059), against the 0.206 the card leaned on. `pages_read` now names Tables 8 and 11. | Verifier: OVERSTATED, agreed on the fault, corrected further. BEARING CHANGED MATERIALLY: the card no longer supports a claim that instruction, not the tool, produced the gain. It supports only "a guided package beat nothing". The `correction` tag now rests on the programme's design as described, not on a tested effect; the lead may prefer to drop the tag. |
| otis2025uneven | corrected | `osf_v3.txt` (sha256 of the PDF matches): p. 1 (title, abstract, funding note); pp. 2-4 (introduction); pp. 9-13 (sample, training, treatment, control); pp. 14-19 (index, estimation, §4.1-§4.3, opening of §5 and §5.1); pp. 31-37 (§5.6, discussion, limitations, implications) read whole; Table 1 (p. 52). Page footers confirm each locator. All 20 quotations exact. Text figures and Table 1 match the card; money figures and sample sums recomputed (command 2). | (1) Bearing, E13: "the benefit went to those already ahead" stated a suggestive result (0.16 sd, p = 0.07, CI -0.02 to 0.33, p. 17; "might have benefited", p. 35) as fact. Replaced with the verifier's wording, which I confirmed. (2) Bearing, E4: limited to what the design shows. The study has no arm with more instruction, so it does not show that instruction would have prevented the loss (pp. 34-35). The verifier let "with experimental evidence" stand for E4; I narrowed it, for the same reason as on desimone2025from. (3) Contrast with brynjolfsson2025generative: now says the two studies split on different measures and that the open-ended/well-defined contrast is the authors' (p. 31). (4) Note on education: the 10% without college is the whole sample (p. 9), not the low performers; reworded. (5) "The training tested" reworded: it was given to all treated owners and not varied; the control group had a similar short training (p. 10). (6) Mechanism note now carries the authors' hedge (p. 34). (7) Receiving-end line: added that the researchers hold the full record of interactions (p. 34), as the verifier suggested. (8) Cross-reference to Brynjolfsson et al. now in their words ("limited or even negative effects"). (9) `diffusion` tag: given a sentence and marked thin (uptake: 275 engaged, 47 never asked, p. 19). | Verifier: OVERSTATED, agreed and extended. The harm to low performers and the low-high difference are the firm results; the gain to high performers is not. BEARING NARROWED on E4. The lead may wish to drop `diffusion`: the card is about who benefits, not who adopts. §5.1-§5.5 (the mechanism analysis) remain unread; the mechanism is carried from the introduction and discussion only. |
| brynjolfsson2025generative | corrected | `arxiv_2304.11771.txt` (sha256 of the PDF matches): title page and abstract; printed pp. 1-5; pp. 10-22; pp. 24-26 (§5.2, outages; not in the drafter's pages); pp. 34-36 (conclusion) read whole; Table 2 (p. 55), Table 3 (p. 56), Table A.6 (p. 84); reference list entry for Otis et al. Page footers confirm each locator. All 21 quotations exact against the arXiv copy. Six intervals recomputed (command 3). Crossref record for the QJE article fetched (generic client) to compare the abstract. | (1) Bearing: "the best-identified workplace study" removed; the source makes no ranking and the design is a staggered rollout, not randomised (pp. 12, 15). Verifier's wording taken and confirmed. (2) Bearing: "finds the workers learning from the tool" narrowed to the authors' claim (pp. 22, 34) with their caution that the outage estimates are noisy and outages not random (pp. 25-26). (3) Pay note: the card dropped the first half of the sentence (managers "believed that workers may have received higher performance pay", p. 35); now quoted in full. (4) 12% quotation: condition (inelastic demand) and the opposite case added (p. 35). (5) Learning quotation extended to start at "we provide evidence that". (6) "did harm" replaced by "limited or even negative effects" (pp. 34-35). (7) Summary: "most of them in the Philippines" corrected to 89% outside the US, mainly in the Philippines (p. 13). (8) Robustness locator corrected to pp. 15 and 18. (9) Note added on the published abstract's different punctuation and extra sentence. | Verifier: OVERSTATED, agreed on all three points. The version of record (QJE 140(2), 889-942) is UNVERIFIED beyond the abstract: the publisher blocked the generic client. Any figure used in the manuscript should be checked there; a library fetch is needed. §5.3-§6 remain unread. |
| chatterji2025how | corrected | `w34255.txt` (sha256 of the PDF matches): title page (status, disclosure, copyright), abstract page (affiliations); printed pp. 1-3 (introduction, fn 1, Table 1), p. 8 (§3.3 matched sample), pp. 10-12 (§4, fn 20, opening of §5), p. 17 (the 11%), pp. 25-28 (§6 opening, names, age, countries, education), pp. 30-32 (Figure 22 note, occupation), p. 36 (conclusion). Page footers confirm each locator. All 18 quotations exact; Table 1 shares recomputed (command 5). Cross-card figures checked in the other cards' saved sources: Liu and Wang printed pp. 17 and 45; Bick et al. printed p. 15; Microsoft report p. 5. | (1) Bearing: "a gender gap that closed without a programme" replaced by the verifier's wording, confirmed at pp. 3, 25 and 36 (the authors write "likely" and "may have"; no page read names a programme or a cause). (2) Bearing: the counter-case stays at full strength; the tenth-of-adults figure now carries the accounts caveat (fn 20); the income clause now names the $10,000-40,000 band, the measure and the single chart (p. 27). (3) "Narrows E14" reworded to "Bears on E14": the clause describes a measurement limit and narrows nothing. (4) Four key facts added: the p. 10 sentence giving the count from the paper's own Figure 3; the two hedged gender sentences; the authors' statement that they confirm the earlier pattern by sex, age and education (p. 25); the title-page disclosure of undisclosed "additional relationships". (5) Corroboration by liu2026who narrowed: its data end in March 2024, before this paper's May 2024 to May 2025 comparison, and it measures traffic share. (6) Shared author noted: David J. Deming is on this paper and on bick2024rapid. | Verifier: OVERSTATED, agreed and extended. BEARING CHANGED in one clause (gender). The paper says both that the gender gap has likely closed (pp. 3, 36) and that it confirms men use generative AI more (p. 25); the card now records both. §2, §5 (apart from pp. 12 and 17) and the appendices remain unread. The lead should decide whether "Bears on E14" is the reading the drafter meant by "Narrows E14". |
| bick2024rapid | corrected | `w32966.txt` (sha256 of the PDF matches): title page (dates, disclaimer, funding), abstract page (affiliations); printed pp. 1-20 read whole (page footers confirm each locator); Figure 2 note (p. 11); footnote 11 (p. 13). All 24 quotations exact. Numbers: 39.6 = 9.2 + 23.1 + 7.3 (command 6); 26.5; N 9,742 and 6,951; 25 against 27; 40 against 20; 7.5 and 6 points; 43, 42, 41; 58, 15, 17; Pew 27 against 29; start years 1981, 1995, 2022 and the 1977 alternative. Cross-reference to microsoft2026global checked there (28.3% at report pp. 3 and 14; 90-minute floor at Misra et al. p. 3). | (1) Summary: "which the authors attribute to use outside work and to low cost" dropped a hedge. The non-work point is flat ("is driven by non-work adoption", p. 14); the cost point is "could be due to" (p. 2) and "one likely factor" (p. 14). Summary reworded and the two hedged sentences added as a key fact. (2) Independence note: David J. Deming is an author of this paper and of chatterji2025how (written with OpenAI staff), so the card that corroborates the firm's paper shares an author with it. Stated on the card. (3) Bearing: "adoption outran" now "overall adoption outran". | Verifier: VERIFIED. I agree on every quotation and number; the three changes are to paraphrase and labelling, and the bearing is unchanged in substance. The shared author matters for how the manuscript presents this survey as the independent check on the OpenAI paper. §4.1 onward (exposure, intensity, time savings) remains unread, so the abstract's 1.4% time-savings figure is not on the card and should not be cited from it. |
| microsoft2026global | corrected | `report_flow.txt` and `report.txt` (sha256 of the PDF matches): pp. 1-18 read whole; pp. 4, 6 and 14-17 also in `pdftotext -layout` form for the ranking and the appendix table; `pdfinfo` (author Microsoft, created 8 Jan 2026, 18 pp.). Technical paper `D1/misra2025measuring/arxiv_2511.02781.txt`: pp. 1-5, 8, 9, 11, 12. All 16 original quotations exact at the page given; the four added from the report are exact (pp. 3, 10, 11). Appendix parsed row by row and every computed figure re-run (command 4). Slips confirmed (UAE 4.6% p. 4 against 4.50% pp. 6, 14; US 2.0% p. 4 against 2.10% p. 14; "In just three months", p. 7; "©2022", p. 18). | (1) Bearing, last clause: "which puts the barrier at connection, not competence" replaced by the verifier's wording, confirmed at Misra et al. pp. 8, 9, 11 (the paper contrasts access with demand, says AI is hard to use without basic digital skills, and asks for digital-literacy programmes). (2) Summary: "to have spread most in Africa" corrected; the report's strongest adoption is China, Russia, Iran, Cuba and Belarus (p. 3), with Africa at 2 to 4 times other regions (p. 10). (3) The report's own reasons for DeepSeek's spread added as a key fact and a note: restricted US services (p. 10) and promotion by Chinese firms with telecom partners (pp. 3, 11). The counter-case in the bearing now carries them. (4) Bearing: "use tracks national income" is no sentence of the report; now given to the technical paper's correlation (0.83, p. 11) and the North and South figures. (5) Corroboration: chatterji2025how removed (it states growth by income band, no levels); the liu2026who and anthropic2025economic figures stated after checking those sources. | Verifier: OVERSTATED, agreed and extended. BEARING CHANGED MATERIALLY in the counter-case: the report's technical paper does not set connection against competence, and the DeepSeek example comes with restriction and state-linked promotion attached. Four quotations in Critical notes are from the technical paper, which is in a different folder from `local_path`; they sit outside Key facts so that a re-run of the precheck does not report them missing. The report's references [3], [19], [20] (the DeepSeek sources) were not opened. |
| anthropic2025economic | corrected | `page.txt` (text of `page.html`; sha256 of `page.html` matches): header and date; Introduction, all paragraphs and sub-sections, notes 1-5; Chapter 1 overview, "Directive automation is accelerating", "Looking ahead", notes 1-5; Chapter 2 overview, "Total Claude usage is highest in the US", "Per capita usage…", "Zooming into leading and emerging countries…" with the five listed causes, "Geographic patterns in human-AI collaboration", Conclusion, notes 1-9; Chapter 3 overview, "Cost per task and substitution patterns across tasks", Conclusion, notes 1-14; Concluding remarks and its note; contributors and citation block. Not opened: the Chapter 1 task sections, the Chapter 2 United States and task-pattern sections past their first paragraph, the middle of Chapter 3, the figures. All 34 original quotations exact under the heading given; the nine added are exact. Every number matches; four ratios recomputed (command 7). | (1) Bearing: "the firm itself warns of divergence" given its condition (the verifier's suggested wording; the Introduction's sentence begins with "If", and the concluding remarks say the patterns "risk creating divergence" before their own "If"). (2) Bearing: "whole-task delegation is rising as models improve, which lowers what the user must do" replaced. The page offers three readings of the rise (better models; learning-by-doing; a changed user base) and chooses none; the inference about what the user must do was the drafter's. (3) Bearing: note 5 no longer hardened; it says AI "might" speed diffusion "to the extent that" it plays the skilled worker's part, and opens by citing the value of education in adapting to change (added as a key fact). (4) Price clause now carries "preliminary exploration" and note 11. (5) Cross-card: liu2026who's 0.538 is the baseline column with three controls, not "unconditional" (Liu and Wang, Table 3, printed p. 33); the Microsoft cross-reference restated from that report's p. 10. (6) Summary: the first of the introduction's three reasons for fast adoption (usefulness) restored. (7) Note: "around five years" for the internet is not stated in the pages of Bick et al. read. | Verifier: FIX (applied by V-2: the cut warning quotation), agreed. I went further on the bearing. BEARING CHANGED MATERIALLY in the counter-case: the card no longer says delegation is rising because models improve, nor that the firm endorses the tool standing in for the skilled worker. The drafter, the verifier and this reader are all Claude models made by the firm that wrote the source; a check by a reader with no such tie would be worth having on this card. The Gallup source for the 40% figure was not opened. |
| liu2026who | corrected | `wps10870.txt` (sha256 of the PDF matches; the August 2024 working paper, not the journal article): cover, abstract page, title page; printed pp. 2-11, 14-22 and 25-33 read whole; Table 2 (p. 24); Table 3 and its note (p. 33); Table 4 glanced at for the column layout only (p. 34); pp. 44-46 (conclusion). Page footers confirm each locator. All 21 original quotations exact at the page given; the seven added are exact. Table 3 read cell by cell: every coefficient and standard error on the card matches. Text figures match (82.5%; 209 of 218; 70% to 25%; 33, 48, 54, 52, 21, 52%; 0.91, 1.6, 5.3; 28 economies, 79%, 18%; 3.8%; under 1%). No derived figure on the card needed recomputing. | (1) Bearing, last clause: "income itself drops out … which locates the barrier in things a state can supply" asserted a cause; replaced, following the verifier, with the coefficients and the authors' own reading ("broken down into", p. 32) and the statement that the regressions identify no cause (the authors say so, p. 4). (2) New limit, not in the verifier's row: the Table 3 note says missing values of the added variables were imputed from GDP per capita and population, so part of the fall in the income coefficient is built in. Added as key fact and note. (3) "Young" qualified in the bearing: chatbot users' age profile is "closest to Google's" (p. 18). (4) Bearing now says literacy predicts Google traffic about as well as ChatGPT traffic (0.029 against 0.027); only English is specific. (5) Counter-case filled out from p. 27 (low-income share of chatbot traffic nearly three times their share of Google traffic). (6) Authors' causal disclaimer (p. 4) and their call for multilingual AI development (p. 46) added. (7) Cross-card wording on chatterji2025how corrected. (8) "UNVERIFIED against the version of record" written on the card. | Verifier: OVERSTATED, agreed and extended. BEARING CHANGED MATERIALLY in its last clause: the card no longer says the barrier lies in things a state can supply. The card's citekey, year, DOI and venue are the 2026 World Development article, which nobody in the run has opened; every figure is the 2024 working paper's. A library fetch of the article is needed before any figure is cited to it. §7, Tables 4 onward and the appendix (including Figure A3, which the new p. 27 quotation cites) remain unread. |
| barakat2016improving | corrected | `iiasa_submitted.txt` (sha256 of the PDF matches; the author's manuscript at IIASA, not the journal article): title page, abstract (ms p. 1), acknowledgements (p. 2); ms pp. 3-10 read whole; pp. 14-18 read whole, including footnote 5 (p. 16); p. 21 and its footnote 7; pp. 22-23; pp. 25-28 read whole; Table 1 rows for Bangladesh, Cambodia, Ethiopia, Indonesia, Kenya and Nepal (pp. 30-33); Supplementary Material, "Adult literacy programmes" (pp. 39-40); `iiasa_record.txt`. Page footers confirm each locator. All 20 original quotations exact at the manuscript page given; the seven added are exact. Table 1 values match the card; Nepal gains recomputed (command 8). | No quotation or number was wrong. The card under-reported what the paper says about adult programmes, so the last clause of the bearing ("Narrows any claim that adult literacy campaigns failed: the author refuses that conclusion") leaned one way. The author does refuse a "negative impact evaluation" (ms p. 25). He also says the result "confirms, on a more rigorous footing" the claim that programmes have contributed marginally to literacy rates (p. 25); that participation data "do not seem to allow the attribution of achieved literacy gains to participation" (p. 25); and that in Nepal, his strongest case, the cohort gain came mainly through more women with primary schooling (p. 15) and programme exposure accounts for about 2 of the 9 points (pp. 39-40; fn 5, p. 16). Bearing, Summary, five key facts and one note changed to carry both sides. One key fact added for `method`: the effect holds however literacy is measured (p. 27). | Verifier: VERIFIED. I agree on every quotation and number and still mark the card corrected, for completeness of the reading. The bearing's first two sentences are unchanged; its last clause is now two-sided. Everything is UNVERIFIED against the version of record (World Development 87, 242-257), which nobody in the run has opened; the supplementary analysis is flagged in the manuscript as attached for review and may not be in the article. The draft's "Barakat (2016, p. 3)" is a manuscript page (the verifier's warning stands). §2.2.2-§2.2.3, ms pp. 19-20, Figures 4-9 and the rest of Table 1 remain unread. |
| emberson2026plunging | corrected | `page.txt` (text of `page.html`; sha256 of `page.html` matches): title block, summary line, byline and date; Key takeaways; Overview; Previous work; Data (whole); Results, "Average rates of decline" (text to Table 1) and the first paragraphs of "Variation in the rate of cost decline"; Limitations (whole); Discussion and conclusion (whole); Updates; About the authors; citation block. Not opened: Modeling, On bootstrapping, Extracting estimates, the cells of Tables 1 and 2, Appendices A and B, the figures, the linked data. All 14 original quotations exact under the heading given; the three added are exact. Every number matches; term counts and conversions re-run (command 9). Outside the saved source: the issuer's transparency page, fetched with a generic client on 3 Dec 2026 (command 10), to test the verifier's proposed addition. | No quotation or number was wrong. (1) Source note: the issuer's ties to the vendors added as the verifier proposed; I confirmed every quoted string in my own fetch (funding and contracts with "large AI companies (e.g. Google)"; engagements with OpenAI, Google DeepMind, xAI and Anthropic; "We partnered with OpenAI to create the leading AI benchmark in mathematics"). FrontierMath, tiers 1-3, is one of the report's five benchmarks and the fastest-falling (53% a quarter). (2) Bearing: "so far as price is the barrier to entry it erodes quickly" assumed that the fall at the cost frontier reaches what a user pays; the report does not measure that and the authors say real users "do not reap quite the same savings" (Overview). Now stated as a condition. (3) Summary: slowing of the decline limited to three of five benchmarks ("not universal"); "does not study what users pay" corrected to consumer prices, since the costs are API prices or rented-hardware rates. (4) Two key facts added; "US Center" corrected to "federal Center … (CAISI)"; one of the four earlier estimates marked as the issuer's own. | Verifier: VERIFIED with one proposed addition, which I confirmed and applied. Bearing tightened, not reversed: the card still carries the price counter-case at full strength, with the unmeasured step named. The transparency page is not in the saved source folder (`D1/emberson2026plunging/`); my copy is in the session scratchpad and will not persist. The lead should save a copy beside the source if the note is to stay checkable. The modelling sections, tables and appendices remain unread, so no interval for the 47% figure is on the card. |

## Commands

All were run with `python3 -I` or a text tool. Nothing from a downloaded file was executed. `<D1>` stands for
`~/iit-playground/berthon_ethics_local/run_2026_12/D1`. Commands 1 to 3 were first run on 2 December 2026 and
re-run on 3 December 2026 for this section; the output shown is the re-run's and equals the first run's.

**Command 1 (desimone2025from).** Completion shares, 95% intervals (estimate ± 1.96 standard errors) and three
ratios, from the counts on printed p. 9 and Tables 2, 3, 4, 8 and 11.

```
python3 -I -c "
ci=lambda b,s:(round(b-1.96*s,3),round(b+1.96*s,3))
print(round(100*422/657,2), round(100*337/671,2), round(100*422/657-100*337/671,2), round(100*654/1328,2), 422+337)
for n,b,s in [('total',0.310,0.068),('IRT',0.263,0.068),('third-term',0.206,0.067),('English',0.238,0.068),('digital',0.139,0.076),('AI',0.309,0.077),('female x T',0.420,0.188),('prior x T',0.151,0.072),('SES x T',0.113,0.047),('excl. Idia',0.156,0.085),('IPW third-term',0.134,0.059)]: print(n,b,ci(b,s))
print(round(0.156/0.085,2), round(0.156/0.310,3), round(100*219/657,1))"
64.23 50.22 14.01 49.25 759
total 0.31 (0.177, 0.443)
IRT 0.263 (0.13, 0.396)
third-term 0.206 (0.075, 0.337)
English 0.238 (0.105, 0.371)
digital 0.139 (-0.01, 0.288)
AI 0.309 (0.158, 0.46)
female x T 0.42 (0.052, 0.788)
prior x T 0.151 (0.01, 0.292)
SES x T 0.113 (0.021, 0.205)
excl. Idia 0.156 (-0.011, 0.323)
IPW third-term 0.134 (0.018, 0.25)
1.84 0.503 33.3
```

**Command 2 (otis2025uneven).** Money figures and sample sums.

```
python3 -I -c "print(round(59353*0.08), round(4748/51392*100,1), round(59353*0.16), round(9496/51392*100,1), 1251+1263, 275+47, round(0.23/0.09,2))"
4748 9.2 9496 18.5 2514 322 2.56
```

**Command 3 (brynjolfsson2025generative).** 95% intervals from Tables 2, 3 and A.6, and the two percentages. The
authors print 15.2% and 23.9%; the difference is rounding in the base. The second command reads the Crossref
record for the published article, fetched on 2 December 2026 with
`curl -s -m 30 -A "card-check/1.0" https://api.crossref.org/works/10.1093/qje/qjae044` and saved in the session
scratchpad as `qje.json`.

```
python3 -I -c "
ci=lambda b,s:(round(b-1.96*s,3),round(b+1.96*s,3))
for n,b,s in [('overall',0.301,0.0329),('Q1',0.527,0.049),('Q5',0.015,0.065),('under 1 month',0.707,0.067),('over 12 months',0.028,0.059),('resolution rate',0.0132,0.00882)]: print(n,b,ci(b,s))
print(round(100*0.301/1.97,1), round(100*0.469/1.97,1))"
overall 0.301 (0.237, 0.365)
Q1 0.527 (0.431, 0.623)
Q5 0.015 (-0.112, 0.142)
under 1 month 0.707 (0.576, 0.838)
over 12 months 0.028 (-0.088, 0.144)
resolution rate 0.0132 (-0.004, 0.03)
15.3 23.8

python3 -I -c "
import json,sys
m=json.load(open(sys.argv[1]))['message']
print(m.get('container-title'), m.get('volume'), m.get('issue'), m.get('page'), m.get('published',{}).get('date-parts'), 'abstract chars', len(m.get('abstract','')))" qje.json
['The Quarterly Journal of Economics'] 140 2 889-942 [[2025, 2, 4]] abstract chars 1173
```

**Command 4 (microsoft2026global).** The appendix table parsed row by row from the layout text, and the p. 2
table. The script is given in full because the scratchpad copy will not persist.

```
python3 -I ms_table.py <D1>/microsoft2026global/report.txt
rows 147
highest ('United Arab Emirates', 59.4, 64.0, 4.5) lowest ('Cambodia', 4.6, 5.1, 0.5) ratio 12.55 lowest-as-fraction 1/12.5
>=30: 18  <10: 55
pairs shared by >=3 rows: [((8.7, 9.3), 12), ((6.4, 6.8), 8), ((7.0, 7.8), 5), ((8.9, 9.7), 4), ((8.3, 9.0), 4), ((5.1, 5.6), 3)] rows in them 36
falls: [('Jamaica', 22.2, 22.1, -0.1), ('Ukraine', 9.1, 9.0, -0.1)]
[('United States', 26.3, 28.3, 2.1)]
[('China', 15.4, 16.3, 0.9)]
[('India', 14.2, 15.7, 1.4)]
[('Nigeria', 8.7, 9.3, 0.6)]
[('Kenya', 7.8, 8.1, 0.3)]
[('Ethiopia', 6.4, 6.8, 0.4)]
[('Tanzania', 6.4, 6.8, 0.4)]
[('Uganda', 6.4, 6.8, 0.4)]
[('Cambodia', 4.6, 5.1, 0.5)]
[('United Arab Emirates', 59.4, 64.0, 4.5)]
[('Singapore', 58.6, 60.9, 2.3)]
[('South Korea', 25.9, 30.7, 4.8)]
[('Jamaica', 22.2, 22.1, -0.1)]
[('Ukraine', 9.1, 9.0, -0.1)]
largest gains: [('South Korea', 4.8, 4.8), ('United Arab Emirates', 4.6, 4.5), ('France', 3.1, 3.1), ('Ireland', 2.9, 2.9), ('New Zealand', 2.9, 2.9), ('Netherlands', 2.6, 2.6), ('Qatar', 2.6, 2.6), ('United Kingdom', 2.5, 2.5), ('Belgium', 2.5, 2.5), ('Saudi Arabia', 2.5, 2.5), ('Japan', 2.4, 2.4), ('Australia', 2.4, 2.4)]
gap 9.8 10.6 rel growth N 7.86 S 7.63 W 7.95 ratio 1.748 1.752 points ratio 1.8

python3 -I -c "print(round(24.7-14.1,1), round(22.9-13.1,1), round(100*(24.7/22.9-1),2), round(100*(14.1/13.1-1),2), round(100*(16.3/15.1-1),2), round(22.9/13.1,3), round(24.7/14.1,3), round(64.0/5.1,2))"
10.6 9.8 7.86 7.63 7.95 1.748 1.752 12.55
```

In "largest gains" the second number is the gain computed from the two columns and the third is the report's own
change column; they differ for the United Arab Emirates (4.6 against 4.50), which is the slip the card records.

`ms_table.py`:

```
import re,sys,collections
path=sys.argv[1]
lines=open(path,encoding='utf-8',errors='replace').read().splitlines()
start=max(i for i,l in enumerate(lines) if l.strip()=='Appendix')
rows=[]
pat=re.compile(r'^\s*(.+?)\s+(\d+\.\d+)%\s+(\d+\.\d+)%\s+(-?\d+\.\d+)%\s*$')
for l in lines[start:]:
    m=pat.match(l)
    if m: rows.append((m.group(1).strip(),float(m.group(2)),float(m.group(3)),float(m.group(4))))
print('rows',len(rows))
hi=max(rows,key=lambda r:r[2]); lo=min(rows,key=lambda r:r[2])
print('highest',hi,'lowest',lo,'ratio',round(hi[2]/lo[2],2), 'lowest-as-fraction 1/%.1f'%(hi[2]/lo[2]))
print('>=30:',sum(1 for r in rows if r[2]>=30),' <10:',sum(1 for r in rows if r[2]<10))
c=collections.Counter((r[1],r[2]) for r in rows)
rep=[(k,v) for k,v in c.items() if v>=3]
print('pairs shared by >=3 rows:',sorted(rep,key=lambda x:-x[1]),'rows in them',sum(v for k,v in rep))
print('falls:',[r for r in rows if r[2]<r[1]])
for name in ['United States','China','India','Nigeria','Kenya','Ethiopia','Tanzania','Uganda','Cambodia','United Arab Emirates','Singapore','South Korea','Jamaica','Ukraine']:
    print([r for r in rows if r[0]==name])
top10=sorted(rows,key=lambda r:-(r[2]-r[1]))[:12]
print('largest gains:',[(r[0],round(r[2]-r[1],1),r[3]) for r in top10])
N1,N2,S1,S2,W1,W2=22.9,24.7,13.1,14.1,15.1,16.3
print('gap',round(N1-S1,1),round(N2-S2,1),'rel growth N',round((N2/N1-1)*100,2),'S',round((S2/S1-1)*100,2),'W',round((W2/W1-1)*100,2),'ratio',round(N1/S1,3),round(N2/S2,3), 'points ratio', round(1.8/1.0,2))
```

**Command 5 (chatterji2025how).** Non-work shares from Table 1 (printed p. 2); the paper gives 53% and 73%.

```
python3 -I -c "print(round(100*238/(238+213),1), round(100*1911/(1911+716),1))"
52.8 72.7
```

**Command 6 (bick2024rapid).** The three parts of the headline rate (printed p. 10).

```
python3 -I -c "print(round(9.2+23.1+7.3,1))"
39.6
```

**Command 7 (anthropic2025economic).** Ratios of index values (Chapter 2).

```
python3 -I -c "print(round(7/0.2,1), round(4.57/0.27,1), round(3.62/0.27,1), round(3.62/0.2,1))"
35.0 16.9 13.4 18.1
```

**Command 8 (barakat2016improving).** Nepal, from Table 1 (ms p. 33): period gain, cohort gain, and the cohort
gain as a share of the period gain.

```
python3 -I -c "print(round(52.0-26.9,1), round(43.5-34.4,1), round(100*(43.5-34.4)/(52.0-26.9),1))"
25.1 9.1 36.3
```

**Command 9 (emberson2026plunging).** Term counts in the saved page text, then the report's conversions. The two
hits for "fund" are "fundamental" and "fundamentally".

```
python3 -I - <D1>/emberson2026plunging/page.txt <<'PY'
import sys,math,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read().lower()
print({k:t.count(k) for k in ['subscription','consumer','income','countr','literacy','sponsor','grant','fund','user','api pric','price']})
print([m.group(0) for m in re.finditer(r'\w*fund\w*',t)])
print(round((1/0.53)**4,1), round((1/0.34)**4,1), round((1/0.68)**4,1), [round(math.log(13)/math.log(x),1) for x in (1.84,1.51,1.16,1.05)], round(0.30/0.0004))
PY
{'subscription': 0, 'consumer': 0, 'income': 0, 'countr': 0, 'literacy': 0, 'sponsor': 0, 'grant': 0, 'fund': 2, 'user': 3, 'api pric': 1, 'price': 55}
['fundamental', 'fundamentally']
12.7 74.8 4.7 [4.2, 6.2, 17.3, 52.6] 750
```

**Command 10 (emberson2026plunging, outside the saved source).** The issuer's transparency page, fetched once
with a generic client name and no personal detail, saved to a new empty scratchpad folder and read as text only.

```
curl -s -m 40 -L -A "card-check/1.0" -o page.html -w '%{http_code} %{content_type} %{size_download}\n' https://epoch.ai/about/transparency
200 text/html 134110
shasum -a 256 page.html
fa47fb6dee6feb8ab11889b7a9ff22f402fab588d523fcda3dcb4759e5701291
```

The tags were stripped with Python's `html.parser` (scripts and styles dropped) and the text searched with `grep`
for the strings quoted on the card. Each was found once in the "Collaborations and consultations" list or the FAQ.

**Command 11 (all ten cards).** A read-only copy of the precheck's quotation test (same quote pattern and same
normalising as `tools/precheck.py`; it writes no file), run after the last edit. It checks every quotation of 25
characters or more under "Key facts it relies on" against the text files beside `local_path`.

```
python3 -I qcheck.py <RUN>/cards desimone2025from otis2025uneven brynjolfsson2025generative chatterji2025how bick2024rapid microsoft2026global anthropic2025economic liu2026who barakat2016improving emberson2026plunging
desimone2025from: verified=corrected sha=match tags=ok quotes=21 not_found=0 quote_marks=42
otis2025uneven: verified=corrected sha=match tags=ok quotes=20 not_found=0 quote_marks=40
brynjolfsson2025generative: verified=corrected sha=match tags=ok quotes=25 not_found=0 quote_marks=52
chatterji2025how: verified=corrected sha=match tags=ok quotes=22 not_found=0 quote_marks=46
bick2024rapid: verified=corrected sha=match tags=ok quotes=26 not_found=0 quote_marks=52
microsoft2026global: verified=corrected sha=match tags=ok quotes=20 not_found=0 quote_marks=42
anthropic2025economic: verified=corrected sha=match tags=ok quotes=43 not_found=0 quote_marks=88
liu2026who: verified=corrected sha=match tags=ok quotes=28 not_found=0 quote_marks=56
barakat2016improving: verified=corrected sha=match tags=ok quotes=27 not_found=0 quote_marks=54
emberson2026plunging: verified=corrected sha=match tags=ok quotes=17 not_found=0 quote_marks=46
```

## Tally

| verdict | cards |
|---|---|
| true | 0 |
| corrected | 10 |
| rejected | 0 |

No card was moved to `cards/_rejected/`. No quotation was found inexact and no number wrong on any of the ten
cards; every correction is to a paraphrase, a Summary, a note, a label or a bearing.

Bearing changed materially on six cards:

- desimone2025from: no longer evidence that guidance, not the tool, produced the gain. A guided package beat no
  programme; the trial cannot say which part worked.
- otis2025uneven: E4 narrowed (no arm with more instruction); the gain to high performers marked as suggestive.
- brynjolfsson2025generative: "best-identified" removed (a staggered rollout, not randomised); learning narrowed.
- microsoft2026global: the technical paper does not set connection against competence; the free-chatbot example
  comes with restricted US services and promotion by Chinese firms attached.
- anthropic2025economic: delegation is not said to rise because models improve (three readings, none chosen); the
  Korinek note is a possibility, not an endorsement; the divergence warning is conditional.
- liu2026who: the income coefficient's fall is a correlation with imputed controls; "locates the barrier in things
  a state can supply" removed.

Bearing changed in one clause, or tightened without a change of direction, on four cards: chatterji2025how (the
gender gap "likely narrowed", cause unnamed), barakat2016improving (last clause made two-sided on adult
programmes), emberson2026plunging (pass-through from frontier cost to what a user pays stated as a condition),
bick2024rapid ("overall adoption"; the shared author with chatterji2025how recorded).

For the lead, outside this sitting's cards:

- Three cards carry a citekey, year and DOI for a version of record that nobody in the run opened:
  brynjolfsson2025generative (QJE 140(2), 889-942), liu2026who (World Development 199, 107260) and
  barakat2016improving (World Development 87, 242-257). Each is marked UNVERIFIED against that version on the card.
- David J. Deming is an author of both bick2024rapid and chatterji2025how. Any sentence that uses the first as the
  independent check on the second should say so.
- The drafter, the verifier and this reader of anthropic2025economic are all Claude models made by Anthropic.
- The issuer's transparency page used on emberson2026plunging is not in the saved source folder.
- The verifier's note on `altman2025gentle` and `openai2025ai` (the 700 million figure is footnoted to press
  reports on p. 1 of Chatterji et al.) stands, with one addition from this read: the same paper gives the figure
  again on printed p. 10 from its own Figure 3.
