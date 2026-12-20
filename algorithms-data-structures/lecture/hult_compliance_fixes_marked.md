# Hult compliance fixes, 20 Dec 2026

Roger's instruction: "fix all the problems", referring to the seven gaps between the Canvas course and
the 2026–27 Academic Regulations (Regs) and UG Student Handbook (HB). The quotations below were checked
against the PDFs downloaded on 20 Dec 2026.

## Syllabus edits (Grading section), applied in Canvas

> Your grade combines in-class effort (40%), the midterm exam (20%), the final exam (20%), and your
> weekly LinkedIn posts (20%). I score your effort in every class, as judged by me. **[C: Under Hult's
> Sample Grade Review policy, a second grader reviews a sample of graded work, including in-class
> effort, so I photograph each board before it is erased and keep your answer sheets. Exams are graded
> with the exam rubric on Canvas: working Python code (55%), time complexity (15%), auxiliary space
> (15%) and the memory estimate (15%).]** Solid effort means …

> … Covered absences still count toward Hult's attendance thresholds. **[C: If you miss 30% of
> scheduled sessions (8 of the 26), your in-class effort can no longer be graded; if you miss 50% (13
> or more), none of your work can be graded.]** To count as correct, …

| # | Change | Reason | Source |
|---|---|---|---|
| C1 | Sample Grade Review sentence | In-class effort (40%) is needed for review to reach 70% of the weighted grade, and review needs records | Regs §4.4.1–4.4.2: "Cover at least 70% of the weighted course grade", "Cover every assignment with a weight of 30% or higher", "Maintain adequate records … and audit trails" |
| C2 | Exam criteria sentence | Grading criteria must be visible in the syllabus | Regs §4.1.9: "established criteria that are clear and visible in the course syllabus" |
| C3 | 30% and 50% absence sentence | Hult thresholds; in-class effort is the participation component | HB §8.2.2 ("misses 30% … no longer be eligible to have their participation assessment component … graded"), §8.2.4 ("50% or more … no longer be eligible to have their assessments graded") |

The arithmetic for C3: 26 scheduled sessions. 7 absences is 26.9% and 8 is 30.8%, so 8 crosses 30%.
13 is exactly 50%.

## Canvas changes (Claude's text)

- **New rubric, "Exam (100 points)":** working Python 55, time complexity 15, auxiliary space 15,
  memory estimate 15. Each criterion has descriptions for its score levels and names its learning
  outcomes. It is attached to the midterm and the final and used for grading. The criteria follow the
  syllabus's "working Python code alongside accurate time, space, and memory analysis" (Regs §4.1.2,
  §4.6.4).
- **"Assessment details" line** added to each of the 66 assignments: the weight, the length, and the
  learning outcomes assessed (Regs §4.6.3). The outcome lists come from the syllabus table "Catalog
  Outcomes". Board sessions also carry the records sentence from C1.

## Not done: needs Roger

- **LinkedIn posts (20%) and extra credit 1–3:** the syllabus maps neither to a catalog learning
  outcome, and sets no length for the posts or for the extra credit 1 paper. Their details line gives
  the weight only. [NEEDS: which learning outcomes the posts and extra credit assess, and a length for
  each.]
- **Questions for the CSB program team** (Regs §4.1.2, §4.1.9, §4.6.2): see the end of
  `research_notes/ADS course setup review/hult_policy_and_governance.md`.
