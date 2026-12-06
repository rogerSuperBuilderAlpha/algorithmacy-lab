# RS.log — run_2026_12r, stage D, facet RS (scholarship, novelty, normative theory)

Agent-written (RS drafter, Opus 5.5). The author has not reviewed it and none of the text is his. One line per
search and per source: time (local, 4 Dec 2026), query or URL, result, status. Client `research-fetch/1.0`; no
e-mail, key, cookie or project name in any request. Guards: nothing from model memory; every quotation with a
locator; unverified items labelled; nothing here enters the manuscript.

## Log

- 09:41 read D_BRIEF_COMMON, run_2026_11 PLAN §§7-8, run_2026_12 PLAN §§3-5, RUN PLAN, FACETS §RS, DRAFT_v6 L20-30, 84-110, 192-226, 706-735, 755-775, 815-845; SOURCES.tsv RS rows; SCOUT.log RS lines 136-142
- 09:42 dedupe grep (CARD_INDEX, references.bib, literature/cards, run_2026_1*/cards): balan, pi2026, maas2025, bartha2010 absent; shapiro2026metacognitive, dominguez2023responsible, maas2022machine, almada2019human, pettit2012peoples in bib only; buhmann in bib as buhmann2019managing (abstract only, no card) -> will reuse that key, not buhmann2020managing; kaminski2021right CARDED (berthon_ethics_course); martin2019ethical CARDED (partial-text); gadeke2020mugger, bartha2019analogy, lovett2026republicanism, nama2026agentic (full-text, arXiv AAM), nama2026from CARDED
- 09:43 crossref 10.3389/feduc.2026.1702457 -> title/author/venue/date match; CC BY 4.0
- 09:43 GET frontiersin.org .../10.3389/feduc.2026.1702457/pdf -> 200 PDF 12 pp; read whole -> DONE balan2026skills
- 09:50 openalex DOI lookups x10 (RS rows 2-11): OA routes found for pi (arXiv 2605.09793), dominguez (UNED repository), maas2022 (Springer), lazar (arXiv 2404.05990), maas2025 (AAAI OJS); shapiro hybrid (T&F); buhmann green (NVA hdl 11250/2723863); almada, pettit2012, bartha2010 closed
- 09:51 GET arxiv.org/pdf/2605.09793 -> 200 PDF 36 pp; read pp. 1-15 -> DONE pi2026push (partial-text; ACM VoR dl.acm.org 403, not compared)
- 09:51 GET dl.acm.org/doi/pdf/10.1145/3805689.3812323 -> 403 bot wall (attempt 1 of VoR; not retried, arXiv used)
- 09:51 GET tandfonline .../10.1080/17439884.2026.2652638 pdf -> 403 (1); research-information.bris.ac.uk record -> bot challenge (2); tandfonline /doi/full -> 403 challenge (3) -> BLOCKED full text; carded from OpenAlex abstract -> DONE shapiro2026metacognitive (abstract)
- 09:52 GET journals.sagepub.com pdf 10.1177/20539517231219958 -> 403; GET e-spacio.uned.es bitstream -> 200 PDF 15 pp; read pp. 1-6, 10-11 -> DONE dominguez2023responsible
- 09:52 GET link.springer.com pdf 10.1007/s00146-022-01400-7 -> 200 PDF 8 pp; read pp. 1493-1499 -> DONE maas2022machine
- 09:53 GET arxiv.org/pdf/2404.05990 -> 200 PDF 24 pp; crossref 10.7551/mitpress/14962.003.0004 match (pp. 37-60, 2024-12-17); read PDF pp. 1-2, 11-16 -> DONE lazar2024automatic (partial-text, preprint)
- 09:53 GET ojs.aaai.org .../31902/34069 -> 200 PDF 3 pp; read whole -> DONE maas2025making (RESERVE row used: Buhmann and Almada blocked)
- 09:54 buhmann2019managing: hdl.handle.net/11250/2723863 -> NVA JS app (1); api.nva.unit.no/download/public/<file> -> 403 (2); .../download/public/<pub>/files/<file> -> 403 (3) -> BLOCKED; NVA lists accepted-version files "Buhmann+et+al+2020.pdf"; version of record JBE 163(2):265-280, Springer
- 09:55 almada2019human: OpenAlex closed, S2 openAccessPdf CLOSED, arXiv API title search 0 hits, Crossref finds only a different SSRN paper (10.2139/ssrn.3264189, 2018) -> BLOCKED (ACM DL, ICAIL 2019 proceedings pp. 2-11); not carded
- 09:55 pettit2012peoples (CUP, closed), bartha2010parallel (OUP, closed): no OA copy per OpenAlex -> BLOCKED; not carded (books; library: CUP and Oxford Academic)
- 10:05 theory checks (no new card): Bartha SEP local copy (sha256 e700aae9…, the file on bartha2019analogy) §3.5.2 read: two conditions "Prior Association" and "Potential for Generalization ... no critical disanalogy between the domains"; critical features are fixed by the prior association. GET plato.stanford.edu/entries/reasoning-analogy/ -> revision still 25 Jan 2019. CARDED bartha2019analogy
- 10:07 Lovett SEP local copy (republicanism.html) searched: "The slave lacks freedom because he is vulnerable to the arbitrary power of his master; whether his master happens to exercise that power is neither here nor there." found in §1.3 (between the §1.3 and §2.1 headings). Live page revision 12 Aug 2026 unchanged. CARDED lovett2026republicanism
- 10:08 Gädeke local PDF (sha256 0ee9d676…) searched: p. 200 quotation in DRAFT_v6 L220-221 found verbatim; p. 214 "episodic forms of power are only instances of domination when the relevant power is itself structurally enabled"; p. 219 restates the test as structural enablement. CARDED gadeke2020mugger
- 10:10 Hoeksema 2025 local text searched: L223-224 quotation ("of little consequence by themselves", "amount to a significant level of domination in aggregate") found, attributed by Hoeksema to O'Shea 2018 and Lazar 2021; footnote 19 (p. 28 by the page markers) asks whether digital environments leave any "instantiations of episodic power". CARDED hoeksema2025republican (footnote 19 not on that card; noted in RS.md for the lead)
- 10:12 Martin 2019 local PDF (sha256 4bdbb096…) searched for affected-party terms: "stakeholder" pp. 1, 2, 4, 5; "due process" PDF pp. 5, 10, 13; "contest", "redress", "affected" absent. CARDED martin2019ethical (partial-text)
- 10:14 Scholar Gateway semanticSearch (natural-language novelty question) -> ACCESS_DENIED (one try, as the brief allows)
- 10:15 Consensus q "AI literacy history of literacy lessons from print literacy campaigns repeating errors" (page_size 50) -> 50 hits, titles all read, abstracts read for 4 (Ginsberg & Zhao 2025; Krichevsky 2026; Jeon et al. 2025; Knaus 2025); kept Knaus 2025
- 10:16 Consensus q "corporate AI skilling programs give tool and training but not control, record or recourse to people affected by AI decisions" (30) -> 30 titles read; Domínguez Figaredo & Stoyanovich already carded here; nothing new kept
- 10:16 Consensus q "historical analogy literacy sponsorship Brandt generative AI corporations sponsors of literacy" (30) -> 30 titles read; abstracts read for Nichols et al. 2024, Rapanta et al. 2025, Fuller 2022; none tests firms or states error by error; nothing kept
- 10:16 Consensus q "deployer duties to persons affected by AI agents: action logs, receipts, access to records, contestation, business ethics" (30) -> 30 titles read; Li 2026 CARDED li2026accountability (RC, this run); receipt/attestation preprints (Figuera 2026; Zhang 2026; Salfeld-Nebgen 2026; Racioppi 2026) seen as titles only, not opened -> leads for RC, UNVERIFIED
- 10:18 OpenAlex /works?search= and filter=title_and_abstract.search (6 queries over two sittings) -> HTTP 429 each, 3 retries with backoff -> BLOCKED (DOI lookups worked all session)
- 10:18 Crossref query.bibliographic x3 and query.title x5 (from 2019) -> totals 0.4-3.0 million (bag-of-words); top 10-15 titles read; one new title "Limitations of AI Skilling Programs in India: A Critical Analysis" (10.52783/jier.v4i2.1173) has no abstract in Crossref -> not opened, UNVERIFIED lead
- 10:19 Semantic Scholar /paper/search x4 -> 429 each (3 tries) -> BLOCKED
- 10:20 arXiv API (export.arxiv.org, https) x5 abstract-field queries -> totals 0, 2, 0, 10, 0; titles read; only Lund & Teel 2026 relevant (CARDED lund2026powerknowledge)
- 10:21 WebSearch x2 (discovery only) -> no scholarly work testing AI distribution against literacy history; nothing kept
- 10:22 GET link.springer.com pdf 10.1007/s35834-025-00511-7 -> 200 PDF 21 pp; crossref match (Knaus, ZfB 16(2):473-493, 2025-10-23, CC BY); read pp. 473-477, 483 -> DONE knaus2025why
- 10:24 Consensus q "AI literacy responsibilization shifts burden onto users instead of designers and deployers" (30) -> 30 titles read; Paljor et al. 2026 CARDED paljor2026preparing (run_2026_12); Ivic et al. 2026 new
- 10:25 ivic2026building: OpenAlex closed; PubMed efetch PMID 42745006 abstract saved; Crossref authors Ivic, Ratzan, Parker (MISMATCH with Consensus "Britt"; card follows the record) -> DONE ivic2026building (abstract)
- 10:26 nama2026from: OpenAlex closed, no repository copy; arXiv author search finds only 2605.27396 (the agentic-debt paper) -> full text still BLOCKED; nama2026agentic already full-text (arXiv AAM, run_2026_12). Not re-carded
- 10:27 quotation check (precheck functions imported read-only, no file written): 8 RS cards, sha256 all match, tags valid; 1 quotation not string-matched (dominguez Table 1 cell; confirmed in a layout extraction, noted on the card)
- 10:35 wrote RS_NOVELTY_SEARCH.md and RS.md; 9 cards staged (cap 12); stopped cleanly
