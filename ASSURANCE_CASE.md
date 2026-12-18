# Security assurance case

This page is the security assurance case for algorithmacy-lab. It states the project's security requirements, describes the threat model and the trust boundaries, and argues that secure design principles have been applied and that common implementation weaknesses have been countered. It supports the [security policy](SECURITY.md), which covers reporting, response times, and release verification.

## 1. Security requirements

algorithmacy-lab is a public research repository. Readers clone it and run its Python and Lean 4 code locally to reproduce published numbers. It runs no network service, stores no user accounts or credentials, and implements no cryptography of its own. Its security requirements follow from that use:

1. **Integrity of the published record.** The code and results on `main`, and every tagged release, are what the maintainer published, and a reader can verify that a downloaded release is authentic.
2. **Safe execution for readers.** Cloning the repository and following the documented setup (`python3 tools/start.py`, `python3 ci/reproduce.py`) does not run code from an untrusted source or expose the reader's machine or credentials.
3. **No leaked secrets.** The public tree contains no credentials, tokens, or private keys.
4. **Controlled change.** Changes reach `main` only through pull requests and the repository's continuous-integration checks, and only the maintainer can merge them.
5. **Private, timely vulnerability handling.** Reports arrive through a private channel, are assessed against stated response targets, and are fixed on the supported branch.

## 2. Threat model

| Threat | Attacker capability assumed | Consequence if realized |
| --- | --- | --- |
| Tampered release or download | An attacker modifies a release archive in transit or on a mirror | Readers run altered code or cite altered results |
| Malicious contribution | A contributor opens a pull request that adds harmful code, a workflow change, or a dependency | Harmful code enters the tree or CI runs it |
| Workflow or CI compromise | A pull request or a compromised third-party GitHub Action abuses the workflow token or secrets | Unauthorized writes to the repository or leaked tokens |
| Dependency compromise | An upstream package or action is replaced or hijacked | Malicious code runs during setup, CI, or reproduction |
| Leaked credential | A token or key is committed to the public tree | Unauthorized access to the account or connected services |
| Loss of maintainer access | The single maintainer's account is compromised or lost | Unauthorized changes, or the project cannot continue |

Out of scope: the correctness of research claims (handled by the review in [PUBLISHING.md](PUBLISHING.md) and the reproduce gate), upstream projects such as PyPhi (report those to their maintainers), and the nested private dissertation repository, which is not part of this public tree. See "Scope" in [SECURITY.md](SECURITY.md).

## 3. Trust boundaries

1. **Reader's machine and downloaded content.** A reader trusts a clone or release archive only after checking where it came from. Release archives from `v0.2.0` onward carry SHA-256 checksums, Sigstore keyless signature bundles, and a SLSA build provenance attestation, and [SECURITY.md](SECURITY.md#verifying-releases) gives the verification commands.
2. **Outside contributor and repository.** Anyone can fork and open a pull request. Nothing from a fork enters `contrib` or `main` until the maintainer merges it. `main` and `contrib` are protected branches ([GOVERNANCE.md](GOVERNANCE.md)).
3. **Pull request code and CI runner.** Workflows run pull request code on GitHub-hosted runners. Workflow tokens default to `contents: read`, and no workflow uses `pull_request_target`, so pull request code does not receive a write token or repository secrets through that trigger.
4. **Repository and third-party code.** Python dependencies and GitHub Actions are third-party code. Dependencies are pinned in `requirements.txt`, `requirements-pyphi2.txt`, and `irreducibility-pipeline/pyproject.toml`; the PyPhi pins are exact upstream commits. The reproduce workflows install their Python dependencies from the hash-locked `ci/requirements-ci-hashed.txt` with `--require-hashes`.
5. **Maintainer account and repository settings.** Merging, releases, and settings changes require the maintainer's GitHub account.

## 4. Secure design principles applied

The principles are those of Saltzer and Schroeder (1975), applied to a research repository.

| Principle | How it is applied |
| --- | --- |
| Least privilege | Every workflow sets `permissions: contents: read` or `permissions: {}` at the top level. Write scopes are granted only to the job that needs them: `security-events: write` for CodeQL and Scorecard uploads, `id-token: write` and `attestations: write` for release signing, and `contents: write` for the release upload and for the directory-update job, which pushes only to pull request branches in this repository and is skipped for forks. |
| Fail-safe defaults | The reproduce gate fails a check unless the command exits zero and its output contains every expected string. `reuse lint` and the metadata checks fail the build on any non-compliant file. Unknown check names passed to `ci/reproduce.py` are rejected with a non-zero exit. |
| Complete mediation | Changes to `main` and `contrib` go through pull requests. Pull requests run the reproduce gate, `ruff check`, CodeQL, and the metadata-compliance checks. |
| Open design | The repository is public under the MIT License, and its security rests on GitHub's access controls and on public signature verification, not on secrecy. |
| Separation of privilege | Releases are signed with Sigstore keyless signing through GitHub's OIDC identity, so no long-lived signing key is stored in the repository. |
| Least common mechanism | Workflow concurrency groups are scoped per workflow and ref. The directory-update job does not run for fork pull requests. |
| Psychological acceptability | Setup is one command (`python3 tools/start.py`), and release verification is three documented commands. |

## 5. Common implementation weaknesses countered

The repository is written in Python and Lean 4 and contains no C, C++, or assembly, so memory-safety classes such as buffer overflows, use-after-free, and out-of-bounds access do not apply to project code. The table maps the remaining relevant weaknesses, drawn from the CWE Top 25 and the OpenSSF Scorecard checks, to their countermeasures.

| Weakness | Countermeasure | Evidence |
| --- | --- | --- |
| CWE-1357 / CWE-829: reliance on untrusted or insufficiently controlled components | Exact dependency pins, hash-locked CI installs, GitHub Actions pinned to full commit SHAs, Dependabot alerts and weekly updates | `requirements.txt`, `ci/requirements-ci-hashed.txt`, `.github/workflows/`, `.github/dependabot.yml` |
| CWE-494: download of code without integrity check | Signed releases with checksums, Sigstore bundles, and SLSA provenance | `.github/workflows/release.yml`, [SECURITY.md](SECURITY.md#verifying-releases) |
| CWE-798 / CWE-540: hard-coded or exposed credentials | No credentials are needed to run the lab, and none are stored in the tree; a leaked secret is reported privately and named by file and line, with the secret redacted | [SECURITY.md](SECURITY.md) |
| CWE-250 / CWE-269: execution with unnecessary privileges | Least-privilege workflow tokens (see section 4) | `permissions:` blocks in `.github/workflows/` |
| CWE-1395: dependency on vulnerable third-party component | Dependabot alerts and security updates; CodeQL `security-extended` queries on every push and pull request to `main` and `contrib` | `.github/workflows/codeql.yml` |
| Code defects found by static analysis | Ruff checks for syntax errors, invalid comparisons, and undefined names in CI; CodeQL static analysis | `.github/workflows/lint.yml`, `ruff.toml`, `.github/workflows/codeql.yml` |
| Input handling (CWE-20) | The repository exposes no network interface. Its command-line entry points are run locally by the reader; `argparse` rejects unknown options, and `ci/reproduce.py` rejects check names that are not in `ci/reproduce.json`. | `tools/`, `ci/reproduce.py` |
| Unarchived or altered history | Every tagged release is archived on Zenodo and Software Heritage, and `main` is snapshotted by Software Heritage | [GOVERNANCE.md](GOVERNANCE.md#release-maintenance--archival-policy), `CITATION.cff` |

## 6. Vulnerability handling

Suspected vulnerabilities are reported privately through GitHub private vulnerability reporting or by email, and are acknowledged, assessed, and fixed against the response targets in [SECURITY.md](SECURITY.md). Fixes land on `contrib`, are promoted to `main`, and are disclosed in a GitHub Security Advisory that credits the reporter unless the reporter asks to stay unnamed.

## 7. Limitations

- The project has one maintainer, so continuity if that maintainer becomes unavailable depends on the public archives (Zenodo, Software Heritage) and on GitHub account recovery. [GOVERNANCE.md](GOVERNANCE.md) describes how maintainers are admitted.
- Proposed changes are merged by the maintainer, who cannot approve their own pull requests. Automated checks (reproduce gate, Ruff, CodeQL, metadata compliance) run on every pull request.
- Statement coverage of the test and reproduction suite is not measured.
