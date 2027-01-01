# Getting started

This is the contributor path from a fresh clone to a pull request, by hand. It does not depend
on any automation: the `org_frontier/protocol/question_pipeline.js` orchestration runs the same
stages but needs the Claude Code Workflow tool, which an ordinary contributor does not have. The
manual path below is the authoritative one, and the protocol calls it the fallback for exactly
that reason.

## 0. Put the work on the remote first

Do this before the environment, the scaffold, or any edit. A local branch nobody else can see is not
a start. `main` and `contrib` are protected; the push target is the working branch. The full rule is
**Remote visibility** in [`AGENTS.md`](AGENTS.md).

```bash
git fetch --all --prune
git branch -r --sort=-committerdate
git for-each-ref --sort=-committerdate --format='%(committerdate:short) %(refname:short) %(subject)' refs/remotes | head -30
gh pr list --repo rogerSuperBuilderAlpha/algorithmacy-lab --state open --limit 40
git checkout -b study/your-slug origin/contrib          # fork: upstream/contrib, then push to origin
git push -u origin study/your-slug
```

Read those branches and pull requests before you pick a slug. When one of them already covers the
question, join it or stop. After this push, commit and `git push` again at every meaningful step
(hypotheses, probe, findings, index). Open a draft pull request into `contrib` with the first commit,
and keep it current. Repeat the fetch and the `gh pr list` before a long run and before you mark the
pull request ready.

## 1. Environment

PyPhi's IIT-4.0 line requires **Python 3.10 or newer**. Check your interpreter first — a stock machine's
default `python3` is often 3.9, and the install below fails with `requires a different Python` if it is.
Build the venv with an explicit modern interpreter when the default is too old:

```bash
python3 --version                 # use python3.12 (or 3.10, 3.11) explicitly on the next line if this is older or 3.13+
python3.12 -m venv venv           # or: uv venv --python 3.12 venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

`python3 tools/start.py` does this whole section in one command, then validates the instrument and prints
two verdicts. On Python 3.13 or newer the install needs a C++ compiler, because `graphillion` has no
prebuilt wheel there; it fails with `x86_64-linux-gnu-g++: No such file or directory` without one. Python
3.10 to 3.12 install from prebuilt wheels.

New studies install PyPhi 2.0 from `requirements-pyphi2.txt` on Python ≥ 3.13, in its own
environment. That file pins `wmayner/pyphi` `main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366`
(version `2.0.0rc5.dev1415+g00b5adaf4`): `Substrate`, `System`, and `analyze()`, with `pyphi.iit4_2023()`
reproducing the published controls and `pyphi.iit4_2026()` the Mayner, Marshall, and Tononi (2026)
default. The control table is unchanged from `4abcfc99` (`2.0.0rc5.dev1400`), from `bffcf18e` (`2.0.0rc5.dev338`), from `0b1f8d5f` (`2.0.0rc5.dev335`), from `a52dde98` (`2.0.0rc5.dev334`), from `f796ecdd` (`2.0.0rc5.dev333`), from `ce6ca31e` (`2.0.0rc5.dev332`), from `edbc1750` (`2.0.0rc5.dev311`), from `07793e66` (`2.0.0rc5.dev246`), from `929093f0` (`2.0.0rc5.dev206`), from `bfaef1f1` (`2.0.0rc5.dev191`), from `e2085e6e` (`2.0.0rc5.dev170`), from `799c4e67`, and from `134a8f31` (16 October 2026; tag
`v2.0.0rc4`). The archived corpus still installs from `requirements.txt`, which pulls PyPhi's
IIT-4.0 line and `phyid` from git and needs network access. That line is `wmayner/pyphi`
`feature/iit-4.0` at `b78d0e342d37175cbd55cf35a6d52ae035b4c50f` (`1.2.1.dev1470+gb78d0e342`,
26 December 2025). `ci/reproduce.py` runs it through `pyphi.Network`, `pyphi.Subsystem`, and
`pyphi.new_big_phi`. Ternary and mixed-radix forms in that corpus use `third_party/pyphi_iit4_mv`,
packaged on `rogerSuperBuilderAlpha/pyphi@feat/multivalued-iit4-radix-k` (`3d96339a`, pull request
#1). Do not install the two pins in one environment. Run the commands below from the repo root.
`org_frontier.*` and `foundations.*` resolve from there.

## 2. Confirm the instrument before you trust anything

```bash
python -m org_frontier.classifier.validate
```

On PyPhi 2.0 (`requirements-pyphi2.txt`, Python ≥ 3.13), the gate for a new study is:

```bash
python -m org_frontier.pyphi2.run_instrument
python -m org_frontier.pyphi2.controls
```

This must print `Instrument validated`. It checks two controls — a decoupled form that must read
`dyadic`, a fully coupled form that must read `triadic` — plus the built-in regression forms. If
it fails, stop: no verdict is trustworthy until it passes. This control gate is non-negotiable and
every probe you write repeats it.

## 3. Run an existing experiment

```bash
python -m org_frontier.probes.probe_control          # Probe 7, about two seconds
```

A "probe" is one script that tests one hypothesis with exact Φ and prints a verdict. Probe 7 tests the
thesis's own clause: a mediator that follows one party alone reads dyadic, mutual veto and either-forces
read triadic. Exact Φ grows fast with node count, so check a probe's FINDINGS or docstring for its
runtime before running it; `probe_conjunctive_law` goes to seven nodes and takes about nine minutes. The log of
every probe run is `org_frontier/probes/PROBES.md`; the worked end-to-end question is
`org_frontier/questions/q43_thompson_interdependence/`. Read one of each before writing your own.

## 4. The model in one paragraph

A coordination form is a small Boolean dynamical system. Each party — Worker (`W`), the
mediating System (`S`), Counterpart (`C`), and any others — is a node whose next value is a fixed
function of the current node values. `classify_rules(rules, labels)` returns a verdict:
`Φ_MIP = 0` means the form factors along a party-line cut (**dyadic** → literacy); `Φ_MIP > 0`
means no cut factors it (**triadic** → algorithmacy). `major_complex(rules, labels)` returns which
nodes form the irreducible core. Rules are little-endian: `rules[j](x)` reads `x[0], x[1], ...` and
returns node `j`'s next bit.

```python
from org_frontier.probes.lib import verdict, major_complex
rules  = [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]]  # W'=S, S'=W∧C, C'=S
labels = ("W", "S", "C")
v = verdict(rules, labels)                 # v.structure -> "triadic", v.max_phi -> 2.0
core, phi = major_complex(rules, labels)   # ("W","S","C"), 2.0
```

The shared API lives in `org_frontier/classifier/classifier.py` (`classify_rules`,
`tpm_from_rules`, `cm_from_rules`), `org_frontier/probes/lib.py` (`verdict`, `major_complex`,
`max_phi_float`), and `foundations/proxy_audit/exact_phi.py` (`exact_big_phi`, `reachable_states`).
Exact Φ is feasible up to roughly 10–12 nodes; keep forms small.

## 5. Place your question, then scaffold it

The lab has asked many questions already, and the protocol's first stage is to place a new one against
them. Search the generated catalog with your question's keywords:

```bash
python tools/build_catalog.py --find "majority quorum mediator"
```

It prints the nearest prior questions, probes, studies, and open threads, each with its one-line
finding and reproduce command. If a row answers your question, cite it and stress it instead of
re-asking. If a row answers a neighbor, your study is the residual. If nothing is close, scaffold it.
If you have no question of your own yet, [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) lists what is
waiting for someone, with what each thread needs and its first command; set a row to `claimed` in the
pull request that takes it.

```bash
python -m org_frontier.protocol.new_question --slug your_slug \
    --question "Your one-line research question"
```

This copies `org_frontier/protocol/template/` to `org_frontier/questions/q<NN>_<slug>/`, names the
probe stub `probe_<slug>.py`, creates `results/` and `literature/`, fills in the next free question
number and probe number, and prints the next steps. Read
`org_frontier/protocol/RESEARCH_PROTOCOL.md` for what each artifact (`review.md`, `hypotheses.md`,
`methods.md`, the `probe_*.py` scripts, `FINDINGS.md`, `paper.md`) must contain.

The one rule that makes the record credible: **commit `hypotheses.md` before you compute the
results.** The git history is the evidence that the claims were fixed first;
`python ci/precommit_audit.py origin/contrib..HEAD` reports the order for every question directory
your branch touches.

For qualitative research — reading a real coordination setting against the priors through interviews,
observation, or document work — start instead from
[`org_frontier/qualitative/`](org_frontier/qualitative/): the arm's [README](org_frontier/qualitative/README.md),
its [methods](org_frontier/qualitative/METHODS.md), the open [topics](org_frontier/qualitative/TOPICS.md), and
the study [template](org_frontier/qualitative/template/). The same pre-commitment rule applies in qualitative
form: commit the coding scheme before the fieldwork.

For the recurrence program — pairing exact Φ with cross-recurrence quantification, the behavioral reading of
how the parties' states track each other — start from [`org_frontier/recurrence/`](org_frontier/recurrence/):
the arm's [README](org_frontier/recurrence/README.md) and [CONCEPTS.md](org_frontier/recurrence/CONCEPTS.md),
then the worked [bridge demonstration](org_frontier/recurrence/bridge_demo.py) and its
[findings](org_frontier/recurrence/FINDINGS.md). Each experiment script is seeded so its numbers reproduce.

For the survey program — the human-subjects arm measuring algorithmacy as a lived competence through
self-report — start from [`org_frontier/survey/`](org_frontier/survey/): the arm's README and its first
pre-registered three-wave panel study. The same pre-commitment rule applies in survey form: commit the
instrument, scoring, and hypotheses before any data.

## 6. Register your numbers and check reproduction

Every published number is re-derived by CI from its script. After your probes run, add one entry
per number to `ci/reproduce.json`:

```json
{
  "name": "your-check-name",
  "cmd": "python -m org_frontier.questions.q<NN>_<slug>.probe_<slug>",
  "expect": ["a verbatim substring of the probe's stdout, including the number"],
  "timeout": 300,
  "source": "org_frontier/questions/q<NN>_<slug>/FINDINGS.md"
}
```

The `expect` strings must appear verbatim in the command's stdout, so copy them from a real run —
match the printed precision (`Φ=2.000`, not `Φ = 2.0`). Then confirm it passes locally:

```bash
python ci/reproduce.py your-check-name      # one check
python ci/reproduce.py                       # the full manifest
```

## 7. Refresh the generated indexes

The README carries a generated directory of every question, study, essay, and review
(`tools/build_index.py`), and `catalog.json` is the searchable index the placement step reads.
Regenerate both so your work shows up:

```bash
python tools/build_index.py
python tools/build_catalog.py
```

A pull request from this repo regenerates them automatically; a pull request from a fork cannot, and
the `directory-current` and `catalog-current` CI checks fail if either is stale, so run both before
pushing.

## 8. Open a pull request

The branch has been on the remote since section 0, and every meaningful step since then has been
pushed. Work lands through a pull request into `contrib`. Read `REPO_LAYOUT.md` first if you have not —
this tree nests a second, private git repo under `dissertation/`, and the directory you run git
from decides which repo you touch.

Fetch again and re-read the open branches and pull requests before you open or update the pull
request. Working from a fork, add this repository as `upstream` once, branch off its `contrib`, and
push the working branch to your fork:

```bash
gh repo fork rogerSuperBuilderAlpha/algorithmacy-lab --clone   # or fork on GitHub and clone yours
cd algorithmacy-lab                  # --clone already adds `upstream`; a hand-made clone needs `git remote add upstream https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab.git`
git fetch --all --prune
git checkout -b study/your-slug upstream/contrib
git push -u origin study/your-slug                       # immediately, before the edits
git add <your files> && git commit -m "..."              # hypotheses first; push after this and every later step
git push
gh pr create --repo rogerSuperBuilderAlpha/algorithmacy-lab --base contrib --draft
```

With write access to this repository, `origin` is the lab and the fork lines are not needed: branch
off `origin/contrib` and `git push -u origin study/your-slug` before editing. Mark the draft ready
when the definition of done in `AGENTS.md` is met.

`PUBLISHING.md` describes the four-pass review your PR will get (reproduction, pre-commitment
audit, argument, prose) and `CONTRIBUTING.md` covers house style.
