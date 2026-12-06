---
citekey: radley2013reduction
title: Reduction in medication errors in hospitals due to adoption of computerized provider order entry systems
authors: Radley, David C; Wasserman, Melanie R; Olsho, Lauren EW; Shoemaker, Sarah J; Spranca, Mark D; Bradshaw, Bethany
year: 2013
doi: 10.1136/amiajnl-2012-001241
source_basis: full-text
pages_read: whole article (Europe PMC XML, no page numbers; cited by section)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RW/radley2013reduction/fulltext.xml
sha256: 352f3412505bfcdcb6421a49b8b279993dce08df979b4b55001af8659c672749
verified: corrected
structure_sections: R1
type: article
venue: Journal of the American Medical Informatics Association 20(3), 470-476
source_url: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3628057/fullTextXML
record_check: crossref https://api.crossref.org/works?query.bibliographic=Radley+medication+errors+CPOE (10.1136/amiajnl-2012-001241, 20(3) 470-476)
facet: RW
supersedes: none
written: 2026-12-05
---

## Summary

Read in full (cited by section; the XML carries no page numbers). A systematic review and meta-analysis of the effect
of computerized provider order entry (CPOE) on medication errors in US hospitals. The authors combine it with survey
data on adoption to estimate national effects. Pooling nine studies, they find that processing an order through CPOE
lowers the chance of an error on that order by 48% (95% CI 41-55%). Eight of the nine studies found a decrease; one
found a non-significant increase. At 2008 adoption levels they estimate a 12.5% national reduction, about 17.4
million errors averted a year. The Discussion reports a study they excluded in which most post-implementation errors
were caused by the CPOE system itself.

## Key facts it relies on

- Effect: CPOE "decreases the likelihood of error on that order by 48% (95% CI 41% to 55%)" Abstract, Results [quote].
- Consistency: "Among the nine pooled studies, eight found a decrease in medication error frequency after CPOE implementation." Results [quote]; the ninth (Walsh et al.) found an increase from 18 to 22 per 1,000 orders, not significant. Discussion [paraphrase].
- National estimate: about 12.5% fewer errors (bounds 10.6-14.4%), about 17.4 million a year, at 2008 adoption. Results [paraphrase of figures].
- New errors: in Bradley et al. (excluded from the pooled estimate), "of the 164 errors reported during the study's post-CPOE implementation period, 117 were related to the use of the CPOE system itself" Discussion [quote].
- Funding: AHRQ contract, US Department of Health and Human Services. Funding note [paraphrase].

## Critical notes

Peer-reviewed meta-analysis. Funded by a US federal agency during a federal push to adopt health IT (HITECH,
introduction). That gives the funder an interest in the result, though it is not the vendor; read with Koppel et al.
2005 (koppel2005role) for errors the system creates. The national figure rests on survey-based adoption estimates
with non-probability bounds (Methods). It is the clearest "it works" case in this facet. Processing an order through CPOE rather than by hand roughly halves the chance of an error on it (Abstract); which functions produce the effect (handwriting, transcription, dosage support are offered as possibilities in the Introduction) the authors could not measure (Discussion).

Bearing: supports R1 (moving ordering work into the system cuts errors by about half per order, Abstract); the
system-caused errors in the Discussion narrow it.
Draft lines: DRAFT_v9 §6 slot R1 (held row "help built into the system").

Read by R-3: fulltext.xml re-hashed (match) and read whole; 3/3 source quotations exact; figures (48%, 41-55%; eight of nine; Walsh 18 → 22 per 1,000; 12.5%; 17.4 million; Bradley 117 of 164) confirmed. V-2's OVERSTATED wording applied after checking: the Introduction offers handwriting, transcription and dosage support only as "may reduce" mechanisms, and the Discussion says the authors "could not systematically capture and quantify" specific functionalities. Bearing unchanged.
