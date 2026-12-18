---
key: fan2026when
apa: "Fan, G., Liu, D., Pan, L., & Zhang, R. (2026). When help hurts: Verification load and fatigue with AI coding assistants. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–25). ACM. https://doi.org/10.1145/3772318.3791176"
authors: "Fan, Guangrui; Liu, Dandan; Pan, Lihu; Zhang, Rui"
year: 2026
title: "When Help Hurts: Verification Load and Fatigue with AI Coding Assistants"
venue: "Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems"
volume: ""
issue: ""
pages: "1–25"
doi: "10.1145/3772318.3791176"
url: ""
type: proceedings
facets: [F1, F2, F4]
claims: [c2, c3, c5]
role: anchor
load: load-bearing
read_depth: full_text
object_read: "version: Consensus full-text layer of the CHI 2026 paper (Consensus id w:690189f6-1dea-4dc2-b635-6537061bfadb; 10,199 words; two chunks, chars 0–39,918 and 39,918–75,641 of 75,641, i.e. the whole held text), not the ACM PDF; place: ~/iit-playground/cmr_algorithmacy_local/scratch_mirror/a1/dl/fan2026chi/fulltext_from_consensus.txt (saved by the A1 gap agent; the file also holds other Consensus records; the paper's record starts at the line beginning '[6] [When Help Hurts'); date read: 2026-12-18; sha256 (whole file): cbdee6be1b41cb4220e6b176041cd008202525b9e03ee4759eef813ab9a41182; reference fields from pdfs/fan2026when/crossref.json"
verified: corrected
verified_against: "scratch_mirror/a1/dl/fan2026chi/fulltext_from_consensus.txt (sha256 cbdee6be…, Consensus layer lines 78–end); crossref.json; openalex.json"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full in the Consensus text layer (introduction, related work, method, results, discussion,
limitations, appendices D–J as held). Tables and figures are absent or broken in that layer, and some
symbols (n, p, α) are stripped. No page numbers; locators are section headings.

Fan, Liu, Pan and Zhang ask when the interface of an AI coding assistant changes "the balance between
help and the burden of verification" (Introduction). They hold one model fixed (GPT-4o, version
2024-11-20) and vary only the interaction mode: Inline completions, Chat, and Structured (form-based)
prompts. Sixty professional software engineers and advanced computer-science students took part: 36
in an AI cohort, who did three Python tasks, one per mode, in a counterbalanced order, and 24 in a
no-AI control cohort, who did the same tasks without AI. Assignment was by blocked randomization
stratified by experience and AI familiarity. One session, three tasks, 15–20 minute breaks, a 40-minute
cap per task, and an exploratory next-day follow-up for a subset (Method).

Their new measure is a **verification-load composite**: the mean z-score of five logged signals
(compile and test failures, time to first compile, code churn, pauses over 2 seconds, context
switches), with α = 0.80 (Measures; Appendix E.2). It is a behavioural index of checking and repair
work, not a self-report.

Results the authors report:
- **AI against no AI.** AI lowered RAW NASA-TLX workload by 18.2 points, cut completion time by 22%
  (time ratio 0.78) and raised correctness (odds ratio 1.71) (Answers to RQs, RQ1).
- **Fatigue and stress over three tasks.** Fatigue (Karolinska Sleepiness Scale) and stress (Short
  Stress State Questionnaire) rose across tasks in both cohorts. The fatigue rise was steeper with AI
  (+0.70 KSS points against +0.48; Condition × Index p = 0.041); the stress rise was numerically
  steeper with AI (+0.17 against +0.07 SSSQ z) but not significant after multiplicity control
  (p = 0.110) (RQ2).
- **Mediation.** Within the AI cohort, the verification-load composite partly mediated the rise in
  fatigue (about 26%) and stress (about 24%) (RQ2; Answers to RQs). The authors call this
  "consistent with partial mediation" and say the design "does not establish causal identification".
- **Modes.** Inline was fastest and lowest in workload on simple work; Chat gave higher correctness
  above a complexity threshold; Structured helped novices at mid complexity. Inline showed the steepest
  fatigue rise within AI (+1.18 against +0.92 for Chat) (RQ2, RQ3).
- **Interviews.** Sixty post-task interviews yielded four themes; Theme D, "Review fatigue", describes
  "rejection spirals" that pushed participants to switch modes (Qualitative Themes).

The authors conclude that checking and repairing AI output, "rather than generation per se", drives
repeated-use burden, and they propose interface-level remedies: adaptive switching between modes,
transparency on demand, "verification-aware packaging", and microbreaks (Discussion). Every remedy is
at the level of the interface or the individual session; none is organizational.

**Strain-study record.** Design: lab experiment (in-person and remote sessions on the same container),
AI cohort within-subjects across three modes, no-AI cohort between-subjects, one session;
preregistered, with the verification-load composite added after preregistration (deviation 1).
Strain measure: KSS (single item, sleepiness as fatigue) and SSSQ (stress state), both pre and post
each task; RAW NASA-TLX for workload. These are established instruments for acute states, not burnout
or chronic exhaustion scales. Use volume: not a variable; AI against no AI, with mode varied inside
AI. Supervision or checking: measured as behaviour (the verification-load composite); mode
manipulated. Setting and sample: 60 software engineers and advanced CS students recruited through
mailing lists, forums and developer communities; institutions named in the Consensus record are the
University of Malaya and Taiyuan University of Science and Technology.

## What the paper uses it for

- **c2 (supervision, not use volume, drives strain).** Support, with a stretch. It is the clearest
  evidence found that the checking-and-repair part of AI-assisted work, measured from behaviour,
  carries part of the rise in fatigue and stress. But it is acute (one session, three tasks), the
  mediation is partial (about a quarter of the effect), and the outcome is sleepiness and state stress,
  not burnout. It also shows that AI lowered workload overall. It cannot support a claim about chronic
  strain in employed knowledge workers, and it leaves gap A open (no field study, no use amount).
- **c3 (checking AI output is labour).** Support. The paper measures checking as work (failures,
  churn, pauses, switches) and names "review fatigue" from interviews.
- **c5 (mode of collaboration is a variable).** Support for the narrow sense: interaction mode with
  the model held constant changes workload, correctness and the fatigue slope. "Mode" here is the
  interface (Inline, Chat, Structured), not supervising against coordinating with people, so it does
  not support the editor's contrast directly.

## Loci

All from the Consensus text layer (object_read); locators are section headings because the layer has
no page numbers.

- Introduction: "when does the interface change the balance between help and the burden of verification?"
- Method, Measures: "This composite operationalizes the process cost of checking and repairing model output across interfaces, aligning with cognitive-load and flow/interruptions theory (RQ2/ RQ3)."
- Results, RQ2, Fatigue (KSS): "adjusted means rose by Δ=+0.70 KSS points from Task 1 to Task 3 for AI, versus Δ=+0.48 for Control (Table 7)."
- Results, RQ2, Stress (SSSQ): "The Condition×Index term was positive but not significant at conventional levels after multiplicity control (=0.110), with a numerically steeper slope in AI (post-task SSSQ -score Δ=+0.17) than Control (+0.07)."
- Results, RQ2: "We interpret these indirect effects as consistent with partial mediation; the design does not establish causal identification."
- Results, RQ2 summary: "A mode-agnostic verification-load composite partially mediates these increases (about 26% for KSS; 24% for SSSQ), implicating rework and error-cascade costs rather than a generic 'AI effect. '"
- Answers to RQs, RQ1: "AI assistance lowered RAW-TLX workload by −18.2 points (0-100; 95% CI [−22.1, −14.6]) and reduced completion time by 22% on average"
- Qualitative Themes, Theme D: "Participants reported 'rejection spirals' that triggered a desire to switch modes"
- Discussion, Repeated-use burden: "This points to checking/repairingrather than generation per se-as a substantive driver of repeateduse burden."
- Limitations: "Our study focuses on three Python tasks with controlled oracles, a single structured-elicitation design, and a single-session exposure (plus a small next-day check)."
- Future work: "how team practices (code review norms, testing culture) interact with interface modes to sustain benefits while containing burden."

Inner double quotation marks in the RQ2 summary and Theme D loci are written as single quotes. Run-on
words ("checking/repairingrather", "repeateduse") and stripped symbols ("(=0.110)", "-score") are as
they stand in the text layer.

## Caution

- **Object.** The Consensus text layer is not the ACM PDF. Tables 1–22 and figures are missing or
  garbled, symbols are stripped, and some paragraphs are spliced (for example, the "Inline
  Suggestions" paragraph runs into the task-difficulty bullets). Before the manuscript quotes a
  number, check it against the ACM version (OpenAlex marks it open access; I did not fetch it).
- **Data availability.** Code and tests "will be made available in anonymized supplemental
  materials" (Tasks & Materials); I did not look for them.
- **Acute, not chronic.** Single session: three tasks capped at 40 minutes each, separated by 15–20 minute breaks
  (Method); mean completion 25.0 minutes per task with AI against 32.1 without (abstract, OpenAlex). The authors list
  "monthslong adoption" as untested (Limitations).
- **Direction.** AI lowered workload by 18.2 TLX points; the cost is in the fatigue slope, not the
  level of workload. A manuscript that cites this paper for "AI raises strain" overstates it.
- **Not GenAI knowledge work in general.** Programming with tests as oracles; checking has a clear
  stop signal (tests pass), which ordinary knowledge work lacks.
- **Author name.** Crossref gives "Guangrui Fan"; Consensus and OpenAlex give "G. F. Fan". The card
  uses Crossref.
- **DECISIONS §4b row confirmed** on design, cohorts (36/24), measures (KSS, SSSQ, RAW-TLX),
  composite α = 0.80 and sample.

## Verification

2026-12-18, verifier V1 (Fable subagent). Verdict: **corrected**.

Checked: 11 of 11 Loci quotations verbatim in the Consensus layer held in the mirror file (from line
78; the hash matches object_read). Numbers checked (about 25): GPT-4o 2024-11-20, 36/24 cohorts, blocked
randomization, 15–20 min breaks, 40-min cap, composite components and α = 0.80, pauses > 2 s, −18.2
TLX, time ratio 0.78, OR 1.71, KSS +0.70 vs +0.48 (p = 0.041), SSSQ +0.17 vs +0.07 (p = 0.110),
26%/24% mediation, Inline +1.18 vs Chat +0.92, 60 interviews, preregistration deviation 1, institutions
(University of Malaya; Taiyuan University of Science and Technology) in the Consensus record header.
Bibliographic fields against Crossref (authors, title, proceedings, pages 1–25, DOI, date). Change:
"about 75–105 minutes of task time" is not in the source; replaced with the stated design (three tasks
capped at 40 minutes, 15–20 minute breaks) and the abstract's mean completion times (25.0 vs 32.1 min).
The ACM PDF (open access per OpenAlex) is still unread; numbers should be checked there before
quotation.
