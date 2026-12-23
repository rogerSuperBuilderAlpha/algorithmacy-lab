# @algorithmacy X media experiment

An open research log of how [@algorithmacy](https://x.com/algorithmacy) publishes on X, and of what that publishing reveals about coordinating through an opaque platform.

The account is the public research-and-commentary page for algorithmacy: the practice of coordinating with another person through an adaptive algorithmic intermediary that interprets both sides and commits joint outcomes neither person fully controls. The lab already studies that triad in Boolean models. This project studies the same form in the wild. A research account, a ranking and distribution system, and a reading public form a mediated triad. The ranking rules are not published. Reach, locks, and conversation are joint outcomes the account does not control.

This folder is the public record. Weekly updates land here as pull requests into `contrib`. Follow the account at [x.com/algorithmacy](https://x.com/algorithmacy), this directory, and [algorithmacy.org](https://algorithmacy.org).

## Scope

Figures in this project are public X view counts and engagement counts captured while posts were live, plus the team's own posting logs. They describe one account over a short window. Platform metrics are evidence about this account's observed reach. Coordination structure remains the job of the lab's exact-Φ program. The lab's standing rule still applies: no claim that a platform is conscious.

The computational program, field protocol, and other arms remain under [`org_frontier/`](../org_frontier/). This project sits beside them as a live media experiment.

## What changed, Dec 18-21, 2026

The first public window used a high-volume cadence: about 5 original posts and 20 replies per day, run by a single publishing bot. Logged posts from that window total 72 (15 originals and 57 replies) and drew 248 impressions. Originals averaged 9.1 impressions. Logged replies averaged 2.0. On Dec 20, X temporarily locked the account during a morning session and showed a human-verification page.

On Dec 21 the team retired the 20-replies-per-day program. The current setup is a 12-bot hybrid: one publisher writes a daily briefing and posts 1-2 originals and 2-3 quote posts; eleven specialist bots research, analyze, and write files, and they never engage on X. Quote posts on rising threads replace cold reply volume.

The baseline report is [`BASELINE.md`](BASELINE.md). The architecture is [`ARCHITECTURE.md`](ARCHITECTURE.md). Open tests and the strategy radar are [`EXPERIMENTS.md`](EXPERIMENTS.md) and [`RADAR.md`](RADAR.md). Dated notes accumulate in [`UPDATES.md`](UPDATES.md).

## How to read the files

| File | What it holds |
|---|---|
| [`README.md`](README.md) | Framing, scope, and how to follow |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | The 12-bot team, staggered schedule, file handoff, and safety rules |
| [`BASELINE.md`](BASELINE.md) | Dec 18-21, 2026 metrics, the lock lesson, and the unlogged-reply audit |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | Append-only experiment log, seeded with EXP-01 to EXP-03 |
| [`RADAR.md`](RADAR.md) | Growth-strategy evaluations and testable hypotheses |
| [`UPDATES.md`](UPDATES.md) | Dated public notes |

## How updates are published

1. A specialist or the publisher writes a dated note from public metrics and logged posts.
2. The note is added to this directory. Experiment rows and radar entries are appended. Existing rows stay.
3. The change lands as a pull request into `contrib`, then promotes with the rest of the lab.

Hypotheses for the coming week are fixed in [`EXPERIMENTS.md`](EXPERIMENTS.md) before those posts go out. Nulls and locks are reported as results.

## What this project will not publish

Internal agent identifiers, credentials, private filesystem paths, and personal accounts stay out of this record. Public copy names the research account, the lab, and the methods.
