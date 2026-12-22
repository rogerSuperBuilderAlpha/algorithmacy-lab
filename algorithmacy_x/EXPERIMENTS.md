# Experiment tracker

Append rows. Do not rewrite closed results. Dates are ET.

Baselines below are logged posts from Dec 18-21, 2026, using public view counts captured on Dec 21 evening. Source: [`BASELINE.md`](BASELINE.md).

- Originals: 15 posts, mean 9.1 impressions, median 6, 0 bookmarks.
- Replies: 57 posts, mean 2.0 impressions, median 1, 3 replies received.
- Followers: 17 on Dec 21 evening. No earlier count saved.

Small samples: with 1-2 originals a day, one week gives only a handful of posts per variant. Read results as direction until samples grow.

## How to add a week

1. Copy the next unused `EXP-` id.
2. Write the hypothesis, setup, recorded fields, success rule, and stop rule before the posts go out.
3. Append one tracking row per post.
4. At week end, append a results row: result, then decision.

## EXP-01: Quote posts versus the reply baseline

- Status: planned (week of Dec 22-28, 2026)
- Hypothesis: quote posts on rising niche threads earn more impressions per post than the old-strategy replies, without the lock risk of high reply volume.
- Setup: 2-3 quote posts per day from Quote Post Scout candidates. Never quote the same post twice.
- Record for each: quote post URL, target URL, target impressions at time of quoting, hours since the target was posted, and our metrics at about 24 hours.
- Success: median impressions per quote post above 2 (reply median was 1, mean 2.0), over at least 10 quote posts, with at least 1 engagement across them.
- Stop or review: any lock, challenge, or verification page.

## EXP-02: Diagram versus text-only originals

- Status: planned (week of Dec 22-28, 2026)
- Hypothesis: a simple, high-contrast diagram (dyad versus triad, moderator versus mediator, feedback loop) raises impressions and bookmarks over text-only originals.
- Setup: at least 3 originals with a diagram, alternated with text-only originals on similar topics. Any data in a chart must be verified.
- Record for each: post URL, topic, visual type, impressions, bookmarks, engagements at about 24 hours.
- Success: diagram originals beat the text-only median of 6 impressions, or earn at least 1 bookmark (baseline 0).

## EXP-03: Definition posts with a concrete scene

- Status: planned (week of Dec 22-28, 2026)
- Hypothesis: definition posts that include a specific workplace or platform scene (tickets, scores, routing, ranking) hold or beat abstract definition posts.
- Setup: alternate definition originals with and without a concrete scene. No near-duplicates of earlier posts.
- Record for each: post URL, whether it names "algorithmacy," whether it has a concrete scene, impressions, engagements, bookmarks at about 24 hours.
- Success: directional. Compare medians after at least 3 posts of each kind. Report "insufficient evidence" if fewer.

## Tracking table

| Experiment | Post URL | Posted (ET) | Variant | Topic | Target URL / target impressions | Impressions (~24h) | Likes | Replies | Reposts | Quotes | Bookmarks | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

## Results log

| Week ending (ET) | Experiment | Result | Decision |
|---|---|---|---|
| 2026-12-21 | All | Baseline set; no experiments run yet | Start EXP-01 to EXP-03 in the week of Dec 22 |
