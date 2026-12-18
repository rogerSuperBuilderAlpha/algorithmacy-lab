---
key: dhanorkar2026
apa: "Dhanorkar, S., Passi, S., & Vorvoreanu, M. (2026). Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents. In *Proceedings of the 2026 ACM Conference on Fairness, Accountability, and Transparency* (pp. 6438–6465). ACM. https://doi.org/10.1145/3805689.3812402"
authors: "Dhanorkar, Shipi; Passi, Samir; Vorvoreanu, Mihaela"
year: 2026
title: "Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents"
venue: "FAccT '26"
volume: ""
issue: ""
pages: "6438–6465"
doi: "10.1145/3805689.3812402"
url: "https://arxiv.org/abs/2606.05391"
type: proceedings
facets: [F1, F10, F11]
claims: [c3, c7]
role: support
load: load-bearing
read_depth: partial
object_read: "version: arXiv:2606.05391v1, 3 Jun 2026 (submitted version, 28 pp.), not the FAccT '26 version of record; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/dhanorkar2026/dhanorkar2026.pdf (copied from the spaces library, same file) and dhanorkar2026.txt (pdftotext -layout); sha256 (PDF): 72f43af45bba81b46d168dc3f7989621871fd2f603503c37c33788d26ae1c10b; sha256 (txt): a42bca97f9e99f9072253a56dca125c2d33bd0fe3406f56b8d04c05c29468504; parts read: abstract and §1 (pp. 1–3), sample description (pp. 5–6), §4 a priori control challenges (p. 8) and post hoc review heuristics (pp. 12–13), §5.1–5.4 Discussion (pp. 14–16), §6 Limitations (p. 16); text-layer search for fatigue, stress, burden, cognitive load, exhaustion, tired, strain, workload, overwhelm, mental, time pressure, manager, accountability, team; reference fields from crossref.json; date read: 2026-12-18"
verified: corrected
verified_against: "dhanorkar2026.pdf (sha256 72f43af4…, arXiv:2606.05391v1) and crossref.json; FAccT version of record not read; verifier V6, 2026-12-18"
prior_cards: [spaces:dhanorkar2026]
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in part (preprint; sections in object_read).

Dhanorkar, Passi and Vorvoreanu (all Microsoft) interviewed 17 experienced developers who use software
agents, 12 of them at the authors' own company (p. 6). They find at least four forms of "emergent
oversight work": a priori control, co-planning, real-time monitoring and post hoc review (abstract,
p. 1). Oversight is preventive and proactive as well as reactive. Developers meet situated challenges,
such as reviewing agent-generated code, with heuristics: test results stand in for code correctness,
plans stand in for agent working, and skimming becomes the main way of processing output (p. 14). The
authors read these as "bounded rationality" adaptations, "not lazy shortcuts" (pp. 14–15).

Two framing points matter here. First, oversight falls on users: governance frameworks mandate
oversight "without thoroughly examining or specifying what it looks like in practice", and "It often
falls on users to do oversight in their context" (p. 2). Second, the authors name a new role, the
"developer-manager", in which coding becomes secondary to oversight, and they expect a legal oversight
mandate (EU AI Act Art. 14) to create "tensions with the efficiency-driven heuristics" they saw (p. 15).

Strain: none measured. "Time pressure" appears once, as context (p. 2). The paper cites work on "the
additional burden of verifying GenAI outputs" (Venkit et al., p. 5) but reports no fatigue, stress or
workload finding of its own. The developers are individual users; one quote shows the agent set-up chosen
by "another team" (~~p. 8~~ **[V6: p. 7]**), the only trace of other parties shaping the oversight.

## What the paper uses it for

- **c3 (checking AI output is labour).** Support. The paper names "oversight work" as work with forms,
  challenges and coping heuristics, observed in practice.
- **c7 (organizations install supervision).** Support on two points: mandated oversight lands on users
  (p. 2), and the "developer-manager" role shifts the job toward oversight (p. 15). The source does not
  say organizations design this posture on purpose, and it does not count a strain cost.
- **Bearing on gap D.** Oversight heuristics (tests as guarantees, plans as proxies) show workers
  substituting predictability-creating objects for exhaustive checking, which a coordination reading
  could use; the authors do not use coordination theory.

## Loci

Matched against dhanorkar2026.txt (object_read). Page numbers are the arXiv preprint's, not FAccT's.

- p. 1 (abstract): "We found at least four forms of emergent oversight work: a priori control, co-planning, real-time monitoring, and post hoc review."
- p. 1 (abstract): "We describe situated oversight challenges (e.g., difficulty reviewing agent-generated code) and outline heuristics developers adopt to address such challenges (e.g., using test results as guarantees for code correctness)."
- p. 2: "such frameworks assume that oversight is feasible without thoroughly examining or specifying what it looks like in practice. It often falls on users to do oversight in their context, ensure agents work properly, and fix agent mistakes and failures"
- p. 6: "Twelve of 17 participants work at the same large-scale tech organization as the authors."
- p. 7 [V6: was p. 8]: "I didn’t set up the exact agents that we use to assign tasks. We had to request from another team to have it integrated."
- p. 14: "Plans become proxies for agentic working, test results stand in for code correctness, and skimming becomes the main information processing mechanism."
- p. 15: "These are not lazy shortcuts but necessary adaptations users do to “practically accomplish” [42, 111] oversight by working around constraints."
- p. 15: "The traditional ‘craftsman’ model of software engineering is giving way to a new role: the ‘developer-manager’, wherein hands-on coding is increasingly becoming secondary to the work of oversight."
- p. 15: "for engineering organizations, human oversight is evolving from a best practice into a strict legal mandate [1], likely creating tensions with the efficiency-driven heuristics we saw in our study."

## Caution

- **Version.** Read the arXiv v1 (submitted version). The FAccT '26 version of record (pp. 6438–6465, CC
  BY per Unpaywall) is unread; page numbers above are not FAccT pages, and wording may differ. Crossref
  gives the FAccT pages.
- **Strain study fields.** Design: semi-structured interviews; strain measure: none; use volume: not
  measured (power users selected); supervision: four forms described qualitatively; setting and sample:
  17 experienced developers, 12 at one large tech company (the authors' employer), mostly small delegated
  tasks (p. 16).
- **Authors' employer.** All three authors are at Microsoft, as are most participants; treat the
  "developer-manager" framing alongside `microsoft2025` as one company's vocabulary.
- **Prior card (spaces).** Read abstract and §1 only; this card adds the sample, the heuristics, §5 and
  limitations.

## Verification

- **Date and agent:** 2026-12-18, verifier V6 (Fable subagent).
- **Verdict:** corrected (one page locator).
- **Bibliography (7 fields):** the three authors, the title, the FAccT '26 venue, pages 6438–6465, the DOI
  and 2026 all match crossref.json (issued 2026-06-25). The arXiv id and date (v1, 3 Jun 2026, 28 pp.) and
  the authors' Microsoft affiliations match p. 1 of the PDF. sha256 matches.
- **Quotations (9 of 9 checked):** all are verbatim. Eight sit on the stated page. The "another team"
  quotation sits on p. 7 (start of §4 Findings, under 4.1.1 A priori control), not p. 8. I corrected it in
  Loci and in What it argues.
- **Other claims (9 checked):** 17 developers, 12 at the authors' company (p. 6); "preventative and
  proactive" (abstract; the card paraphrases as "preventive"); "bounded rationality" (p. 14); "time
  pressure" once (p. 2); "additional burden of verifying" citing Venkit et al. (p. 5); EU AI Act Article
  14(4)(a) (p. 15); small delegated tasks (p. 16, Limitations). All hold.
- **Uses:** c3 and c7 are fair, and each states its limit (no strain counted; no claim of deliberate
  organizational design).
