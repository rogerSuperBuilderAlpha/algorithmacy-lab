---
citekey: ahia2023all
title: Do All Languages Cost the Same? Tokenization in the Era of Commercial Language Models
authors: Ahia, Orevaoghene; Kumar, Sachin; Gonen, Hila; Kasai, Jungo; Mortensen, David R.; Smith, Noah A.; Tsvetkov, Yulia
year: 2023
doi: 10.18653/v1/2023.emnlp-main.614
source_basis: full-text
pages_read: pp. 9904-9906 (abstract, §1, start of §2), p. 9909 (end of §4.2, passage on Telugu), pp. 9910-9912 (§4.4 socio-economic aspects, Table 1 caption, §6 related work, §7 conclusion, Limitations); appendices not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/ahia2023all/ahia2023.pdf
sha256: d35fa9939e8b8e0bd7d87ac92b207c7e3b6c9d305e9c1785146b1e08c0eca8ff
verified: corrected
structure_sections: F7; R3; correction
type: conference paper
venue: Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP 2023), pp. 9904-9923, Association for Computational Linguistics
source_url: https://aclanthology.org/2023.emnlp-main.614.pdf
record_check: crossref https://api.crossref.org/works/10.18653/v1/2023.emnlp-main.614 (title, seven authors, 2023, EMNLP proceedings, pp. 9904-9923); the saved PDF's footer gives the same proceedings and pages
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in part (main text to the conclusion and the limitations; appendices not read). Seven authors from the
University of Washington, Carnegie Mellon and the Allen Institute analyse the cost and utility of OpenAI's API
(gpt-3.5-turbo) and BLOOMZ across 22 typologically diverse languages. Tokenizers fragment some scripts far more than
others, so some languages need about five times as many tokens as others for the same information; since the API
charges per token, those speakers pay more. The same languages also get worse results, because long token sequences
leave less room for in-context examples. Fragmentation correlates negatively (about -0.5) with the Human Development
Index of the country with most speakers, which the authors call "double unfairness": the speakers who pay more also
live where the API is least affordable and get less from it. They ask vendors to be transparent and to rethink pricing.

## Key facts it relies on

- Claim: "We show evidence that speakers of a large number of the supported languages are overcharged while obtaining poorer results" (p. 9904, abstract) [quote]
- Range: "with some languages requiring 5 times as many tokens than others" (p. 9906, §2) [quote]
- Who pays: "we find that languages that cost more and perform worse are often associated with populations of speakers for whom the APIs are less affordable on average, exacerbating the economic divide in the accessibility of NLP technology" (p. 9905, §1) [quote]
- Example: "a user in Andhra Pradesh might pay 5× more than an English user in the US for an equivalent use of the model" (p. 9909, end of §4.2) [quote]
- Correlation with development: fragmentation rate against the Human Development Index of the country with most speakers; "We find a strong negative correlation close to -0.5" (p. 9910, §4.4) [quote]
- The term: the authors call the pattern "double unfairness", because speakers from less economically developed countries "are overcharged at a fixed rate per-token due to excessive tokenization, but often derive less utility from the model" (p. 9910, §4.4) [quote]
- Verdict on pricing: "the API pricing policy of charging based on the number of tokens is flawed and extremely unfair towards speakers of the over-fragmented languages" (p. 9912, §7) [quote]
- What they ask of vendors: "we encourage the vendors to be more transparent about their models’ limitations and rethink their pricing policy" (p. 9912, §7) [quote]
- Limits the authors state: FLORES-200 is professionally translated text ("translationese"); ChatGPT's training-language mix is unknown and estimated from CC100; closed APIs limit reproducibility (p. 9912, Limitations) [paraphrase]

## Critical notes

- A peer-reviewed conference paper (EMNLP main conference), not a journal article. The journal article found that
  carries the claim is caffoni2026cost (AI & Society), which quotes this paper's Andhra Pradesh sentence (Caffoni
  p. 5531); the quotation there matches this source word for word.
- Correction to lead 41: the summary named this paper correctly; its own figure is "5 times" (tokens) and "5×" (price
  in the Telugu example), not 17x.
- The HDI link is a correlation at language level (one country per language), not a measure of who actually pays; the
  authors use HDI "as a proxy for affordability" (p. 9906, §2, RQ4). Data are from 2023 models and prices.
- Seeking the evidence against: the paper finds the disparity is "not caused just by data imbalance" but by script
  and Unicode properties (p. 9905, §1, paraphrase), which cuts against reading it as a firm's choice alone;
  perry2026tokenizer (2026, non-peer-reviewed) reports that tokenizer design changes the ratio a great deal, which
  cuts the other way.
- Bearing: supports F7 (price per task rises for speakers of over-fragmented languages, and these are poorer on
  average) and extends it from licence tier to language; contests in part DRAFT_v10 L848-851 (no price gate) for
  per-token use; supports R3 (report results by reader class, DECISIONS D11), here by language; correction (lead 41).
- Draft lines: L484-503 (F7), L653 (Table 2, F7 row), L848-851, L743-747 (R3 slot).
Corrected by W-2: the Andhra Pradesh sentence stands at the end of §4.2 ("RQ2 (cost)"), immediately before the §4.3 heading on p. 9909; locator §4.3 → end of §4.2 (key fact and pages_read).
