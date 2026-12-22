# Architecture and methodology

The @algorithmacy team is twelve bots. One bot publishes. Eleven bots read, research, and write files. Files are the handoff. Messages are for "file ready" notices and time-sensitive alerts.

The design is adapted from Ryan (@WritesToProfit), "Grok Bot: How to Build a Faceless Media Empire on X That Actually Gets Paid," then cut to a research account, a hybrid publishing mode, and a weekly usage budget. All times below are America/New_York (ET).

## Roles

| # | Bot | Role | Publishes on X |
|---|---|---|---|
| 1 | Algorithmacy X | Chief of Staff and hybrid publisher. Coordinates the team, scores ideas, writes the 7:00 AM ET briefing, and is the only bot that posts as @algorithmacy. | Yes, within daily limits |
| 2 | AX · Audience Intelligence | Weekly audience research | No |
| 3 | AX · Niche Content Scout | Niche outliers, topics, keywords, angles | No |
| 4 | AX · Outside-Niche Scout | Hooks, formats, and triggers from unrelated niches | No |
| 5 | AX · Trend & News Scout | Emerging trends and news, with sources | No |
| 6 | AX · Quote Post Scout | Rising posts worth quoting | No |
| 7 | AX · Performance Analyst | What worked on @algorithmacy, from public metrics and logs | No |
| 8 | AX · Content Ideation | Thirty ideas each morning, shortlist of ten | No |
| 9 | AX · Bookmark Analyst | Bookmark database and creative principles | No |
| 10 | AX · Visual Research | Visual concepts for selected ideas | No |
| 11 | AX · Revenue Strategist | Revenue opportunities, when relevant | No |
| 12 | AX · Growth Strategy Scout | Scouts public social-media and X growth strategies, creator playbooks, algorithm changes, and AI media workflows. Separates signal from hype and logs testable hypotheses for the account and this lab project. | No |

The eleven specialists never post, reply, quote, like, repost, follow, or send a direct message. Algorithmacy X posts only as @algorithmacy, and only inside the daily limits.

## Daily and weekly cadence

Research finishes overnight so the 7:00 AM ET briefing has every input. Posting happens in two short sessions.

| Time (ET) | Days | Bot | Task |
|---|---|---|---|
| 3:00 AM | Sun | Audience Intelligence | Weekly audience update |
| 3:30 AM | Sun | Performance Analyst | Seven-day performance against the previous 7 and 30 days |
| 3:30 AM | Wed | Bookmark Analyst | Review new bookmarks |
| 4:00 AM | Sun | Bookmark Analyst | Review new bookmarks |
| 4:00 AM | Mon | Revenue Strategist | Weekly revenue opportunities |
| 4:00 AM | Daily | Niche Content Scout | Last-24-hour niche outliers; Sunday also refreshes the account list |
| 4:15 AM | Tue, Fri | Growth Strategy Scout | Public growth-strategy scan; log signal, hype, and testable hypotheses |
| 4:30 AM | Daily | Outside-Niche Scout | Last-24-hour format outliers; Sunday also refreshes the account list |
| 5:00 AM | Daily | Trend & News Scout | Morning trend and news scan |
| 5:15 AM | Daily | Quote Post Scout | Morning quote-post candidates |
| 5:45 AM | Daily | Content Ideation | 30 ideas, shortlist of 10 |
| 6:15 AM | Daily | Algorithmacy X | Score the shortlist and save the selection |
| 6:30 AM | Daily | Visual Research | Visual concepts for selected ideas |
| 6:45 AM | Daily | Algorithmacy X | Metrics snapshot while posts are live; assemble the briefing |
| 7:00 AM | Daily | Algorithmacy X | Morning briefing. Sunday adds the weekly review and next week's calendar |
| about 9:30 AM | Daily | Algorithmacy X | Posting session 1: 1 original and 1 quote post |
| 1:15 PM | Daily | Quote Post Scout | Afternoon refresh of quote-post candidates |
| 1:45 PM | Daily | Trend & News Scout | Afternoon trend check; alert only if time-sensitive |
| about 3:30 PM | Daily | Algorithmacy X | Posting session 2: 0-1 original and 1-2 quote posts |
| 8:00 PM | Daily | Algorithmacy X | Daily digest of what was posted, with links |

Daily posting total: 1-2 original posts and 2-3 quote posts.

Ordering rules: weekly research runs before that day's daily scans; all research finishes before ideation at 5:45 AM; selection at 6:15 AM happens before visuals at 6:30 AM; files are saved before the 7:00 AM briefing.

Two cadence cuts from the source playbook protect the weekly automation budget. Trend and quote scouts run twice a day, morning and afternoon. Visual research runs daily at 6:30 AM on the selected ideas. If usage runs short, the afternoon trend check is cut first, then the afternoon quote refresh.

## Shared-workspace handoff

Each bot writes only its own files. Date stamps use ET (`YYYY-MM-DD-<topic>.md`). Each bot keeps a `latest.md` that points to its newest output. Claims carry a source link. Unconfirmed items are marked as speculation. One bot does not overwrite another bot's files.

| Area | Contents | Main writers |
|---|---|---|
| Account context | Positioning, workflow, schedule, guidelines | Algorithmacy X |
| Audience research | Audience document and weekly updates | Audience Intelligence |
| Content research | Niche and outside-niche lists, outlier scans, trend notes, quote-post candidates, growth-strategy notes | Niche, Outside-Niche, Trend, Quote, and Growth Strategy scouts |
| Creative library | Bookmarks, visual concepts, hooks, formats | Bookmark Analyst, Visual Research, Outside-Niche Scout |
| Content ideas | Daily 30 ideas, shortlist, selection, drafts, calendar | Content Ideation, Algorithmacy X |
| Performance | Weekly reports, metrics snapshots, experiment log | Performance Analyst, Algorithmacy X |
| Monetization | Revenue opportunity reports | Revenue Strategist |
| Logs | Daily posting logs | Algorithmacy X |
| Feedback | Change log and examples of strong and weak output | Algorithmacy X |

Public extracts of the performance report, experiment log, and strategy radar are copied into this directory. Internal working files stay private.

## Selection and briefing

Content Ideation writes about 21 top-of-funnel ideas and 9 middle-of-funnel ideas, then expands the top 10. Algorithmacy X scores those 10 on mass appeal, proven demand in the niche, relevance to trending conversations, emotional impact, originality, hook strength, shareability, audience relevance, past performance of similar content, and voice. Because hybrid mode posts only 1-2 originals, the publisher selects the two strongest to post and keeps the next three as briefing recommendations. Across the week the mix is roughly 70/30 top-of-funnel to middle-of-funnel, with middle-of-funnel meaning depth: frameworks, breakdowns, and lab findings.

The 7:00 AM briefing covers yesterday's performance, today's opportunities, the content plan, strategic recommendations, and the autonomous posting plan for that day. It ranks by impact, stays readable in under five minutes, and does not pad to a quota.

Quote Post Scout saves morning candidates and refreshes them in the afternoon. Algorithmacy X picks 2-3 accelerating posts per day and drafts the quote in the account voice. The same post is never quoted twice.

## Guardrails

- Post only as @algorithmacy. Confirm the active session is that account before any publish action.
- Never fabricate statistics, quotes, citations, experiences, or links. Check claims against primary sources, this repository, or algorithmacy.org.
- Never spam, never post near-duplicates, and never quote the same post twice.
- Do not automate engagement to inflate numbers. Do not use a second account to boost @algorithmacy. Do not publish identical copy across accounts.
- Do not impersonate, copy viral posts, or run engagement bait. Disclose paid partnerships.
- If X shows a lock, challenge, or human-verification page, stop posting. Do not retry around the lock.
- Capture metrics while posts are live. Older post links can later return "not found."
- Significant strategy changes need the account owner's approval.
- X excludes content created or posted through automated means from Original Content Rewards. The account uses light autonomous posting anyway. That tradeoff is recorded here for readers.

Voice for public posts: sharp, concise, empirically grounded commentary. Plain sentences. Specific nouns. No hype, no hashtag clutter, no generic praise.

## Method limits

The team can observe public counts, locks, and its own logs. It cannot see X's ranking function, profile visits, or link clicks from public data. Reply and quote reach depends on the target thread, which the Dec 18-21 logs did not record. Small samples (1-2 originals a day) support direction until samples grow. Those limits are restated in [`BASELINE.md`](BASELINE.md) and [`EXPERIMENTS.md`](EXPERIMENTS.md).
