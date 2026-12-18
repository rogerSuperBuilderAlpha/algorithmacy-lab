# When the Resume Screener and the Resume Coach Lock Each Other In

*Algorithmic hiring, ATS screening, and applicant-employer decoupling, measured with exact IIT 4.0 (n = 4).*

Study: [`org_frontier/studies/algorithmic_hiring_ats_decoupling_n4`](../../org_frontier/studies/algorithmic_hiring_ats_decoupling_n4/FINDINGS.md)

## The question

Many applicants now use AI coaches that rewrite resumes to match the keywords an applicant tracking system (ATS) looks for. The ATS vendors then change their filters to catch coached resumes. Meanwhile some employers add structured work samples, where the hiring manager judges the applicant's work directly.

We model four parties: the Applicant `A`, the ATS `F`, the Hiring Manager `H`, and the AI Resume Coach `K`. Two knobs vary. `g` is how strongly the ATS and the coach adapt to each other, which weakens the true signal from applicant to screener to manager. `s` is how much the manager relies on a direct work sample from the applicant. We compute exact IIT 4.0 integrated information for every subsystem, under three screening rules (`AND`, `XOR`, `MAJ`), and ask which group is the irreducible core.

## What we found

**The four parties never form one integrated system.** In all 75 main settings the full pipeline `{A, F, H, K}` was never the maximal complex. The core is always a pair or a trio.

**Full gaming locks the ATS and the coach into their own loop.** At `g = 1` with no work sample, the pair `{F, K}` is the core in all 16 states, for every rule. The applicant and the hiring manager are in the core 0% of the time. The hiring process still runs, but its causal core is the contest between the screener and the coach.

**This starts early.** Without work samples, `{F, K}` takes over at `g = 0.25` for `AND` and `MAJ`, and at `g = 0.50` for `XOR`. Before any gaming, the core depends on the rule: `XOR` keeps the trio `{A, F, H}` in all states, `MAJ` keeps only `{F, H}`, and `AND` splits between the two, with half the states reducible.

**Work samples help, but only while gaming is not total.** At `g = 0.75`, full work-sample evaluation makes `{A, H}` the core in 16 of 16 states under `AND` and 14 of 16 under `MAJ`, but only 4 of 16 under `XOR`. At full gaming `g = 1`, partial work samples change nothing: `{F, K}` still wins every state up to `s = 0.75`. At `s = 1`, the applicant-manager pair `{A, H}` and the screener-coach pair `{F, K}` tie exactly in all 16 states for all three rules. The pipeline splits into two separate loops of equal strength rather than reuniting.

**Rules matter less than expected.** Four-node integration is near zero everywhere. Averaged over the grid, `XOR` has the largest value (`0.0057` bits), then `AND` (`0.0007`), then `MAJ` (`0`).

## PyPhi notes

While running these experiments we logged 7 PyPhi 4.0 issues, including a conversion round trip that makes `infer_cm()` add 596 spurious edges across 75 networks from `2e-16` drift, `cm=None` slowdowns of up to 80x, and `maximal_complex()` silently returning one side of the `{A, H}` / `{F, K}` tie. Details are in `results/pyphi_audit.json`.

## Limits

This is a stylized binary model, not data from real hiring. It shows what the causal structure of this design implies, not what any specific ATS does.
