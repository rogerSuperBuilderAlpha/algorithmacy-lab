# Security policy

Report a suspected vulnerability in this repository in private. Two channels accept reports: GitHub private vulnerability reporting (Security Advisories), and email to [topanga@algorithmacy.org](mailto:topanga@algorithmacy.org).

## Supported Versions

The published record is the current tip of [`main`](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main). A security fix is merged into [`contrib`](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/contrib) and then promoted to `main`, on the path in [PUBLISHING.md](PUBLISHING.md). Older snapshots, including the citable version named in [`CITATION.cff`](CITATION.cff), stay as they were.

| Version | Supported |
| --- | --- |
| `main` (current tip; the published record) | Yes |
| `contrib` (current tip; the integration branch a fix lands on) | Yes |
| [`CITATION.cff`](CITATION.cff) version 0.2.0 (2026-06-05) | No |
| Git tag `v0.1.0` (2026-05-30) and any older tag | No |
| Any other branch, tag, or commit | No |

Use the current `main` commit when you need a supported tree.

## Reporting a Vulnerability

1. **GitHub private vulnerability reporting (Security Advisories).** Open a draft advisory at <https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/security/advisories/new>. The draft stays visible to the repository maintainers until an advisory is published. If you cannot open a draft advisory, use email.
2. **Email** [topanga@algorithmacy.org](mailto:topanga@algorithmacy.org) with the subject line `Security: algorithmacy-lab`.

In either report, include:

- What the vulnerability is, and the impact you expect.
- The path, workflow, or commit, and whether you saw it on `main` or on `contrib`.
- Steps a maintainer can run to confirm it.
- Whether any of the detail is already public.

Name a leaked secret by file and line, and redact the secret itself.

## Response times

[rogerSuperBuilderAlpha](https://github.com/rogerSuperBuilderAlpha), the founding maintainer, reads both channels. These are the project's response targets.

| Step | Target |
| --- | --- |
| Acknowledge the report | 3 business days |
| Initial assessment: whether it is in scope, and a severity | 7 business days |
| A fix on `contrib`, or a dated status note when the fix needs longer | 30 days for a high-severity issue; 90 days for any other confirmed issue |

A high-severity issue exposes credentials, causes untrusted code to run through the documented install or CI path, or lets someone change the repository or its workflows without passing review. Any other confirmed vulnerability in supported code is on the 90-day target.

The fix follows [PUBLISHING.md](PUBLISHING.md): a pull request into `contrib`, then promotion to `main`. When the fix is on `main`, the maintainer publishes a GitHub Security Advisory and credits the reporter, unless the reporter asks to stay unnamed.

Wait until that advisory is published, or until 90 days after the acknowledgement, before you describe the vulnerability in public. When the assessment needs longer than 90 days, the acknowledgement names a date.

## Verifying Releases

Releases from `v0.2.0` onward carry a source archive, a checksum file, Sigstore keyless signature bundles, and a SLSA build provenance attestation, all produced by [`.github/workflows/release.yml`](.github/workflows/release.yml). Download every asset of a release before you verify it:

```bash
gh release download v0.2.0 --repo rogerSuperBuilderAlpha/algorithmacy-lab

# 1. Checksums
sha256sum -c SHA256SUMS.txt

# 2. Sigstore keyless signatures (cosign)
cosign verify-blob \
  --bundle algorithmacy-lab-v0.2.0.tar.gz.sigstore.json \
  --certificate-identity-regexp '^https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  algorithmacy-lab-v0.2.0.tar.gz
cosign verify-blob \
  --bundle SHA256SUMS.txt.sigstore.json \
  --certificate-identity-regexp '^https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  SHA256SUMS.txt

# 3. SLSA build provenance (GitHub CLI)
gh attestation verify algorithmacy-lab-v0.2.0.tar.gz --repo rogerSuperBuilderAlpha/algorithmacy-lab
```

On macOS, `shasum -a 256 -c SHA256SUMS.txt` replaces `sha256sum -c SHA256SUMS.txt`. A passing `gh attestation verify` confirms that this repository's `release.yml` workflow on `main` built the archive. For another release, replace `v0.2.0` and the archive name with that release's tag. [REPRODUCIBILITY.md](REPRODUCIBILITY.md) describes the provenance in the wider reproducibility record.

## Vulnerability Reporter Credit

A reporter who discloses a vulnerability responsibly, through one of the private channels above and within the disclosure window, is credited by name in the published GitHub Security Advisory and in the release notes for the fix, unless the reporter asks to stay unnamed. The credit appears only with the reporter's permission.

## Scope

In scope: code, GitHub Actions workflows, and scripts in this public repository that a contributor clones and runs, including dependency pins and CI configuration this repository controls.

Outside this policy:

- The nested private dissertation repository. It is gitignored and is absent from this public tree. See [REPO_LAYOUT.md](REPO_LAYOUT.md).
- Upstream PyPhi and other third-party projects. Report those to their maintainers.
- A result that fails to reproduce, a citation that does not resolve, or a disagreement about a research claim. File those as a public issue. [CONTRIBUTING.md](CONTRIBUTING.md) describes what a bug report includes, under "Reporting a problem."
