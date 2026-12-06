---
citekey: learnlm2026measuring
title: Measuring the impact of AI tutoring, from near transfer to standardised tests: An expanded RCT in UK mathematics classrooms
authors: LearnLM Team, Google; Eedi
year: 2026
doi: null
source_basis: full-text
pages_read: pp. 1-16 (abstract, §§1-4, Methods to the start of the outcomes paragraph) and p. 21 (contributions, acknowledgements). Not read: rest of Methods, references, Appendices A-H
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GD/learnlm2026measuring/learnlm_oct26.pdf
sha256: c0aa30c31f65c99cab4f0368d5b68cd51ded93f857f56e533c084ab27207aa7f
verified: true
structure_sections: counter; F2; E13; E14
type: firm research report (tech report)
venue: Google technical report, dated 2026-10-29 (p. 1); "© 2026 Google. All rights reserved"
source_url: https://services.google.com/fh/files/misc/learnlm_oct26.pdf
record_check: publisher PDF fetched 3 Dec 2026; title and date from p. 1; no DOI. Pre-registration AEARCTR-0018079 named on pp. 5 and 16, not opened
facet: GD
supersedes: none
written: 2026-12-03
---

## Summary

Read in part (body read in full; appendices not read). Google's LearnLM team and the maths platform Eedi report a
pre-registered RCT in 10 UK state secondary schools: 1,179 students aged 12-15 were randomised within classes to the
platform's standard remediation, expert human tutoring, or Gemini tutoring (two variants) for 10 weeks, with every
Gemini draft approved, regenerated or rewritten by one of 58 expert tutors. On in-platform measures and a midtrial quiz,
both forms of tutoring beat standard remediation and Gemini matched the human tutors. On the external Star Maths test,
neither AI nor human tutoring beat standard remediation, and expert tutoring lagged. The authors attribute this to
tutored students covering fewer topics and to boys, two-thirds of the sample, gaining less; adjusted estimates favour
AI tutoring, with credible intervals that include zero. Tutors found Gemini's drafts helpful but reported lower positive
affect and a harder workload when supervising. The report calls this "further evidence" that pedagogically aligned AI
can safely and effectively support students.

## Key facts it relies on

- Design: 1,179 students in Years 8 to 10 in 10 schools, each randomly assigned to one of four conditions for 10 weeks, using the platform 30-50 minutes a week. p. 2 [paraphrase]; allocation 220 standard remediation, 368 and 371 to the two AI conditions, 220 expert tutoring. p. 16 [paraphrase]
- Supervision: "The platform required explicit approval from the tutor before sending any message to the student." p. 4 [quote]; "Out of 94,385 drafts, the supervising tutors ended up approving 94.7% of messages without any changes." p. 1 [quote]
- Proximate measures: after support, students corrected their mistake 57.7% of the time with an expert tutor, 56.9% and 56.5% with the two AI variants, 43.4% with standard remediation; near transfer 59.1%, 58.4%, 58.3% and 50.5%. p. 7 [paraphrase]
- Midtrial quiz: 61.8% expert, 62.1% and 63.5% AI, 59.6% standard remediation; posterior probabilities of an advantage over remediation 81.3% (expert), 87.8% and 97.1% (AI). p. 8 [paraphrase]
- Broad test: "From baseline to endline, we did not see an overall advantage on Star Maths for tutoring over standard remediation." p. 8 [quote]; AI with question context -0.01 SD [-0.15, +0.14], with personalised context +0.02 SD [-0.12, +0.16], expert tutoring -0.09 SD [-0.25, +0.07]. pp. 8-9 [paraphrase]; "we estimate an 87.1% probability that expert tutoring underperformed standard remediation" p. 9 [quote]
- The abstract's own word: "Unexpectedly, we did not detect such clear benefits on Star Maths" p. 1 [quote]
- Coverage: "students completed a median of 99 study units in each of the AI tutoring conditions and 77 study units when working with an expert tutor, compared with 132 study units for students receiving standard remediation" p. 9 [quote]
- Gender and sample: "boys made up two-thirds (66.1%) of the students in our sample" p. 10 [quote]; tutoring narrowed a +0.31 SD boys' lead under standard remediation; tutoring helped girls and tended to leave tutored boys behind remediated boys (exploratory). p. 10 [paraphrase]
- Adjusted (exploratory): accounting for units completed and gender, AI tutoring +0.05 SD [-0.10, +0.20] and +0.09 SD [-0.06, +0.23], expert -0.02 SD [-0.18, +0.16]. p. 10 [paraphrase]
- Baseline gaps: "Over 10 weeks of lessons, initial differences in Star Maths scores narrowed from baseline to endline for students receiving standard remediation or receiving AI tutoring, but persisted for students working with an expert tutor." p. 11 [quote]
- Personalisation failed partly by a defect: "a platform bug prevented notes from earlier tutoring chats from carrying over between sessions" p. 12 [quote]
- Tutors: drafts helpful in 81.9% of supervisory diaries, time saved 86.3%. p. 13 [paraphrase]; "Supervising Gemini appeared to dampen the positive emotion tutors felt in their work." p. 13 [quote]; "tutors reported a decreased ability to manage the workload on supervisory shifts" p. 13 [quote]; "tutors shared wariness that relying on AI could weaken their own tutoring skills" p. 13 [quote]; "Tutors also voiced mild concern that the AI tutor was doing work that should be done by a human" p. 13 [quote]
- The authors' conclusion: "Overall, this trial offers further evidence that pedagogically aligned AI can safely and effectively support students in real classrooms." p. 15 [quote]
- Consent: "we adopted an opt-out process for the trial" p. 15 [quote]; students in the AI conditions saw an indicator that their tutoring involved AI support. p. 16 [paraphrase]
- Ethics review: p. 5 says "An independent ethics committee reviewed and approved our trial protocol" [quote]; Methods name the committee: the protocol "received a favourable opinion from the Human Behavioural Research Ethics Committee at Google DeepMind" p. 15 [quote]
- Authorship: "This work represents a close collaboration between Google and Eedi." p. 21 [quote]

## Critical notes

- Interested source; corroborate. Google runs the trial of its own model and writes the report; Eedi, the platform
  partner, co-authors it; the ethics committee is Google DeepMind's own, which p. 5 calls "independent". Corroboration:
  worldbank2026world (this run) reports other AI-tutoring evidence (Rori in Ghana, Box O.1, p. 13; a 2026 chatbot study,
  p. 197) but not this trial; no independent corroboration of these figures found.
- The report's own headline overstates its broad result: the summary and conclusion (pp. 14-15) present the trial as
  evidence that AI can "effectively support students", while the pre-registered broad-attainment outcome showed no
  advantage for AI or human tutoring over standard remediation (p. 8). The favourable adjusted Star Maths estimates are
  exploratory and their intervals include zero (p. 10).
- The comparison that favours AI is AI-with-a-human-approver against a human alone: every Gemini message was approved
  by an expert (p. 4), so the trial does not test unsupervised AI tutoring.
- Model order is given differently on p. 4 ("from Gemini 3 Flash and 3.1 Pro to 3.5 Flash") and p. 16 (3.1 Pro, then 3
  Flash, then 3.5 Flash).
- Opt-out consent for children aged 12-15 (p. 15).
- Lead behind this card: an etcjournal briefing dated 2 Oct 2026, "AI tutors match expert human tutors" (intake row
  29), predates this report (29 Oct 2026); the briefing was not opened here and may concern the 2025 exploratory trial.
  On this report, "match" holds for in-platform measures and the quiz (pp. 7-8) and not for the external test, where
  neither kind of tutor beat the platform's hints (p. 8).

Bearing: contests (counter) in part: on narrow measures, supervised AI tutoring matched expert tutors and beat
standard remediation (pp. 7-8). Supports E13 and E14 (oversold promise, mismeasured progress): the pre-registered
broad outcome showed no advantage (p. 8), and the firm's summary leads with the narrow gains (p. 15). Bears on F2:
the competence measured is the student's own (outcomes taken without assistance, p. 4), and the human tutors report
fearing the loss of their own skills (p. 13).
