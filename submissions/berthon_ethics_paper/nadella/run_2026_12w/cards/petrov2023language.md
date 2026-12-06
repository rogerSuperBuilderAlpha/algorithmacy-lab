---
citekey: petrov2023language
title: Language Model Tokenizers Introduce Unfairness Between Languages
authors: Petrov, Aleksandar; La Malfa, Emanuele; Torr, Philip H. S.; Bibi, Adel
year: 2023
doi: 10.52202/075280-1608
source_basis: partial-text
pages_read: PDF pp. 1-2 (abstract, §1), p. 7 (§5 opening and §5.1 Cost), p. 10 (§§7-8 related work and conclusion); tables on pp. 4-5 seen for the language figures only; appendices not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/petrov2023language/petrov2023.pdf
sha256: 2a867076a1020580c1072f649f569b1308c6fe0b94f311da105329f49dfd2128
verified: true
structure_sections: F7; R3; correction
type: conference paper
venue: Advances in Neural Information Processing Systems 36 (NeurIPS 2023), pp. 36963-36990
source_url: https://proceedings.neurips.cc/paper_files/paper/2023/file/74bb24dca8334adce292883b4b651eda-Paper-Conference.pdf
record_check: crossref https://api.crossref.org/works/10.52202/075280-1608 (title, four authors, 2023, NeurIPS 36, pp. 36963-36990, proceedings-article); title on the saved PDF matches
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in part: abstract, introduction, the cost section and the conclusion, from the NeurIPS camera-ready PDF
(locators are PDF pages). Four Oxford authors tokenize the FLORES-200 parallel corpus, the same sentences in some 200
languages, with the tokenizers of commercial and open models and compare the encoded lengths. The same content needs
very different numbers of tokens by language, up to 15 times as many in some cases, and the gap persists in
tokenizers built for multilingual use and at the character and byte level. Because commercial APIs charge per token
(or per Unicode character), the length gap becomes a price gap: about 50% more for German or Italian than English on
ChatGPT and GPT-4, and more than 12 times more for Dzongkha, Odia, Santali or Shan. The authors name three harms
(cost, latency, how much text fits in the context window) and propose "multilingual tokenization parity" as a design
target for future models. The paper measures API pricing in 2023 for named services; it does not study end users'
subscription plans.

## Key facts it relies on

- Headline: "The same text translated into different languages can have drastically different tokenization lengths, with differences up to 15 times in some cases." (PDF p. 1, abstract) [quote]
- Cost to users: "these discrepancies lead to users of some languages paying at least 2.5 times more for the same task as users of English." (PDF p. 2, §1 item 1) [quote]
- Equity stake named by the authors: "Differing cost of access could also reinforce inequality in opportunities for economic mobility and social participation" (PDF p. 1, §1) [quote]
- Price per language: "For ChatGPT and GPT-4, the cost to process a text in German or Italian is about 50% higher than to process the same text in English" (PDF p. 7, §5.1) [quote]
- Worst cases: "Using them in Dzongkha, Odia, Santali or Shan, the most expensive languages for these services, costs more than 12 times more than in English." (PDF p. 7, §5.1) [quote]
- Per-character pricing does not escape it: "both the per-token and the per-character approaches result in large disparities in the cost for users of different languages to use the exact same service." (PDF p. 7, §5.1) [quote]
- Multilingual tokenizers too: "even tokenizers explicitly trained for multilingual support exhibit tokenization lengths that vary by up to a factor of 13" (PDF p. 10, §8) [quote]
- The remedy is a design property: "tokenizers should produce similar encoded lengths for the same content across languages" (PDF p. 2, §1) [quote]

## Critical notes

- A peer-reviewed conference paper (NeurIPS main track), not a journal article. The journal article found that carries
  the same claim is caffoni2026cost (AI & Society), which cites this paper for the 1:15 Shan ratio (Caffoni p. 5532);
  the measurement itself has no journal version that I found (log, lead 41).
- Correction to lead 41: the summary's "17x" is not in this paper. Its figures are "up to 15 times" (tokens, any
  tokenizer, p. 1), "up to a factor of 13" (multilingual tokenizers, p. 10) and "more than 12 times" (cost against
  English, p. 7). The 17x figure comes from a 2026 non-peer-reviewed post (perry2026tokenizer).
- Scope: prices are 2023 API list prices for named services, charged per token to developers and API users. The paper
  does not test flat-rate consumer subscriptions, where the same tokenization would show up as usage limits and
  shorter effective context rather than a bill; its context-window point (p. 2, item 3) is the closest it comes.
- Counter-evidence to seek: later tokenizers. perry2026tokenizer reports that one model family improved (Llama 3 to
  Llama 4) and that Google's family keeps the worst-case ratio near 5x, so the size of the gap is a design choice that
  firms can and do change.
- Bearing: supports F7 and extends it from licence tier to language, as a price per unit of the same task that rises
  for speakers of less-represented languages; contests in part DRAFT_v10 L848-851 ("A gate of skill or price on the
  tool is unlikely") and the DECISIONS paragraph's "the tool is open", for API-priced use; supports R3's clause that
  results be reported by reader class (DECISIONS D11), here by language; correction (lead 41's 17x).
- Draft lines: L484-503 (F7), L653 (Table 2, F7 row), L848-851 (price gate), L743-747 (R3 slot).
