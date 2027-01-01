# Contributing

Contributions are welcome: a new research question, a probe, a foundations experiment, a bug fix, or a
correction to a result. This repository runs on a few firm conventions.

To **publish an essay or a study** through the public, reproducibility-first review process — fork, pull
request into the `contrib` branch, maintainer sign-off, merge — see [`PUBLISHING.md`](PUBLISHING.md).
`contrib` and `main` are branch-protected: every change is a pull request, CI re-derives each registered
number, and a merge needs one approving review. This file covers the code, probe, and house-style
conventions that a submission has to meet.

## Setup

```bash
python3 tools/start.py                         # or by hand, below; the script also validates the instrument
```

By hand, with Python 3.10 to 3.12 (3.13 or newer needs a C++ compiler for `graphillion`):

```bash
python3.12 -m venv venv && source venv/bin/activate    # or: uv venv --python 3.12 venv
pip install -r requirements.txt
```

A new study installs PyPhi 2.0 from `requirements-pyphi2.txt` on Python ≥ 3.13. That pin is
`wmayner/pyphi` `main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366` (version `2.0.0rc5.dev1415+g00b5adaf4`):
`Substrate` / `System` / `analyze`, with `pyphi.iit4_2023()` matching the published controls and
`pyphi.iit4_2026()` the Mayner, Marshall, and Tononi (2026) default. The control table is unchanged
from `4abcfc99` (`2.0.0rc5.dev1400`), from `bffcf18e` (`2.0.0rc5.dev338`), from `0b1f8d5f` (`2.0.0rc5.dev335`), from `a52dde98` (`2.0.0rc5.dev334`), from `f796ecdd` (`2.0.0rc5.dev333`), from `ce6ca31e` (`2.0.0rc5.dev332`), from `edbc1750` (`2.0.0rc5.dev311`), from `07793e66` (`2.0.0rc5.dev246`), from `929093f0` (`2.0.0rc5.dev206`), from `bfaef1f1` (`2.0.0rc5.dev191`), from `e2085e6e` (`2.0.0rc5.dev170`), from `799c4e67`, and from `134a8f31` (tag `v2.0.0rc4`). Confirm it with
`python -m org_frontier.pyphi2.controls` and `python -m org_frontier.pyphi2.run_instrument`.
Archived reproduction stays on `requirements.txt`: `wmayner/pyphi` `feature/iit-4.0` at
`b78d0e342d37175cbd55cf35a6d52ae035b4c50f` (`1.2.1.dev1470+gb78d0e342`, 26 December 2025).
`ci/reproduce.py` calls `pyphi.Network`, `pyphi.Subsystem`, and `pyphi.new_big_phi` on that pin.
Ternary and mixed-radix work in that corpus uses `third_party/pyphi_iit4_mv`, packaged on
`rogerSuperBuilderAlpha/pyphi@feat/multivalued-iit4-radix-k` (`3d96339a`). The legacy install
needs Python 3.10 or newer and fails with `requires a different Python` on an older interpreter.
Run probes and experiments from the repo root so `org_frontier.*` and `foundations.*` resolve.

## The research protocol

Lab work follows [`org_frontier/protocol/RESEARCH_PROTOCOL.md`](org_frontier/protocol/RESEARCH_PROTOCOL.md):
review prior work, research the literature, fix hypotheses and their nulls **before** computing, specify a
decision rule per hypothesis, run against the exact-Φ instrument, write the result up. The non-negotiable
gates:

- **Validate the instrument on a known control before any comparison.** A probe asserts that an
  established form reproduces its known verdict, then runs.
- **Compute, do not assert.** Check a claim against exact Φ rather than arguing it.
- **Report nulls and refutations as first-class results.** A refuted hypothesis is logged as refuted.
- **State the validation gap.** A computational result is evidence about the model, not the organization.

The empirical and bridge arms each ship a ready-to-run **handoff packet** for the survey, field, recurrence,
cognition, and qualitative work the sections below describe: a front-door README, the pre-registration
discipline, and a runnable scaffold. The five are indexed in
[`org_frontier/HANDOFF_PACKETS.md`](org_frontier/HANDOFF_PACKETS.md); start there to take an arm from a real
input to a verdict.

## Adding a probe or a question

- A probe is a `org_frontier/probes/probe_<slug>.py` script whose module docstring states the question,
  the hypothesis, the method, and the run command. It prints exact numbers and gets a row in
  [`org_frontier/probes/PROBES.md`](org_frontier/probes/PROBES.md) continuing the global numbering. That
  numbering is global across both standalone probe scripts and question probes and the rows are not in
  strict numeric order, so there is no scaffolder for a plain probe number — take the next free one as the
  current maximum plus one:
  `grep -oE '^\| [0-9]+' org_frontier/probes/PROBES.md | grep -oE '[0-9]+' | sort -n | tail -1`.
- A full question goes through the pipeline and lands under `org_frontier/questions/q<NN>_<slug>/`. Place
  it first with `python tools/build_catalog.py --find "<keywords>"` (the nearest prior questions, probes,
  and studies), then scaffold it with `python -m org_frontier.protocol.new_question --slug <slug>`, which
  copies [`org_frontier/protocol/template/`](org_frontier/protocol/template/) and names the probe stub.
  Open threads waiting for someone are in [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md).
- Reuse the shared infrastructure rather than rebuilding it: `org_frontier/classifier/`,
  `org_frontier/probes/lib.py`, `org_frontier/probes/_info.py`, `foundations/proxy_audit/exact_phi.py`.

## Adding a qualitative study

The empirical arm reads real coordination against the priors. A qualitative study lands under
`org_frontier/qualitative/<slug>/`, built from
[`org_frontier/qualitative/template/`](org_frontier/qualitative/template/). It may stand on its own as a
thick description of a coordination setting, or take one arrangement through the
[field protocol](org_frontier/field/PROTOCOL.md) to a verdict. See
[`org_frontier/qualitative/README.md`](org_frontier/qualitative/README.md) for the arm,
[`METHODS.md`](org_frontier/qualitative/METHODS.md) for the methods, and
[`TOPICS.md`](org_frontier/qualitative/TOPICS.md) for the open agenda.

The pre-commitment discipline carries over in qualitative form: commit the coding scheme, interview guide,
and bit calibration **before** the fieldwork, so the git history shows the questions were fixed before the
answers. A qualitative study registers no number in `ci/reproduce.json`, since it computes none; the
`directory-current` check confirms it is indexed once you run `python tools/build_index.py`.

## Adding a recurrence experiment

The recurrence program pairs exact Φ with cross-recurrence quantification: Φ reads a coordination model's
structure, cross-recurrence reads a run of it. Work lands under `org_frontier/recurrence/`, building on
[`crqa.py`](org_frontier/recurrence/crqa.py) (the measures and the trajectory generator) and the existing
Φ harnesses. Each experiment script is seeded so its numbers reproduce, and its findings go in a paired
markdown file. See [`org_frontier/recurrence/README.md`](org_frontier/recurrence/README.md) for the arm
and [`CONCEPTS.md`](org_frontier/recurrence/CONCEPTS.md) for what each measure indexes and how Φ and CRQA
differ. The pre-commitment and report-the-nulls rules apply as in the computational program.

## Adding a survey study

The survey program is the human-subjects arm: self-report measuring algorithmacy as a lived competence in
workers inside a real coordination arrangement. Work lands under `org_frontier/survey/<study>/`, with the
instrument, scoring, hypotheses, and analysis plan committed **before** any data, the pre-commitment
discipline in its human-subjects form. A study carries its consent and ethics materials, and reports no
`ci/reproduce.json` number until it has data; the `directory-current` check confirms it is indexed. See
[`org_frontier/survey/README.md`](org_frontier/survey/README.md) for the arm and its first pre-registered
panel study.

## Register your numbers for CI

Every number a submission reports has to reproduce from a committed script. Add an entry to
[`ci/reproduce.json`](ci/reproduce.json) for each claimed result: a `name`, the `cmd` to run from the
repo root, and the `expect` strings its output must contain (include the number verbatim). Run
`python ci/reproduce.py` locally to confirm it passes before opening the PR.

A pull request runs only the checks it could have affected — the instrument control (`"core": true`)
plus the checks for studies whose files the PR changed. The full manifest is reproduced nightly by
`reproduce-all-nightly.yml`. Keep checks fast and deterministic; a check that takes minutes (a
whole-space sweep, exact Φ past a few nodes) gets `"slow": true`, which keeps it out of the per-PR gate
and leaves it to the nightly job.

A contribution that registers no number — a qualitative or survey study — still triggers the `core`
instrument control on the per-PR gate, and that control needs a working PyPhi environment (Python 3.10+).
CI runs it for you on every PR, so a contributor without a compute environment verifies locally with the
four index `--check`s (`build_index.py`, `build_map.py`, `build_catalog.py`, `build_research_index.py`)
and lets CI run the control. The study stands on `directory-current`: once `python tools/build_index.py` indexes it, the gate
confirms it is listed.

## Test & Reproducibility Policy

- **CI must pass.** Every pull request must pass the required continuous-integration checks before merge: `reproduce` ([`reproduce.yml`](.github/workflows/reproduce.yml), which reruns the core instrument controls and the registered checks for the studies a pull request changes), `ruff check` ([`lint.yml`](.github/workflows/lint.yml)), and `Analyze (python)` (CodeQL, [`codeql.yml`](.github/workflows/codeql.yml)). A pull request must also keep the repository [REUSE 3.3 compliant](https://api.reuse.software/info/github.com/rogerSuperBuilderAlpha/algorithmacy-lab) (`reuse lint`).
- **New modules and studies ship checks.** A new module, probe, or study that reports a number registers an automated, reproducible verification check in [`ci/reproduce.json`](ci/reproduce.json), as described under [Register your numbers for CI](#register-your-numbers-for-ci), so CI can rerun it.
- **Bug fixes add regression checks where feasible.** A fix for a result that did not reproduce, or for a defect in shared code, should add or extend a registered check that fails before the fix and passes after it, where the check can run deterministically and within the per-PR time budget.

## Prose

All prose follows the house style in [`CLAUDE.md`](CLAUDE.md), its current rules: claim-first paragraphs,
named agents in active voice, first person only for authorial labor (I searched, I coded), no sentence
commenting on the paper's own rigor, no emphasis-marker openers, section titles as short noun phrases, and
the flow self-check run on each paragraph. Citations resolve to real sources.

## Git and the two repositories

This tree contains a separate, private dissertation repo nested at `dissertation/`, gitignored here. Where
you run git from decides the remote. Read [`REPO_LAYOUT.md`](REPO_LAYOUT.md) before committing, and never
`git add -f dissertation/`.

Remote visibility is mandatory, and it starts before the first edit. The full command block is in
[`AGENTS.md`](AGENTS.md) under **Remote visibility**.

1. **Branch and push first.** `git fetch --all --prune`, create a branch off `origin/contrib`, and
   `git push -u origin <branch>` before substantive work. Open a draft pull request into `contrib`
   with the first commit. `main` and `contrib` are protected.
2. **Push every meaningful step.** Commit the hypotheses before the results, and `git push` after that
   commit and after every later probe, artifact, or checkpoint. Remote state is the recoverable state.
3. **Read the other open work.** `git branch -r --sort=-committerdate`, recent commits across those
   branches, and `gh pr list --state open`, before starting and again while working. When another
   branch or open pull request already covers the question, join it or stop.

## Reporting a problem

Open an issue with the probe or experiment name, the exact command, and the output. A result that does not
reproduce from the committed script is a bug worth filing.

## Developer Certificate of Origin (DCO)

By contributing, you certify that you wrote the contribution or otherwise have the right to submit it under this project's [MIT License](LICENSE), as set out in the [Developer Certificate of Origin 1.1](https://developercertificate.org/). Sign off each commit to record that certification:

```bash
git commit -s
```

The sign-off adds a `Signed-off-by: Your Name <your.email@example.com>` line to the commit message, using the name and email from your git configuration.
