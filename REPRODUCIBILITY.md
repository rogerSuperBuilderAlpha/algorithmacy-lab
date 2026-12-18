# Research Artifact & Reproducibility Guide

This guide collects the persistent identifiers, verification commands, and compliance records a reviewer needs to find, cite, rerun, and authenticate this repository. It follows the FAIR Principles for Research Software (FAIR4RS) and the ACM Artifact Review and Badging criteria for availability, functionality, and reusability.

## Persistent identifiers and archival

| Record | Identifier |
| --- | --- |
| Zenodo concept DOI (all versions) | [10.5281/zenodo.25382526](https://doi.org/10.5281/zenodo.25382526) |
| Zenodo version DOI (v0.2.0) | [10.5281/zenodo.25382527](https://doi.org/10.5281/zenodo.25382527) |
| Software Heritage snapshot | `swh:1:snp:c2004ab6094ca30146bd13b7235e85d31fae2979` |
| Author ORCID | [0009-0000-7262-1779](https://orcid.org/0009-0000-7262-1779) |

Citation and packaging metadata live in the repository root:

- [`CITATION.cff`](CITATION.cff) (Citation File Format 1.2.0) names the authors, version, release date, both DOIs, and the SWHID. GitHub renders it as "Cite this repository".
- [`codemeta.json`](codemeta.json) carries the same record in CodeMeta for software registries and indexers.
- [`.zenodo.json`](.zenodo.json) supplies the deposit metadata Zenodo reads when a release is archived.
- [`ro-crate-metadata.json`](ro-crate-metadata.json) packages the repository as an RO-Crate 1.1 research object, linking the license, author ORCID, DOIs, and SWHID.

Cite the concept DOI to refer to the software in general, and the version DOI to refer to the exact snapshot behind a result.

## Automated verification and environment

Every reported number is registered in [`ci/reproduce.json`](ci/reproduce.json), which lists 1,127 checks. Each check names a command and the exact strings its output must contain. Rerun the full manifest from the repository root:

```bash
python3 ci/reproduce.py
```

`python3 ci/reproduce.py NAME ...` runs named checks, and `--changed-file F` runs the core instrument controls plus the checks for studies whose files are listed in `F`. Continuous integration reruns the checks a pull request could affect on every pull request ([`reproduce.yml`](.github/workflows/reproduce.yml)).

The environment is pinned. [`requirements.txt`](requirements.txt) pins PyPhi to the IIT-4.0 line at an exact commit and supports Python 3.10 to 3.12 ([`CONTRIBUTING.md`](CONTRIBUTING.md) gives the setup commands). CI installs Python dependencies from [`ci/requirements-ci-hashed.txt`](ci/requirements-ci-hashed.txt) with `pip install --require-hashes`, so every installed file must match a recorded SHA-256 hash, and checks out `pyphi` and `phyid` at exact commits.

Two formalizations in Lean 4 (`leanprover/lean4:v4.36.0`) are built in CI: [`foundations/tractatus/`](foundations/tractatus/) and [`foundations/mind_and_world/`](foundations/mind_and_world/).

## Cryptographic provenance and release verification

Releases from `v0.2.0` onward are built and signed by [`release.yml`](.github/workflows/release.yml). Each carries the source archive, `SHA256SUMS.txt`, Sigstore keyless signature bundles (`*.sigstore.json`) for the archive and the checksums, and a SLSA provenance v1 attestation (`*.intoto.jsonl`) that records the workflow, commit, and artifact digests.

```bash
gh release download v0.2.0 --repo rogerSuperBuilderAlpha/algorithmacy-lab
sha256sum -c SHA256SUMS.txt
gh attestation verify algorithmacy-lab-v0.2.0.tar.gz --repo rogerSuperBuilderAlpha/algorithmacy-lab
```

[`SECURITY.md`](SECURITY.md#verifying-releases) gives the full sequence, including the `cosign verify-blob` commands for the signature bundles.

## Licensing and compliance

- **License.** The repository is released under the [MIT License](LICENSE).
- **REUSE 3.3.** Every file carries SPDX license and copyright information through [`REUSE.toml`](REUSE.toml), and the repository is registered as [REUSE compliant](https://api.reuse.software/info/github.com/rogerSuperBuilderAlpha/algorithmacy-lab).
- **OpenSSF.** The project holds the [OpenSSF Best Practices](https://www.bestpractices.dev/projects/18350) Passing badge, and [OpenSSF Scorecard](https://scorecard.dev/viewer/?uri=github.com/rogerSuperBuilderAlpha/algorithmacy-lab) scored it 8.4/10 on 2026-12-18.
- **Community health.** [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md), [`GOVERNANCE.md`](GOVERNANCE.md), and [`SECURITY.md`](SECURITY.md) document contribution, conduct, governance, and vulnerability reporting.
