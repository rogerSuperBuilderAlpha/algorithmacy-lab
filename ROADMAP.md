# Roadmap: open-source and research infrastructure

This roadmap covers the repository's open-source engineering, release, archival, and research-software infrastructure. It makes no claims or predictions about research findings. Dates record completed milestones; planned items carry no promised date unless one is stated.

## Releases and provenance

- **Done.** `v0.1.0` was tagged on 2026-05-30, and `v0.2.0` was published on 2026-12-18.
- **Done.** Releases from `v0.2.0` onward are built by [`release.yml`](.github/workflows/release.yml), which attaches the source archive, `SHA256SUMS.txt`, Sigstore keyless signature bundles (`*.sigstore.json`), and a SLSA provenance v1 attestation (`*.intoto.jsonl`). [`SECURITY.md`](SECURITY.md#verifying-releases) shows how to verify them.
- **Ongoing.** Each future tagged release is published through the same signed, attested workflow. The latest release on `main` is the supported version, as stated in the [Release Maintenance & Archival Policy](GOVERNANCE.md#release-maintenance--archival-policy).

## Archival and persistent identifiers

- **Done.** Zenodo archives releases under the concept DOI [10.5281/zenodo.25382526](https://doi.org/10.5281/zenodo.25382526); version 0.2.0 is [10.5281/zenodo.25382527](https://doi.org/10.5281/zenodo.25382527). Deposit metadata is in [`.zenodo.json`](.zenodo.json).
- **Done.** Both DOIs are registered with DataCite, and the version DOI is indexed in the OpenAIRE Research Graph.
- **Done.** Software Heritage archives the repository; the snapshot recorded in [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json) is `swh:1:snp:a23cd3d84037967475006e78c509d995b062c3c0`.
- **Done.** Citation and packaging metadata ship in [`CITATION.cff`](CITATION.cff) (Citation File Format 1.2.0), [`codemeta.json`](codemeta.json) (CodeMeta), and [`ro-crate-metadata.json`](ro-crate-metadata.json) (RO-Crate 1.1).
- **Planned.** Keep each new tagged release archived on Zenodo and Software Heritage, and refresh the recorded SWHID when a newer snapshot is taken.

## OpenSSF security posture

- **Current (2026-12-18).** The project holds the [OpenSSF Best Practices](https://www.bestpractices.dev/projects/18350) Passing badge at 100%, with Silver criteria at 78%. [OpenSSF Scorecard](https://scorecard.dev/viewer/?uri=github.com/rogerSuperBuilderAlpha/algorithmacy-lab) scores the repository 8.4/10.
- **In progress.** Document the remaining Silver criteria in repository files, starting with this roadmap, the test and reproducibility policy in [`CONTRIBUTING.md`](CONTRIBUTING.md#test--reproducibility-policy), and the public interfaces in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md#public-interfaces), with the goal of reaching the Silver badge.
- **Ongoing.** Keep Scorecard checks green through pinned GitHub Actions, hash-locked CI dependencies ([`ci/requirements-ci-hashed.txt`](ci/requirements-ci-hashed.txt)), CodeQL analysis, and signed releases.

## Licensing compliance

- **Done.** Every file carries SPDX license and copyright information through [`REUSE.toml`](REUSE.toml), and the repository is [REUSE 3.3 compliant](https://api.reuse.software/info/github.com/rogerSuperBuilderAlpha/algorithmacy-lab).
- **Ongoing.** Keep `reuse lint` passing on every change.

## `irreducibility-pipeline` packaging

- **Done.** [`irreducibility-pipeline/`](irreducibility-pipeline/) is packaged with [`pyproject.toml`](irreducibility-pipeline/pyproject.toml) (version 0.1.0, MIT, Python 3.10 or newer), exposes the `irreducibility` package with the module entry points `python -m irreducibility.validate`, `python -m irreducibility.encode_check`, and `python -m irreducibility.analyze`, and verifies its reference results with `python reproduce.py` (17 checks) and `pytest -q`.
- **Planned.** Prepare `irreducibility-pipeline` for submission to the Journal of Open Source Software (JOSS) or a comparable peer-reviewed software venue. The package was added to this repository on 2026-10-27, and JOSS expects about six months of public development history, so a submission is planned for after late April 2027.

Progress and proposals are tracked through [GitHub issues](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/issues) and pull requests.
