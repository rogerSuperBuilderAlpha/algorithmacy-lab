---
citekey: cjeu2023ff
title: Judgment of the Court (First Chamber) of 4 May 2023, F.F. v Österreichische Datenschutzbehörde, intervening party CRIF GmbH, Case C-487/21
authors: Court of Justice of the European Union (First Chamber)
year: 2023
doi: null
source_basis: full-text
pages_read: paras 1-54 and operative part (whole judgment)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RL/cjeu2023ff/judgment.xhtml
sha256: 6173cd6dc96a5842e467a8e39ce66220c3ff07e8e9cb896204f096adb8f08830
verified: corrected
structure_sections: law; F3; E7; counter
type: court judgment
venue: Court of Justice of the European Union, Case C-487/21, 4 May 2023 (CELEX 62021CJ0487); reference from the Bundesverwaltungsgericht (Austria)
source_url: http://publications.europa.eu/resource/celex/62021CJ0487
record_check: Publications Office CELLAR, CELEX 62021CJ0487, English xhtml fetched this run; header "JUDGMENT OF THE COURT (First Chamber) 4 May 2023", "In Case C‑487/21"
facet: RL
supersedes: none
written: 2026-12-04
---

## Summary

Read in full (English text; language of the case German). A person asked CRIF, a credit-information agency, for access under GDPR art. 15 and for copies of the e-mails and database extracts holding his data; CRIF sent a summary list, and the Austrian authority rejected his complaint (paras 9-13). On reference from the Federal Administrative Court, the Court held that the art. 15(3) copy must be "a faithful and intelligible reproduction of all those data", and that it extends to extracts from documents, whole documents or database extracts where that is essential for the person to exercise her GDPR rights (para 45; ruling point 1). The copy is not a separate right from art. 15(1) and relates to personal data, not to documents as such (para 32). Personal data include information produced by processing, such as an assessment of creditworthiness (para 26). The rights of others, "including trade secrets or intellectual property, and in particular the copyright protecting the software", limit the copy, but the balancing should not end in refusing all information (paras 43-44).

## Key facts it relies on

- Facts: CRIF "sent the applicant in the main proceedings, in summary form, the list of his personal data undergoing processing" (para 11) and the authority "rejected that complaint" (para 13). [quote]
- Derived data: personal data include "all information resulting from the processing of personal data relating to an identified or identifiable person, such as the assessment of that person’s creditworthiness or his or her ability to pay." para 26 [quote]
- No separate right: art. 15(3) first sentence "cannot be interpreted as establishing a separate right from that provided for in Article 15(1)"; "The copy must therefore contain all the personal data undergoing processing." para 32 [quote]
- Purpose: the right of access serves rectification, erasure, restriction, objection and the "right of action where he or she suffers damage, laid down in Articles 79 and 82". para 35 [quote]
- Context: reproducing documents or database extracts "may prove to be essential" (para 41) "where the contextualisation of the data processed is necessary in order to ensure the data are intelligible" (para 41), in particular "where personal data are generated from other data" (para 42). [quote]
- Limits: the copy "must not adversely affect the rights and freedoms of others, including trade secrets or intellectual property, and in particular the copyright protecting the software." para 43 [quote]; the balancing should not result in "a refusal to provide all information to the data subject" (para 44, quoting recital 63). [quote]
- Ruling 1: the data subject "must be given a faithful and intelligible reproduction of all those data", including copies of extracts or entire documents "if the provision of such a copy is essential in order to enable the data subject to exercise effectively the rights conferred on him or her by that regulation". operative part, point 1 [quote]

## Critical notes

- The judgment settles what the art. 15(3) copy must contain: all the data, faithfully and intelligibly, with document context where needed. It does not reach art. 15(1)(h) or the logic of a decision; the creditworthiness score itself is personal data (para 26), but how it was produced is a question for `cjeu2025dun` (already carded).
- In this case the route worked only by litigation: the controller gave a summary, the national authority sided with the controller, and the person (represented by M. Schrems, header) had to go to the administrative court, which referred to Luxembourg; the judgment is a preliminary ruling, so the outcome for him is for the national court (para 54). The trade-secret and software-copyright limit (para 43) is the opening a deployer of an AI system would use.
- The EDPB's 2025 report repeats this ruling's wording as the standard and finds controllers who "never include extracts of documents" (`edpb2025implementation`, p. 16): the law is clear and practice lags.
- R-1 read (4 Dec 2026): Bearing's "a copy of her part of the record" was FACETS.md's summary, not DRAFT_v6's words; replaced with the draft's sentence (V-1 FIX; V-1 gave L870, but the sentence ends on L869, read by R-1). All 15 source quotations exact at the paragraphs given.
- Bearing: supports (law; F3) L79-80 and L604 that EU law gives her "a copy of her personal data", and makes the copy broader than a list (it includes scores derived about her and, where needed, the documents); narrows (E7; counter to a simple reading of the route as accessible) because in this case the authority refused and the copy came only through the courts. It is precedent close to the §7 third duty (DRAFT_v6 L868-869: "gives her a copy of the part that concerns her"), for personal data, though not for a log of an agent's actions that is not her personal data.
- Draft lines: L27, L79-80, L604, L823 (record owed to her), L868-869 (the third duty).
