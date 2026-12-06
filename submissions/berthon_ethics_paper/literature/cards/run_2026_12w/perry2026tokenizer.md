---
citekey: perry2026tokenizer
title: The Tokenizer Tax
authors: Perry, Noah; Kantharuban, Anjali; Luger, Sarah; Guzmán, Francisco
year: 2026
doi: null
source_basis: full-text
pages_read: whole post (sections "From text to tokens" to "A different take on equity", Table 1, Figure 2 caption)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/clear2026tokenizer/post_extract.txt
sha256: 5bfb7611b0cd75bfa68d6baa600eb22cb5cbd058515b8fe58489724e98d13bdf
verified: corrected
structure_sections: F7; R3; correction; counter
type: blog post (coalition research post; not peer-reviewed)
venue: CLEAR (Coalition for Language Equity in AI Research) blog, published 2026-09-29
source_url: https://clear-languages.org/blog/the-tokenizer-tax
record_check: no DOI. The page is a JavaScript application; the post's record (title "The Tokenizer Tax", publishedAt 2026-09-29, the four authors, bodyHtml) is embedded in the site's public bundle /assets/index-D8afrL9c.js, saved as bundle.js.txt (sha256 ff8c4528650a1857e70068fc59c6d9cb70bffa2ac1ecfe861c2aa806fdde5171); post_extract.txt is the text extracted from it with python3 -I. Secondary reports (deeplearning.ai The Batch; restofworld.org, 26 Oct 2026) link this URL as CLEAR's study
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in full. A coalition of academic, industry and non-profit members tokenizes FLORES-200 (about 200 languages)
with the tokenizers of current models from major labs and reports, for each model family, the ratio of tokens needed
by its most expensive language to its cheapest for the same content, plus a Gini coefficient. Among the top 20
languages by web presence the models are nearly equal (1.5x to 3.1x "with only one exception"; Table 1 lists Falcon 3 at 4.5x); across all FLORES-200 languages the ratio runs
from 2.7x (Meta's NLLB translation model) to 17x (Falcon 3). The post grades models A to F; no general-purpose
frontier model scores better than B, and most score F. It shows that the gap is a design choice: Google's family
keeps it at 5.1x, Llama improved from 14.8x to 9.5x, and Qwen got worse between versions. It calls the gap a
regressive "tokenizer tax" and states that per-token pricing makes it a price gap. This is the source of lead 41's
"17x" and "CLEAR" study.

## Key facts it relies on

- Pricing premise: "LLM providers typically charge by the token, irrespective of language." (section "From text to tokens") [quote]
- Metric: "Our headline metric is the max/min token count ratio, which measures how many times more tokens the most expensive language needs compared to the cheapest one for the same content." (section "Measuring cost inequity at scale") [quote]
- Where the gap starts: "For the world’s top 20 languages by web presence, the models in our study are nearly equitable" (section "Beyond 20 languages") [quote]
- The 17x: "Across the FLORES-200 languages, the ratio ranges from 2.7x for the most equitable tokenizer to 17x in the worst case." (section "Beyond 20 languages") [quote]
- Table 1 values (FLORES-200 max/min): Falcon 3 (TII) 17.0x, grade F; Phi-4 (Microsoft) 15.0x, F; GPT-5 / gpt-oss (OpenAI) 13.8x, F; Claude Fable 5 / Opus 4.8 (Anthropic) 9.3x, D; Gemini / Gemma (Google) 5.1x, B; NLLB-200 (Meta, translation) 2.7x, A (Table 1) [paraphrase]
- Grades: "In our analysis, no general purpose frontier model earns better than a B, and most get an F." (section "Beyond 20 languages") [quote]
- Persistence since 2023: "we find these disparities remain unchanged in frontier models" (section "Measuring cost inequity at scale", citing Petrov et al. 2023 and Ahia et al. 2023) [quote]
- Regressive: "the less digital presence a language has, the higher the rate its speakers pay" (section "Measuring cost inequity at scale") [quote]
- A choice, not a limit: "Models receive failing grades (max/min ratio above 12x) because tokenizer equity wasn’t prioritized, not because it is technically infeasible." (section "Some labs are intentionally multilingual") [quote]
- Change over versions: "from Llama 3 to Llama 4, the max/min ratio went from 14.8x to 9.5x" (section "Some labs are intentionally multilingual") [quote]

## Critical notes

- Not peer-reviewed: a coalition blog post with no methods paper or data release in the pages read. Carded because
  it is the origin of lead 41's 17x. The peer-reviewed carriers of the underlying claim are petrov2023language and
  ahia2023all (conference papers) and caffoni2026cost (journal, secondhand); none reports 17x.
- Correction to lead 41: "17x" is a max/min ratio between the most and least expensive languages for the worst model
  (Falcon 3), not a ratio to English and not an average. The post's own teaser, "Why using the same model could cost
  up to 17x more in emerging markets" (bundle record, excerpt field), goes further than the body: the body measures
  languages, not markets. The lead's "CLEAR study" is this post (29 Sep 2026).
- Partly interested source; corroborate. The site lists its contact address at a translation-technology company
  (lilt.com) and contributors from industry, including that company's VP of Research (team data in the bundle). The
  coalition's case that language equity is under-served aligns with members' line of business. Corroboration of the
  direction: petrov2023language and ahia2023all. No corroboration found for the 2026 per-model ratios.
- Microsoft's Phi-4 scores F (15.0x); the paper's voices include Microsoft, so this bears on Table 2's F7 row. Model
  names and ratios are the post's and are unverified against any lab's documentation.
- Seeking the evidence against: the post itself shows the gap is small for the top 20 languages and that some firms
  narrow it (Google 5.1x; Llama 14.8x to 9.5x), so the exclusion is concentrated at the long tail and is not uniform
  across suppliers.
- Bearing: supports F7 in its language form (a per-unit price that rises for less-represented languages);
  contests in part L848-851 (no price gate) for per-token use; supports R3's "report by reader class" (DECISIONS D11)
  and gives a working example of a public, independent per-language measure; counter in part (top-20 parity; firms
  that narrow the gap); correction (lead 41's 17x and "CLEAR").
- Draft lines: L484-503 (F7), L653 (Table 2, F7 row, Microsoft cell), L848-851, L743-747 (R3 slot).
Corrected by W-2: the post says the top-20 ratios "sit between 1.5x and 3.1x with only one exception" (section "Beyond 20 languages"); Table 1's top-20 column shows Falcon 3 at 4.5x. The Summary dropped the exception; restored.
