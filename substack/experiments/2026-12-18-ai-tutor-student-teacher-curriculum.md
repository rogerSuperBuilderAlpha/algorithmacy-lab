# An AI Tutor Can Push the Teacher Out, but Only Parity-Style Feedback Brings the Whole Classroom Together

*2026-12-18 · study: `org_frontier/studies/ai_tutor_student_teacher_curriculum_n4/`*

When an AI tutor and an automated grading system work together, the teacher can be left out of the loop. We modeled a four-part classroom: a Student (`S`), a Teacher (`T`), an AI Tutor (`A`), and an Automated Assessment (`E`). We used exact Integrated Information Theory (IIT 4.0) to ask which parts form the system's irreducible core. We swept how tightly the AI tutor and assessment close into an automated loop (`a_auto`) against how strongly the teacher stays in the loop through formative teaching (`p_teach`), under three mastery/feedback rules (`AND`, `XOR`, `MAJ`), plus a noise sweep. That is 135 exact cells and 23,760 `sia` evaluations.

## What we found

- **Full automation pushes the teacher out, but it doesn't always hand the core to the AI and the grader.** At full automation with no teacher involvement (`a_auto = 1, p_teach = 0`), the teacher is in the core **0%** of the time under all three rules, and the whole four-part classroom never is. Under `XOR`, the automated triad `{S, A, E}` is the core on **100%** of positive states. Under `AND` and `MAJ`, the AI–assessment pair and the automated triad together win only **35.7%** and **37.5%** of positive states; the rest split into student–tutor, student–assessment, and tutor–assessment pairs.
- **The teacher drops out earlier under majority rules.** With no teacher-in-the-loop pedagogy, teacher inclusion falls steadily to 0% at `a_auto = 0.75` under `AND` and `XOR`, and already at `a_auto = 0.5` under `MAJ`.
- **Putting the teacher back in the loop unites all four only under `XOR`.** At full automation, raising teacher involvement to `p_teach = 1` makes the full `{S, T, A, E}` classroom the core on **100%** of states under `XOR`. Under `AND` it happens on just **6.25%** of states. Under `MAJ` it never happens: 14 of 16 states end in exact ties among pairs, even though the whole classroom is integrated on several of them.
- **Assessment only matters once automation starts.** With no automation, nothing in the model reads the assessment, so the whole-classroom score is zero and the cores are pairs and triads of student, teacher, and AI tutor.
- **Noise weakens integration, and the teacher-steered classroom holds up better.** Integration falls as noise rises and reaches zero at `eps = 0.50`. At `eps = 0.30`, the teacher-steered automated classroom still has a full four-part core on 100% of `XOR` states and 6.25% of `AND` states, while closed automation has none.

## Why it matters

Automating tutoring and grading reliably sidelines the teacher, but what replaces the teacher depends on how the parts combine. Keeping the teacher involved restores a single integrated classroom only when feedback combines in a parity-like way; under majority-style feedback, teacher involvement leaves the classroom split into tied pairs. Bringing the teacher back is not by itself enough to make the classroom whole.

All hypotheses were pre-registered before the runs. Controls passed. We also logged seven PyPhi 4.0 issues found during the runs, including a 20x–23x slowdown when the connectivity matrix is left unspecified, ghost edges that slow computation 43x–53x, and `maximal_complex()` silently picking one winner among tied cores.
