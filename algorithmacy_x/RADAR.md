# Growth-strategy radar

AX · Growth Strategy Scout runs Tuesdays and Fridays at 4:15 AM ET. Each run scouts public social-media and X growth strategies, creator playbooks, algorithm changes, and AI media workflows. The scout separates signal from hype and logs a testable hypothesis when a claim can be checked on @algorithmacy.

This file is the public radar. Append new rows. Keep rejected playbooks on the record.

Status values: `adopted`, `testing`, `watch`, `rejected`, `insufficient evidence`.

## Evaluation rules

- A playbook enters as `watch` until a source is linked and a test can be named.
- Hype is a claim with no checkable mechanism, no source, or a tactic that conflicts with the guardrails in [`ARCHITECTURE.md`](ARCHITECTURE.md).
- A test that needs high-volume replies, engagement automation, impersonation, or a second account boosting this one is `rejected`.
- Results move to [`EXPERIMENTS.md`](EXPERIMENTS.md) when a numbered experiment starts.

## Seeded entries

| Id | Date (ET) | Playbook | Signal or hype | Status | Hypothesis or decision | Source |
|---|---|---|---|---|---|---|
| RAD-01 | 2026-12-21 | Hybrid multi-bot media desk: overnight research, morning briefing, light publishing | Signal, with a usage and safety constraint | adopted | One publisher plus read-only specialists can keep research coverage while cutting posting volume after the Dec 20 lock. Test against the Dec 18-21 baseline on impressions per original, quote-post impressions, follower change, and lock events. | Internal pivot after [`BASELINE.md`](BASELINE.md); workflow adapted from Ryan (@WritesToProfit), "Grok Bot: How to Build a Faceless Media Empire on X That Actually Gets Paid" |
| RAD-02 | 2026-12-21 | High-volume cold replies (about 20 per day) as the discovery engine | Hype for this account: logged replies averaged 2.0 impressions, and the account hit a temporary lock on Dec 20 | rejected | Reply blasting did not produce conversation (3 responses on 57 logged replies) and created lock risk. Do not restore the 20-replies-per-day program. | [`BASELINE.md`](BASELINE.md) |
| RAD-03 | 2026-12-21 | Quote posts on rising niche threads, 2-3 per day | Untested on this account; no quote posts in the baseline window | testing | EXP-01: median impressions per quote post above 2 over at least 10 quote posts, with at least 1 engagement, and no lock. | [`EXPERIMENTS.md`](EXPERIMENTS.md) |
| RAD-04 | 2026-12-21 | Simple diagrams on definition and triad posts | Untested: no logged post in the baseline window used a visual | testing | EXP-02: diagram originals beat the text-only median of 6 impressions, or earn at least 1 bookmark. | [`EXPERIMENTS.md`](EXPERIMENTS.md) |
| RAD-05 | 2026-12-21 | Plain definition posts, with a concrete workplace or platform scene | Tentative signal: definition posts hold 3 of the top 6 logged posts by impressions; sample is 5 definition originals | testing | EXP-03: scene-bearing definition posts hold or beat abstract definition posts. Directional only. | [`BASELINE.md`](BASELINE.md), [`EXPERIMENTS.md`](EXPERIMENTS.md) |
| RAD-06 | 2026-12-21 | Closing questions on replies to start conversation | Weak on this sample: 37 of 57 logged replies ended with a question; replies received 3 responses in total | watch | Do not treat a closing question as a conversation engine until a later window shows replies or quotes that draw responses. | [`BASELINE.md`](BASELINE.md) |
| RAD-07 | 2026-12-21 | Daily metrics snapshot while posts are live, including follower count | Signal: follower growth was unavailable because no start count was saved; posts may later disappear | adopted | Record follower count and per-post public metrics every day before comparison claims. | [`BASELINE.md`](BASELINE.md) |
| RAD-08 | 2026-12-21 | Log every post, including any reply stream | Signal: 112 unlogged replies mixed into the same window | watch | Identify the source of the unlogged replies and log every @algorithmacy post. Until that audit closes, treat reach totals as incomplete. | [`BASELINE.md`](BASELINE.md) |

## Scout log

Append one block per Tuesday or Friday run.

### Template

```
### YYYY-MM-DD (Tue|Fri) 4:15 AM ET

- Sources scanned:
- Signal:
- Hype discarded:
- New radar ids:
- Hypotheses sent to EXPERIMENTS.md:
```

No scout run is logged yet. The first public entries above come from the Dec 21 baseline and the hybrid pivot. The first Growth Strategy Scout cycle has yet to be published.
