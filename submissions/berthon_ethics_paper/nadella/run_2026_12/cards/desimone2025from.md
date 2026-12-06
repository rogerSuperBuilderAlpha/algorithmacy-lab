---
citekey: desimone2025from
title: From Chalkboards to Chatbots: Evaluating the Impact of Generative AI on Learning Outcomes in Nigeria
authors: De Simone, Martín; Tiberti, Federico; Barron Rodriguez, Maria; Manolio, Federico; Mosuro, Wuraola; Dikoru, Eliot Jolomi
year: 2025
doi: 10.1596/1813-9450-11125
source_basis: partial-text
pages_read: cover, abstract page and title page; printed pp. 2-23 (the whole main text: introduction, intervention, data, results, heterogeneity, dosage, robustness, cost, discussion, policy implications); Tables 2, 3 and 4 (printed pp. 30-32) and Table 10 (printed p. 38); Table 8 (printed p. 36) and Table 11 (printed p. 39) opened by the Fable read. Not read: references, Tables 1, 5-7, 9 and 12 onward, figures, appendices
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/D1/desimone2025from/wps11125.pdf
sha256: 218e8e59bda9c1cd417d145f10da635178bef7a345f75373e35aa35128127958
verified: corrected
structure_sections: programme; diffusion; F1; F2; correction
type: working paper
venue: World Bank Policy Research Working Paper 11125, May 2025; the file read says it was updated in December 2025
source_url: https://openknowledge.worldbank.org/bitstreams/8fcccf10-83c9-4295-b01c-5a68aac83b06/download
record_check: crossref https://api.crossref.org/works/10.1596/1813-9450-11125 (title, six authors, 2025-05-20, World Bank); the DOI resolves to the World Bank Open Knowledge Repository page from which the file was downloaded
facet: D1
supersedes: none
written: 2026-12-02
---

## Summary

Read: the whole main text and four tables; the other tables, the figures and the appendices were not read. World
Bank staff evaluate a six-week after-school programme in nine public secondary schools in Benin City, Nigeria, in
June and July 2024. Students who had expressed interest were assigned by lottery either to twelve 90-minute
sessions with Microsoft Copilot in a computer lab, guided by teachers who had three days of training and using
prepared prompts tied to the English curriculum, or to no programme. The intent-to-treat effect on the programme's
own assessment is 0.31 standard deviations, on its English section 0.238, and on the school's regular third-term
exam 0.206. The gains were not equal: the effect rose with prior exam score and with a socio-economic index, and
was larger for girls, a result the authors tie to one girls-only school. The authors interpret "the intervention
as a whole", the interaction with the tool together with teacher guidance and specific prompts, as driving the
results, and argue that the added time with teachers alone would not explain them (printed pp. 21-22); they warn
that gaps in digital literacy and access could widen inequality. Attrition was heavy and unequal between arms, and
the control group received nothing, so the design cannot separate the tool, the teacher's guidance, the prompts
and the extra supervised time from one another.

## Key facts it relies on

- The programme: "a six-week after-school tutoring program in Nigeria that used a publicly available LLM (ChatGPT-4) to support students in learning English." printed p. 2 [quote]
- Who entered: "52% of eligible students expressed interest, and participants were randomly selected from among them. Those assigned to the intervention attended twelve 90-minute sessions in computer labs". printed p. 2 [quote]
- The tool: "The selected tool was Microsoft Copilot, powered by ChatGPT-4, which was freely available and required only student registration." printed p. 6 [quote]
- The instruction around the tool: teachers "participated in a single three-day training program"; they guided students and did not teach directly; each had a toolkit with a handbook on AI literacy, risks and benefits and session guidelines with suggested prompts. printed p. 7 [quote]
- The first session: "teachers familiarized students with Microsoft Copilot, emphasizing both its educational benefits and potential risks, such as over-reliance on the model and the possibility of hallucinations and biased outputs." printed p. 7 [quote]
- The control: the control group "did not receive any intervention but continued their regular learning in the classroom." printed p. 9 [quote]
- Sample and attrition: "Initially, 657 students were assigned to the treatment group and 671 to the control group. However, only 422 students in the treatment group and 337 in the control group completed the final assessment, which constitutes the final sample used for the analysis." printed p. 9 [quote]
- COMPUTED from those counts (command in facets/D1.log.md): 64.2% of the treatment group and 50.2% of the control group completed the final assessment, a 14.0-point difference; the main regressions use 654 students, 49.2% of the 1,328 assigned. printed p. 9; Table 2 [paraphrase]
- Main effect: "The treatment effect on the total score (weighted) is 0.31 standard deviation (SE = 0.068), and the effect remains positive and significant at 0.263 standard deviation (SE = 0.068) when scaled using Item Response Theory (IRT)." printed p. 11 [quote]
- Regular school exam: "with an effect size of 0.206 standard deviation (SE = 0.067), although this exam was not limited to the intervention’s specific content." printed p. 11 [quote]
- By skill area, Table 3: English 0.238 (SE 0.068); digital skills 0.139 (0.076), significant at the 10% level; AI skills 0.309 (0.077); 654 observations each. Table 3, printed p. 31 [paraphrase]
- COMPUTED 95% intervals, estimate ± 1.96 standard errors (command in facets/D1.log.md): total 0.310 [0.177, 0.443]; IRT 0.263 [0.130, 0.396]; third-term exam 0.206 [0.075, 0.337]; English 0.238 [0.105, 0.371]; digital 0.139 [-0.010, 0.288]; AI 0.309 [0.158, 0.460]. Tables 2 and 3 [paraphrase]
- Attrition bounds, Table 10 (Lee bounds): total score lower 0.255, upper 0.327, 95% CI [0.115, 0.462]; English [0.058, 0.384]; digital [-0.018, 0.297]; AI [0.078, 0.489]. The authors state that "the difference in attrition between the treatment and control groups is significant". Table 10, printed p. 38; printed p. 17 [quote]
- Across the distribution: "the treatment has a positive and statistically significant effect across all quantiles, suggesting broad benefits for students regardless of their initial performance levels." printed p. 13 [quote]
- Larger for stronger students: "students with higher prior academic performance benefited more from the intervention." printed p. 13 [quote]; Table 4, column 2: treatment × second-term exam score 0.151 (SE 0.072). printed p. 32 [paraphrase]
- Larger for better-off students: "The interaction term is positive (0.113) and significant, also at the 5% level, suggesting that students from higher SES backgrounds experienced larger treatment effects." printed p. 13 [quote]; Table 4, column 3: 0.113 (SE 0.047), 617 observations; the index combines computers, phones, internet connection, study space at home and parents' education. printed p. 32 [paraphrase]
- Larger for girls, with a caveat: "the interaction term for treatment and being female is positive and significant (0.420) at the 5% level"; the authors add that the result appears to be influenced by a girls-only school that performed worse than the others before the intervention. printed p. 13 [quote]; Table 4, column 1: 0.420 (SE 0.188), with the main treatment term at -0.039 (0.172). printed p. 32 [paraphrase]
- COMPUTED 95% intervals for the interactions (command in facets/D1.log.md): female 0.420 [0.052, 0.788]; prior score 0.151 [0.010, 0.292]; SES 0.113 [0.021, 0.205]. Table 4 [paraphrase]
- One school carries much of the effect: "The estimated treatment effects range from 0.156 (SE = 0.085) when excluding Idia College to 0.360 (SE = 0.072) when excluding Imaguero College." printed p. 16 [quote]; Idia College is 219 of 657, a third of the sample by the authors' count. printed p. 16 [paraphrase]
- Attendance and dose: the estimates rest on average attendance of about 72% in the treatment group; each extra day attended is associated with about 0.033 sd. printed pp. 13-14 [paraphrase]
- Things that went wrong: some control students got into the sessions, and in the first weeks there were "many students encountering difficulties creating accounts and engaging with the LLM." printed p. 12 [quote]
- Cost: "Implementing the 6-week pilot for 657 students, had a per-pupil cost of approximately $48, and the marginal cost is estimated at $9." printed p. 17 [quote]
- What the authors say did the work: "we interpret that the intervention as a whole -which includes the interaction with the LLM and teacher guidance with specific prompts- is driving the results." printed p. 21 [quote]
- The missing arm: "Another promising avenue for exploration is the addition of an additional treatment arm that offers one-on-one tutoring by teachers without the use of technology." printed p. 20 [quote]
- The authors' equity warning: "Although the intervention may offer Pareto-optimal benefits, disparities in digital literacy and access to technology could exacerbate existing inequalities." printed p. 22 [quote]
- Their prescription: "digital skills and AI literacy programs should be introduced early in the curriculum in a practical and inclusive manner". printed p. 22 [quote]
- Authors and funding: all six authors give World Bank affiliations; the paper thanks the Mastercard Foundation for financial support. title page, notes [paraphrase]

## Critical notes

Interested source; corroborate. World Bank staff evaluate what the paper calls "our pilot program" (printed p. 18),
using a Microsoft product. The title-page note thanks two World Bank Education Practice Managers and, without giving
their affiliations, three people "for their support with the intervention". No independent card in this run
corroborates the effect sizes: no corroboration found. The abstract page says a verified reproducibility package
exists; it was not opened.

- Attrition: about half of those assigned are in the regressions, and completion differs by 14 points between arms
  (computed above). The Lee bounds keep the total and English effects above zero; the digital-skills effect does
  not survive them.
- The control group got nothing. The effect is that of twelve supervised after-school sessions with a tutor tool,
  prompts and a trained teacher, against no sessions. The authors argue that extra time alone would not explain it
  (printed pp. 21-22) but have no arm to show it, and they say so (printed p. 20).
- The largest effects are on the programme's own test, including an "AI skills" section. The programme's first
  session covered the tool's benefits and risks (printed p. 7) and the control group had no sessions (printed p. 9);
  the paper does not say what either group was taught about AI in regular classes. The regular third-term exam is
  the outcome least open to that objection (0.206).
- Table 11 (printed p. 39; opened by the Fable read) reweights for attrition by inverse probability. The
  third-term exam effect is then 0.134 (SE 0.059; 858 observations), significant at the 5% level; total 0.272
  (0.067), English 0.194 (0.068) and AI 0.301 (0.074) on 700 observations; digital skills 0.102 (0.075), not
  significant. The text calls these "largely unchanged" (printed p. 17). COMPUTED 95% interval for the reweighted
  exam effect: [0.018, 0.250] (command in verify/FABLE_READ_D1.md).
- Selection: the sample is the 52 per cent who volunteered, in urban public schools with computer labs. The
  authors name rural schools as the next test (printed p. 20).
- Dropping one school (219 of 657, "33% of the sample" in the authors' words, printed p. 16) halves the estimate
  and leaves it significant only at the 10% level (Table 8, printed p. 36: 0.156, SE 0.085).
- Six weeks; no follow-up.
- Inconsistencies: the tool is "ChatGPT-4" on printed p. 2 and Microsoft Copilot elsewhere. The abstract's English
  effect is 0.23; Table 3 has 0.238. The title page says the version was updated in December 2025 (file metadata:
  modified 12 December 2025).
- The first-published version (May 2025) was not compared with this update.

Gives the person on the receiving end (the student): tool yes (Copilot in a school lab, printed p. 6); competence
yes (twelve guided sessions, a first session on benefits and risks, printed p. 7); control partial (students
work in pairs at a shared computer and converse with the tool, under prompts and tasks the teacher sets, printed
p. 7); record no (nothing in the pages read); recourse no (nothing in the pages read).

Corrected by the Fable read (D1): (1) the first sentence of the bearing claimed "experimental evidence that
instruction and guidance around the tool, not the tool handed over, produced the gain". The trial compares the
whole package with no programme and has no arm that separates its parts (printed p. 20), so the bearing now says
only that. The verifier (VERIFY_V-2) found the same fault; its replacement wording called "guidance and not the
tool" the authors' interpretation, but the authors' interpretation is that the whole package drives the results
(printed p. 21), so the wording below follows the source. (2) The Summary's "not to the tool alone" was the
drafter's gloss and is replaced by the authors' own two claims (printed pp. 21-22). (3) "World Bank colleagues
supported" was not in the title-page note, which gives no affiliation for the three people thanked for support;
replaced by what the note and printed p. 18 say. (4) "that only the treated were taught" and "a third of the
treated" reworded to what the pages say. (5) Table 11 read and added, because the reweighted school-exam effect
(0.134) is smaller than the 0.206 the card leans on. Every quotation is exact at its page; every number matches
Tables 2, 3, 4 and 10; every computed figure was recomputed and stands.

Bearing: supports F2 in part, and only as a whole-package result. Under a lottery, among volunteers, a package of
tool, trained teacher, prepared prompts and twelve extra supervised sessions beat no programme (0.31 sd on the
programme's own test, 0.206 on the school exam, Table 2; 0.134 on the school exam after reweighting for attrition,
Table 11). The trial does not show which part of the package produced the gain. It has no arm with the tool and no
teacher, none with a teacher and no tool, and none that matches the added time; the authors name those arms as
future work (printed p. 20). Their reading, that "the intervention as a whole" drives the results and that added
teacher time alone would not, is an interpretation resting on other studies (printed pp. 21-22), not a result of
this trial. The card is therefore not evidence that guidance rather than the tool produced the gain, nor that the
tool handed over without guidance would fail. Correction, as a description of the programme's design only: the
teacher and the prepared prompts carry work the student would otherwise carry alone (printed p. 7); the trial does
not test whether that feature matters. Supports F1 and diffusion: under a lottery, among volunteers, the gain
still rose with prior attainment and with household resources (interaction terms, Table 4, each significant at
the 5% level, not randomised contrasts), and the authors themselves warn of widening gaps. Narrows any strong
reading: one city, six weeks, heavy attrition, no comparison arm.
