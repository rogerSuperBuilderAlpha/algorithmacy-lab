## Summary

<!-- What this pull request changes. If it reports a result, state the claim. -->

## Scope

<!-- In-silico results are evidence about the model. Say so when a reader could take them as a claim about a real organization. Write "docs only" when that is accurate. -->

## Reproduce

<!-- List the exact commands a reviewer runs. Example: `python ci/reproduce.py <check-name>`. Write "no registered number" when the change reports none. -->

- [ ] Reproduction checks pass locally (`python ci/reproduce.py` for the checks this pull request registers), or this pull request registers no number and the note above says so.
- [ ] For a study, `python ci/precommit_audit.py origin/contrib..HEAD` shows the hypotheses committed before the results.

## Checklist

Aligned with [CONTRIBUTING.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/contrib/CONTRIBUTING.md) and [PUBLISHING.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/contrib/PUBLISHING.md).

- [ ] I read the open branches and pull requests. This work does not duplicate one already in flight.
- [ ] This pull request targets `contrib`.
- [ ] The instrument was validated on a known control before any comparison (`python -m org_frontier.classifier.validate`), or this pull request computes no verdict.
- [ ] Nulls and refutations are reported where the work tests a hypothesis.
- [ ] I did not hand-edit generated index files. Regenerate them with the generators, or leave them for the `update-directory` workflow on a same-repo pull request. A fork pull request must regenerate locally before pushing, because that workflow cannot push to a fork.
  - `README.md` (the generated directory between the `tools/build_index.py` markers)
  - `MAP.md` (`python tools/build_map.py`)
  - `catalog.json` (`python tools/build_catalog.py`)
  - `research-atlas/snapshot.json` (`python research-atlas/build_snapshot.py`)
- [ ] I did not force-add `dissertation/`. The directory a git command runs from decides the remote. See [REPO_LAYOUT.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/contrib/REPO_LAYOUT.md).
- [ ] Prose follows the house style in [CLAUDE.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/contrib/CLAUDE.md).

## Reviewer notes

<!-- Anything a reviewer should know: runtime, a check marked slow, a null result, a conflict disclosed. -->
