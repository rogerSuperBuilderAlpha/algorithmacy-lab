# Governance

Three documents specify how this repository is run. This page summarizes them. When a sentence here and one of those files disagree, follow the file.

- [MAINTAINERS.md](MAINTAINERS.md) — who reviews, what they uphold, and how to join the board.
- [PUBLISHING.md](PUBLISHING.md) — what a submission is, the standard it meets, and the public review.
- [CONTRIBUTING.md](CONTRIBUTING.md) — setup, probes, studies, continuous integration, and house style.

## The project

algorithmacy-lab is an open research project. Anyone can publish an essay, a study, a probe, or a correction. Publishing means the work lands in this repository under the contributor's name, after a public review that ends in a merge. The review is signed on the pull request and stays in the history. The pull-request thread is the review record.

## Branches and merge authority

`main` is the published record. `contrib` is the integration branch where reviewed work collects. Both branches are protected. A contributor pushes a working branch and opens a pull request into `contrib`. Direct pushes to `main` and to `contrib` are rejected.

1. Open a pull request into `contrib`. A draft with the first commit keeps the work visible; mark it ready when the description matches the branch.
2. A merge into `contrib` needs one approving review.
3. The repository owner promotes `contrib` to `main` through a separate pull request. That promotion is the publication event.

While the board has one maintainer, that maintainer merges as a repository admin, because GitHub does not let an author approve their own pull request. Contributor submissions still need that maintainer's review and approval. When a second maintainer is admitted, admin exemption is turned off, so every pull request, the owner's included, needs an approving review. The number of required approvals rises as the board grows.

## Release Maintenance & Archival Policy

The latest release on `main` is the supported version and receives security, continuous-integration, and metadata maintenance. Older releases are unsupported and receive no fixes. Every tagged release stays permanently archived, as published, on [Zenodo](https://doi.org/10.5281/zenodo.25382526) and Software Heritage, so a cited version remains retrievable after it stops being supported. The supported-versions table is in [SECURITY.md](SECURITY.md).

## The standard and the review

Every submission owes the three commitments in [PUBLISHING.md](PUBLISHING.md):

1. Every number reproduces from a committed script.
2. Claims are fixed before computing, and the commit history shows that order. Nulls and refutations are reported as findings.
3. Scope is stated. Results are in-silico: exact Φ on small Boolean models. They are evidence about the models. A validation gap separates them from claims about real organizations.

A reviewer works four passes, in order. The first two gate the rest.

1. **Reproduction.** Continuous integration re-derives each number registered in [ci/reproduce.json](ci/reproduce.json). A reviewer can run `python ci/reproduce.py` locally.
2. **Pre-commitment audit.** For a study, the hypotheses and decision rules land before the result. `python ci/precommit_audit.py origin/contrib..<pr-head>` reports that order.
3. **Argument.** The model matches the claim, the modeling commitments are declared, the conclusion follows, and the scope statement is honest about the validation gap.
4. **Prose.** The house style in [CLAUDE.md](CLAUDE.md), and citations that resolve.

Approval is a signed GitHub review on the pull request. Code, probe, and study conventions, including how a fork regenerates indexes, are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Maintainers

Maintainers are the review board. They reproduce the numbers, audit the pre-commitment, judge the argument, check the prose, and approve pull requests in public under their own names. A maintainer who authored a submission, or who has a stake in it, does not review it. A maintainer who would not stake their name on a result does not approve it. The full duties are in [MAINTAINERS.md](MAINTAINERS.md).

Current maintainer:

- **rogerSuperBuilderAlpha** — founding maintainer and repository owner.

Applying is a pull request, reviewed in the open. Fork the repository, create a branch off `maintainer-applications`, copy [applications/TEMPLATE.md](applications/TEMPLATE.md) to `applications/<your-github-handle>.md`, fill it in, and open the pull request into `maintainer-applications`. A merge accepts the application: the applicant is added to the roster in [MAINTAINERS.md](MAINTAINERS.md) and granted review access. An application shows a track record in this repository, or a sample four-pass review. [MAINTAINERS.md](MAINTAINERS.md) states what that sample covers.

## The two repositories

A separate, private dissertation repository can sit nested at `dissertation/`. It is gitignored by this public repository and is governed on its own remote. Contributions here go to algorithmacy-lab. The directory a git command runs from decides the remote. Read [REPO_LAYOUT.md](REPO_LAYOUT.md) before committing, and never force-add `dissertation/`.

## Conduct

Participants follow the [Contributor Covenant](CODE_OF_CONDUCT.md), version 2.1. Report a violation to [topanga@algorithmacy.org](mailto:topanga@algorithmacy.org). Report a security vulnerability through [SECURITY.md](SECURITY.md). Questions about using the lab go to [SUPPORT.md](SUPPORT.md).
