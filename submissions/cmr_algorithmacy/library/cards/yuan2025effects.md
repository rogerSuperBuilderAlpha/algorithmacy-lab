---
key: yuan2025effects
apa: "Yuan, X., Zhang, X., He, J., & Sun, L. (2025). Effects of dual-operator modes on team situation awareness: A non-dyadic HMI perspective in intelligent coal mines. *Applied Sciences*, *15*(24), Article 13222. https://doi.org/10.3390/app152413222"
authors: "Yuan, Xiaofang; Zhang, Xinxiang; He, Jiawei; Sun, Linhui"
year: 2025
title: "Effects of Dual-Operator Modes on Team Situation Awareness: A Non-Dyadic HMI Perspective in Intelligent Coal Mines"
venue: "Applied Sciences"
volume: "15"
issue: "24"
pages: "13222"
doi: "10.3390/app152413222"
url: "https://www.mdpi.com/2076-3417/15/24/13222"
type: article
facets: [F3, F4, F9]
claims: [c4, c5]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: publisher PDF (MDPI, open access; 'Appl. Sci. 2025, 15, 13222', 29 pp.), fetched by the run's fetch tool from mdpi-res.com (FETCH_LOG.tsv); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/yuan2025effects/yuan2025effects.pdf; date read: 2026-12-18; sha256: febf6af1a3bacfe502683d201f5412f084737e7297578345958f28682a571124. Read through a fresh pdftotext extraction in the session scratchpad. Read: abstract, introduction, method (Sections 3.1–3.5), results 4.4 (workload) and the summary of 4.1–4.3, discussion and limitations; the reference list was not read. Figures and Table 5 seen as text only."
verified: corrected
verified_against: "publisher PDF yuan2025effects.pdf (sha256 febf6af1…1124, rehashed), fresh pdftotext (plain and -layout p. 24); Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full except the reference list (method, workload results, discussion and limitations read
closely; figures as captions only).

Yuan and colleagues ran a laboratory experiment on a simulated monitoring task from an intelligent
coal mine's control room: participants watched two interfaces (shearer and hydraulic supports) and
responded to warnings at three difficulty levels (pp. 9–10). Sixty university students formed 30
dyads; Participant A was the main performer in every condition and Participant B joined in the
supervised and cooperative conditions (p. 11). Each dyad worked in four modes (repeated measures):
- Individual Operation: one operator does all monitoring (p. 9).
- Supervised Operation: modelled on the Joint Simon Task, a second participant is present "but does
  not act, instead taking a supervisory role" (p. 8).
- Cooperative Operation: both jointly observe both interfaces (p. 8).
- Divided-task Operation: modelled on the Joint Flanker Task, each operator monitors one interface while
  staying aware of the partner's (p. 9).

Workload was the weighted NASA-TLX (p. 11); in dyad modes the two partners' scores were averaged
(p. 10). Overall workload differed by mode (F = 17.665, p < 0.01, η² = 0.314): Divided-task lowest,
Cooperative lower than Individual or Supervised (p. 24). Cooperative and Divided-task also beat
Individual and Supervised on performance and team situation awareness (abstract; p. 24). The authors
draw design implications for "clear task structuring and real-time information exchange" and "dynamic
role allocation" (abstract).

The "supervision" here is a person watching another person operate, not a person supervising
automation or AI. The machine in "human–machine interaction" is the monitoring interface; no automated
agent acts in the task (Section 3.3, pp. 9–10).

**Strain-study record.** Design: within-dyad lab experiment, four modes × three difficulty levels.
Strain measure: weighted NASA-TLX (a validated workload index, not a burnout, exhaustion or
technostress scale). Use volume: not applicable; the same two simulated interfaces in every mode.
Supervision or checking: manipulated as a mode (a human observer), not measured. Setting and sample:
60 participants, "primarily" university students (p. 26); country not stated in the parts I
read; simulated coal-mine control room.

## What the paper uses it for

- **c4 (human factors already knew supervising is costly; part does not transfer).** Contrast. In a
  controlled setting, how two people divide a monitoring task changes workload: dividing the task cut
  workload, while adding a passive supervisor did not. It is human factors evidence that work design
  among people moves load.
- **c5 (the mode of collaboration is a variable).** Support for the claim that mode can be manipulated
  and matters, with the interface held constant. It also counts against the D3a gap sentence if a
  reader treats a workload index as strain and a coal-mine monitoring task as knowledge work: it is a
  controlled study that varies a coordination arrangement among people (division of labour) with the
  technology constant. It does not meet D3a as worded: not AI-assisted knowledge work, and no burnout,
  exhaustion, fatigue or technostress scale. The gap sentence should keep both qualifiers explicit.

## Loci

Matched against the publisher PDF (object_read); page numbers are the PDF's "x of 29". Hyphens in the
PDF are non-breaking hyphens, written here as ordinary hyphens.

- Abstract (p. 1): "Moreover, dyadic collaboration reduces cognitive workload, with the task-sharing mode showing the lowest cognitive and temporal demands."
- p. 8: "In the second, a secondary participant remains present but does not act, instead taking a supervisory role."
- p. 11: "Participant A served as the main performer in all tasks (n = 30; 13 males, 17 females; Mean age = 23.60, SD = 1.48), while Participant B assisted during supervised and cooperative conditions"
- p. 23: "Under the same difficulty level, both Divided-task and Cooperative Operation were associated with lower subjective workload compared with Individual and Supervised Operation."
- p. 24: "Divided-task Operation resulted in the lowest overall workload, while Cooperative Operation produced lower workload than Individual or Supervised Operation."
- p. 26: "First, the participant sample consisted primarily of university students who, although capable of performing tasks reliably under controlled conditions, differ substantially from actual mining control room operators"

## Caution

- **Participant B in Divided-task.** The sample paragraph says B assisted in "supervised and cooperative
  conditions" (p. 11), yet Divided-task needs two operators (p. 9). Probably a slip in the paper; check
  before describing who took part in which mode.
- **Post hoc contrasts (added by verifier V3).** Table 5 (p. 24) stars only some post hoc p-values
  (* p < 0.05 per its note). For overall workload, Individual–Divided-task, Supervised–Divided-task
  and Divided-task–Cooperative are starred (all 0.000); Individual–Cooperative (0.043) and
  Supervised–Cooperative (0.004) are printed without a star, and Individual–Supervised is 0.387. The
  text's "Cooperative Operation produced lower workload than Individual or Supervised Operation" is
  therefore less firm than the Divided-task result; cite the Divided-task contrast.
- **Workload, not strain.** NASA-TLX is momentary task load. Do not cite this study for burnout or
  exhaustion.
- **Tier.** MDPI *Applied Sciences*, peer-reviewed; lab simulation with students; dyads only (the
  authors' third limitation, p. 26).

## Verification

- 2026-12-18, verifier V3 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 6 of 6 quotations on the stated pages (line-end U+2011 hyphens removed); 14 numbers (60
  participants, 30 dyads, 13/17 and 14/16 by sex, mean ages 23.60, F = 17.665, η² = 0.314, Table 5
  post hoc p-values, four modes, three difficulty levels, 29 pp.); the weighted NASA-TLX (p. 11) and
  partner averaging (p. 10) confirmed; 8 bibliographic fields against Crossref.
- Changed: added a Caution bullet. Table 5 stars the Divided-task contrasts but prints
  Individual–Cooperative (0.043) and Supervised–Cooperative (0.004) without a star, so the
  "Cooperative lower than Individual or Supervised" sentence is weaker than the Divided-task finding.
  The c4/c5 uses stand, resting on the Divided-task contrast.
