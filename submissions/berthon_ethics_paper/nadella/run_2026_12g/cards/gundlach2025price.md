---
citekey: gundlach2025price
title: The Price of Progress: Price Performance and the Future of AI
authors: Gundlach, Hans; Lynch, Jayson; Mertens, Matthias; Thompson, Neil
year: 2025
doi: null
source_basis: full-text
pages_read: arXiv v2 (23 Mar 2026), pp. 1-9: abstract, §§1-7 and figure captions, up to the reference list. Not read: references and appendices (pp. 9-12)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GD/gundlach2025price/arxiv_2511.23455.pdf
sha256: 490a9358ccd0c006250f1cbbb0faa4e6a909695ae278a00a15f2826dd59b223e
verified: true
structure_sections: counter; diffusion; F1
type: preprint
venue: arXiv:2511.23455v2 [cs.LG], 23 March 2026 (footer: "Preprint. March 24, 2026."); MIT FutureTech
source_url: https://arxiv.org/abs/2511.23455
record_check: arXiv API (export.arxiv.org, id_list=2511.23455): title as above; authors Gundlach, Lynch, Mertens, Thompson; first version 2025-11-28. No DOI; no journal version found
facet: GD
supersedes: none
written: 2026-12-03
---

## Summary

Read in full (body; appendices not read). Four MIT FutureTech authors combine Epoch AI benchmark results with
historical Artificial Analysis price snapshots (April 2024 to November 2025) to estimate how fast the price of a given
benchmark performance falls. For models on the price-performance frontier the price of a fixed performance level falls
about 5 to 10 times a year on GPQA-Diamond and AIME; SWE-bench Verified data are too thin to rule out no progress.
Open-weight models, adjusted for hardware price declines, put algorithmic efficiency progress near 3 times a year.
At the same time the cost of running the best-performing model rises 3 to 18 times a year, and benchmarking costs
have stayed flat or risen. The authors warn that if frontier inference costs keep rising, access may concentrate among
high-budget users and organisations, and call on evaluators to publish price and resource data.

## Key facts it relies on

- Headline: "We find that the price for a given level of benchmark performance has decreased remarkably fast, around 5× to 10× per year, for frontier models on knowledge, reasoning, math, and software engineering benchmarks." abstract, p. 1 [quote]
- Algorithmic share: "we estimate that algorithmic efficiency progress is around 3× per year." abstract, p. 1 [quote]
- The other direction: "the price of running frontier models is rising between 3× to 18× per year due to bigger models and larger reasoning demands." abstract, p. 1 [quote]
- Data: April 2024 to November 2025 price snapshots from Artificial Analysis via the Internet Archive; "We collect exclusively the lowest input and output token prices" p. 2 [quote]; GPQA-Diamond has 138 price points for 93 models, SWE-bench Verified 21 points for 19 models. p. 2 [paraphrase]
- By performance level: "models in the highest GPQA-Diamond bin declined in price by 31× per year, whereas models in the lowest bin declined by only 1.7× per year." p. 4 [quote]; the conclusion gives "almost 32× per year" for the higher-performance models. p. 8 [quote]
- Open and closed: open-weight models "dominate the low- and mid-cost portion of the frontier", while the lowest-error end is largely closed-weight. p. 5 [quote, then paraphrase]
- Progress bought with spending: for GPQA-Diamond "roughly half of measured progress is associated with increasing inference prices" p. 2 [quote]
- Why it matters for use: "In many practical settings, including deployment of agentic systems, inference costs impose binding constraints on usage and diffusion." p. 5 [quote]
- Access: "This could also increase inequality in access to capabilities: today many consumers can use the best available models, but if frontier inference costs continue to rise, access may concentrate among a smaller set of high-budget users and organizations." p. 7 [quote]
- Benchmarking costs: "benchmarking costs have overall stayed constant or increased" p. 8 [quote]; "increasing evaluation prices can be taxing for small academic research groups" p. 8 [quote]
- Limit stated: for SWE-bench Verified "the data for SWE-bench Verified is so limited that our confidence bounds are large enough to be consistent with there having been no progress at all." p. 8 [quote]

## Critical notes

- Preprint, not peer reviewed in the pages read. Prices are the cheapest listed provider's (p. 2), so the series is a
  lower bound on what a user pays; it says nothing about free tiers, subscriptions or local cost of access.
- Internal inconsistency: 31× (p. 4) and "almost 32×" (p. 8) for the same top bin.
- The authors compare their 5-10× with Cottier et al.'s 10-1,000× and attribute the gap to a benchmark-level approach,
  a later window and denser coverage (pp. 1, 4). emberson2026plunging (run_2026_12, carded) cites Gundlach et al.
  (March 2026) as estimating 5-10× a year; this matches the abstract here.
- Benchmark prices are for running test sets, used here as a proxy for capability per dollar; the paper does not
  measure prices paid by end users in any country.

Bearing: contests (counter) a price-gate reading of F1: the price of a fixed capability fell about 5-10× a year on two
benchmarks (p. 1), and fastest at the high end (p. 4). Narrows it at the same time: the cost of frontier performance
rose 3-18× a year (p. 1), and the authors warn that access to the best models "may concentrate among a smaller set of
high-budget users and organizations" (p. 7). Tag diffusion: inference cost as a constraint on use (p. 5).
