# SCOUT.log — run_2026_12r, stage S

Agent-written (scout, Opus 5.5). The author has not reviewed it and none of the text is his. One line per search and
per fetch: time (local, 4 Dec 2026), query or URL, where, result / hits kept. Client name on every request:
`research-fetch/1.0`; no e-mail, key or cookie sent. No full texts downloaded (record pages and metadata only).
FACETS.md leads are treated as leads; every record field in `SOURCES.tsv` comes from a record fetched in this run
(Crossref/OpenAlex API, publisher or official page) or from a card already in the library. Web-search hits are
logged with the result URL that was then opened; a search hit not opened is not a record.

## Log

- 09:19:27 rechtspraak open data META ECLI:NL:GHAMS:2023:793 -> fetched
- 09:19:28 rechtspraak open data META ECLI:NL:GHAMS:2023:796 -> fetched
- 09:19:28 rechtspraak open data META ECLI:NL:GHAMS:2023:804 -> fetched
- 09:3x [RL] websearch "CJEU C-203/22 Dun & Bradstreet Austria judgment 27 February 2025 article 15(1)(h)" -> 10 hits; opened curia press release cp250022en.pdf (No 22/25, 27 Feb 2025) -> kept cjeu2025dunbradstreet; EUR-Lex ELI page returned empty, EUR-Lex CELEX:62022CJ0203 HTML returned 0 bytes (bot wall, not retried beyond 1), CURIA juris list is a JS app
- 09:3x [RL] websearch "Amsterdam Court of Appeal 4 April 2023 Uber drivers automated decision article 22" -> 10 hits; secondary summaries only (eurofound, wageindicator, techcrunch); Ola ECLI:NL:GHAMS:2023:804 named in wageindicator
- 09:3x [RL] rechtspraak open-data API META for ECLI:NL:GHAMS:2023:793/796/804 -> "Request Rejected" (bot wall); uitspraken.rechtspraak.nl -> 403. Not circumvented. Uber/Ola rows kept UNVERIFIED
- 09:3x [RL] websearch "EDPB Guidelines 01/2022 right of access version 2.0" -> 16 hits; opened edpb.europa.eu guidelines page -> version 2.1, 17 April 2023, final -> kept edpb2023guidelines
- 09:20:03 crossref q "Ausloos Dewitte Shattering one-way mirrors data subject access rights in practice" -> 200, top: Shattering one-way mirrors – data subject access rights in practice | Ausloos, Jef; Dewitte, Pierre | 2018-2-1 | International Data Privacy Law | v8(1) pp4-28 | journal-article | 10.1093/idpl/ipy001
- 09:20:07 crossref q "Mahieu Asghari van Eeten Collectively exercising the right of access" -> 200, top: Collectively Exercising the Right of Access: Individual Effort, Societal Effect | Mahieu, Rene; Asghari, Hadi; van Eeten, Michel | 2018 |  | v() pp | posted-content | 10.2139/ssrn.3107292
- 09:20:11 crossref q "Bufalieri GDPR going beyond borders right of access field study" -> 200, top: GDPR: When the Right to Access Personal Data Becomes a Threat | Bufalieri, Luca; Morgia, Massimo La; Mei, Alessandro; Stefa, Julinda | 2020-10 | 2020 IEEE International Conference on Web Services (ICWS) | v() pp75-83 | p
- 09:20:13 crossref q "Urban Tatang Degeling Holz Pohlmann study on subject data access in online advertising after the GDPR" -> 200, top: A Study on Subject Data Access in Online Advertising After the GDPR | Urban, Tobias; Tatang, Dennis; Degeling, Martin; Holz, Thorsten | 2019 | Lecture Notes in Computer Science | v() pp61-79 | book-chapter | 10.1007/978-
- 09:20:16 crossref q "right of access GDPR controllers responses audit study subject access requests compliance" -> 200, top: SUBJECT ACCESS REQUESTS |  |  | EU General Data Protection Regulation (GDPR): An Implementation and Compliance Guide - Second edition | v() pp222-235 | book-chapter | 10.2307/j.ctt1trkk7x.15
- 09:20:18 crossref q "Article 22 GDPR litigation automated decision-making case law analysis" -> 200, top: Automated Decision-Making under Article 22 GDPR | Sancho, Diana | 2020-7-31 | Algorithms and Law | v() pp136-156 | book-chapter | 10.1017/9781108347846.005
- 09:20:20 crossref q "Barros Pena Bessa right to explanation automated decision empirical" -> 200, top: The Right to an Explanation in Automated Decision-Making | Almada, Marco | 2026 |  | v() pp | posted-content | 10.2139/ssrn.6826399
- 09:21:36 [RL] CELLAR celex 62021CJ0487 (text/html, en) -> fetched header
- 09:21:37 [RL] CELLAR celex 62022CJ0307 (text/html, en) -> fetched header
- 09:22:03 crossref q "Dexe Franke Söderlund Explaining automated decision-making multinational study GDPR right to meaningful information insurance" -> 200, top: Explaining automated decision-making: a multinational study of the GDPR right to meaningful information | Dexe, Jacob; Franke, Ulrik; Söderlund, Kasia; van Berkel, Niels | 2022-5-3 | The Geneva Papers on Risk and Insuran
- 09:22:05 crossref q "Sarra Contesting algorithmic credit decisions right of access" -> 200, top: Contesting the algorithm: advancing a right to challenge AI decisions under the GDPR for algorithmic fairness | Birahim, Shaikh Afnan | 2025-9-26 | Transforming Government: People, Process and Policy | v19(4) pp895-913 |
- 09:22:07 crossref q "Veale Edwards Clarity surprises and further questions in the Article 29 Working Party draft guidance on automated decision-making" -> 200, top: Clarity, Surprises, and Further Questions in the Article 29 Working Party Draft Guidance on Automated Decision-Making and Profiling | Veale, Michael; Edwards, Lilian | 2017 |  | v() pp | posted-content | 10.2139/ssrn.307
- 09:22:09 crossref q "Kaminski Urban right to contest AI" -> 200, top: Algorithmic Authority and the Right to Contest: Rethinking Due Process in AI-Assisted Public Decision-Making | Tosun Çobanoğlu, Dr.Tuğba | 2026 |  | v() pp | posted-content | 10.2139/ssrn.7160320
- 09:22:10 crossref q "Wachter Mittelstadt Floridi right to explanation does not exist" -> 200, top: Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation | Wachter, Sandra; Mittelstadt, Brent; Floridi, Luciano | 2016 | SSRN Electronic Journal | v() pp | journal
- 09:22:17 openalex doi 10.1093/idpl/ipy001 | OA=True green | Shattering one-way mirrors – data subject access rights in practice | cites=152
- 09:22:17 openalex doi 10.14763/2018.3.927 | OA=True diamond | Collectively exercising the right of access: individual effort, societal effect | cites=68
- 09:22:17 openalex doi 10.1007/978-3-030-31500-9_5 | OA=False closed | A Study on Subject Data Access in Online Advertising After the GDPR | cites=95
- 09:22:18 openalex doi 10.1109/icws49710.2020.00017 | OA=True green | GDPR: When the Right to Access Personal Data Becomes a Threat | cites=58
- 09:22:18 openalex doi 10.1057/s41288-022-00271-9 | OA=True hybrid | Explaining automated decision-making: a multinational study of the GDPR right to | cites=37
- 09:22:18 openalex doi 10.1080/17579961.2025.2469352 | OA=True hybrid | A right to explanation for algorithmic credit decisions in the UK | cites=18
- 09:22:18 oa "Kaminski Urban The Right to Contest AI Columbia Law Review" -> ERROR HTTP Error 429: Too Many Requests
- 09:22:52 openalex doi 10.1093/idpl/ipag008 | OA=True hybrid | Comparing the right to information about automated decision-making to the new ri | cites=7
- 09:22:52 openalex doi 10.1093/idpl/ipx005 | OA=True green | Why a Right to Explanation of Automated Decision-Making Does Not Exist in the Ge | cites=2844
- 14:1x [RL] websearch "Future of Privacy Forum report Automated Decision-Making under the GDPR" -> 10 hits; opened fpf.org resource page -> kept fpf2022automated
- 14:1x [RL] websearch "Digital Omnibus AI proposal November 2025 ... COM(2025) 836" -> 16 hits; opened EPRS briefing PE 782.651 (pp.1-2, 7) -> DROP (final text carded as euomnibus2026)
- 14:1x [RL] websearch "Garante privacy Foodinho ordinanza ingiunzione 10 giugno 2021" -> 17 hits; opened garanteprivacy docweb 9675440 and 10074840 -> kept both
- 14:1x [RL] websearch "EDPB coordinated enforcement framework 2024 report right of access" -> 19 hits; opened EDPB CEF record page -> kept edpb2025implementation
- 14:1x [RL] websearch "Court of Justice 2026 judgment Article 22 GDPR" -> 10 hits; no 2026 CJEU art. 22 judgment found (only SCHUFA, Dun & Bradstreet) -> 0 kept
- 14:1x [RL] websearch "Korea Legislation Research Institute English translation Framework Act ... impacted person" -> 15 hits; opened KLRI hseq 73499 -> already carded korea2025framework; no official translation found
- 14:1x [RL] CELLAR 62021CJ0487, 62022CJ0307 (application/xhtml+xml) -> headers read -> kept cjeu2023ff (CARD), cjeu2023ft (RESERVE)
- 14:1x [RL] EC newsroom article29 item 612053 -> WP251rev.01 record -> kept
- 14:1x [RL] crossref: Ausloos/Dewitte, Mahieu et al., Bufalieri, Urban et al., Dexe et al., Lui et al., Veale/Edwards (dropped: SSRN commentary on draft guidance), Wachter et al. (carded) -> kept 6
- 14:1x [RL] columbialawreview.org "the-right-to-contest-ai" -> record (vol 121 no 7) -> RESERVE
- 14:1x [RL] websearch "AI Act Article 86 right to explanation guidelines Commission AI Office" -> 13 hits; no Commission/AI Office guidance on art. 86 found; opened BEUC-X-2026-003 PDF cover and OUP IDPL ipag008 record -> kept both
- 14:1x [RL] dedupe grep CARD_INDEX/references.bib/cards: cjeu2025dun, euomnibus2026, korea2025framework, wachter2017right found -> DROP as carded
- 09:24:48 crossref q "audit logs for AI agents accountability tamper-evident" -> 200, top: RuntimeGuard-AI: Scalable Tamper-Evident Accountability for High-Risk AI Systems Under the EU AI Act |  | 2026-1-1 | Journal of Computational Analysis and Applications | v35(1) pp | journal-article | 10.48047/jocaaa.2026
- 09:24:50 crossref q "verifiable credentials AI agents authorization delegation" -> 200, top: AI Agents with Decentralized Identifiers and Verifiable Credentials | Garzon, Sandro; Vaziry, Awid; Kuzu, Enis; Gehrmann, Dennis | 2026 | Proceedings of the 18th International Conference on Agents and Artificial Intellig
- 09:24:52 crossref q "authenticated delegation and authorized AI agents" -> 200, top: "Kindness and Firmness" |  | 2019-10-1 | Authorized Agents | v() pp31-72 | book-chapter | 10.1515/9781438476193-004
- 09:24:54 crossref q "agent identity accountability infrastructure receipts AI agent actions" -> 200, top: Accountability arbitrage: ethical tensions in AI agent accountability infrastructure | Li, Alex Chengyu | 2026-9-14 | AI and Ethics | v6(5) pp | journal-article | 10.1007/s43681-026-01369-9
- 09:25:00 [RC] arxiv api ti:"Authenticated Delegation and Authorized AI Agents" -> see row south2025authenticated
- 09:25:00 openalex doi 10.1007/s43681-026-01369-9 | OA=True green | Accountability arbitrage: ethical tensions in AI agent accountability infrastruc | cites=1
- 09:25:39 crossref doi 10.66977/xsci.2611.004p -> 200: Required as a capability, not as a record: accountability evidence for AI agent actions in NIST SP 800-53, OpenTelemetry GenAI telemetry and a multi-agent platform’s public records | Enkhzorigt, Anutsetsen | 2026-11-26 |
- 09:25:39 crossref doi 10.5220/0014234400004052 -> 200: AI Agents with Decentralized Identifiers and Verifiable Credentials | Garzon, Sandro; Vaziry, Awid; Kuzu, Enis; Gehrmann, Dennis | 2026 | Proceedings of the 18th International Conference on Agents and Artificial Intellig
- 09:25:39 crossref doi 10.1007/s43681-026-01369-9 -> 200: Accountability arbitrage: ethical tensions in AI agent accountability infrastructure | Li, Alex Chengyu | 2026-9-14 | AI and Ethics | v6(5) pp | journal-article | 10.1007/s43681-026-01369-9
- 14:2x [RC] microsoft.com licensing DPA page -> title, Nov 2026 version; body client-rendered (not read)
- 14:2x [RC] cloud.google.com/terms/data-processing-addendum -> §4.1, §9.2 read -> kept
- 14:2x [RC] openai.com/policies/data-processing-addendum -> kept; openai.com/policies/services-agreement -> kept
- 14:2x [RC] websearch "Visa Trusted Agent Protocol announcement partners merchants live ... 2026" -> 10 hits; opened investor.visa.com 2026 corrected release and 2025 TAP release (corporate.visa.com copy 404) -> kept 2
- 14:2x [RC] websearch "Agent Payments Protocol AP2 announcement Google Cloud partners" -> 16 hits; opened Google Cloud blog -> already carded parikh2025powering
- 14:2x [RC] websearch "Mastercard Agent Pay agentic tokens first live transaction" -> 17 hits; opened newsroom.mastercard.com 2025 release -> kept; mastercard.com mirror and Australia 2026 release -> 403 (not retried)
- 14:2x [RC] w3.org/TR/vc-data-model-2.0 -> Recommendation 15 May 2025 -> kept; datatracker draft-ietf-scitt-architecture -> RFC 9943 June 2026 -> kept
- 14:2x [RC] crossref q "audit logs for AI agents accountability tamper-evident" / "verifiable credentials AI agents authorization delegation" / "authenticated delegation and authorized AI agents" / "agent identity accountability infrastructure receipts" -> 12 hits read; kept li2026accountability, enkhzorigt2026required (reserve), garzon2026ai (reserve); rest DROP (SSRN unreviewed, off-topic)
- 14:2x [RC] arxiv id_list=2501.09674 -> South et al. 2025 -> kept
- 14:2x [RC] websearch "Copilot Studio agent flows human in the loop request for information approver outside organization" -> 20 hits; opened Learn flows-request-for-information -> kept (tenant-only sentence vs environment note)
- 14:2x [RC] dedupe: parikh2025powering, visa2025trusted, microsoft2026enabling, microsoft2025multistage, microsoft2026audit, chan2024visibility, chan2025infrastructure, c2pa card found -> not re-proposed
- 09:27:32 crossref q "Vaccaro contestability content moderation at the margins appeals" -> 200, top: Contestability For Content Moderation | Vaccaro, Kristen; Xiao, Ziang; Hamilton, Kevin; Karahalios, Karrie | 2021-10-13 | Proceedings of the ACM on Human-Computer Interaction | v5(CSCW2) pp1-28 | journal-article | 10.114
- 09:27:33 crossref q "Yurrita contestability algorithmic decision-making perceived fairness explanations" -> 200, top: Disentangling Fairness Perceptions in Algorithmic Decision-Making: the Effects of Explanations, Human Oversight, and Contestability | Yurrita, Mireia; Draws, Tim; Balayn, Agathe; Murray-Rust, Dave | 2023-4-19 | Proceedin
- 09:27:36 crossref q "Alekseeva Azar Gine Samila Taska demand for AI skills in the labor market" -> 200, top: The Demand for AI Skills in the Labor Market | Alekseeva, Liudmila; Azar, José; Gine, Mireia; Samila, Sampsa | 2019 |  | v() pp | posted-content | 10.2139/ssrn.3470610
- 09:27:39 crossref q "Stephany Teutloff what is the price of a skill value of complementarity AI skills" -> 200, top: What is the Price of a Skill? The Value of Complementarity | Stephany, Fabian; Teutloff, Ole | 2022 |  | v() pp | posted-content | 10.2139/ssrn.4234078
- 09:27:43 crossref q "evaluation Elements of AI online course outcomes participants" -> 200, top: Participants’ evaluation of an online international food safety short course | Ghimire, Ramjee P.; Maredia, Karim M.; Adeyemo, Modupe; Mbabazi, Ruth | 2022-6 | Evaluation and Program Planning | v92() pp102089 | journal-a
- 09:27:45 crossref q "randomized evaluation generative AI training workers program effect" -> 200, top: Generative Ai in Maritime Education and Training: Mapping Applications And Evaluation Methodologies | NACAR, HÜSEYİN FATİH | 2026-6 | Advances in Maritime AI: Applications of Generative and Explainable AI in Systems and 
- 09:27:47 crossref q "Humlum Vestergaard adoption of ChatGPT workers training" -> 200, top: The Adoption of ChatGPT | Humlum, Anders; Vestergaard, Emilie | 2024 |  | v() pp | posted-content | 10.2139/ssrn.4807516
- 09:27:48 crossref q "welfare recipients contesting automated decisions appeals empirical study algorithmic" -> 200, top: How to Study Automated Decisions and Algorithmic Injustice in Online Spaces | Joshi, Divij; Currie, Morgan | 2022 |  | v() pp | book | 10.4135/9781529608410
- 09:27:52 crossref q "people seeking explanation of algorithmic credit denial adverse action notice study" -> 200, top: Spinoza's Denial of Mind-Body Interaction and the Explanation of Human Action | Jarrett, Charles | 2017-11-1 | Spinoza | v() pp201-221 | book-chapter | 10.4324/9781315187983-14
- 09:28:13 crossref doi 10.2139/ssrn.6097566 -> 200: AI Skills Improve Job Prospects: Causal Evidence from a Hiring Experiment | Stephany, Fabian; Teutloff, Ole; Leone, Angelo | 2026 |  | v() pp | posted-content | 10.2139/ssrn.6097566
- 09:28:13 doi "10.1257/rct.17760-1.1" -> ERROR HTTP Error 429: Too Many Requests
- 09:28:14 openalex doi 10.1145/3476059 | OA=True bronze | Contestability For Content Moderation | cites=108
- 09:28:14 openalex doi 10.1080/1369118x.2024.2396621 | OA=True hybrid | ‘Dysfunctional’ appeals and failures of algorithmic justice in Instagram and Tik | cites=26
- 09:28:14 openalex doi 10.1145/3544548.3581161 | OA=True hybrid | Disentangling Fairness Perceptions in Algorithmic Decision-Making: the Effects o | cites=129
- 09:28:14 openalex doi 10.1016/j.labeco.2021.102002 | OA=True green | The demand for AI skills in the labor market | cites=687
- 09:28:15 openalex doi 10.1016/j.respol.2023.104898 | OA=True hybrid | What is the price of a skill? The value of complementarity | cites=250
- 09:28:15 openalex doi 10.1073/pnas.2414972121 | OA=True hybrid | The unequal adoption of ChatGPT exacerbates existing inequalities among workers | cites=220
- 14:3x [RA] websearch "Royal Commission into the Robodebt Scheme final report 7 July 2023" -> 17 hits; robodebt.royalcommission.gov.au timed out (1 attempt); opened pm.gov.au media statement -> kept rcrobodebt2023report
- 14:3x [RA] websearch "Ongekend onrecht ... Kamerstuk 35510 nr. 2" -> 17 hits; opened zoek.officielebekendmakingen.nl/kst-35510-2.html (metadata only) -> kept
- 14:3x [RA] websearch "Microsoft LinkedIn 2024 Work Trend Index wouldn't hire someone without AI skills" -> 19 hits; opened microsoft.com worklab page -> kept
- 14:3x [RA] crossref: Vaccaro contestability; Yurrita; Alekseeva; Stephany/Teutloff; Elements of AI evaluation (0 relevant); RCT generative AI training; Humlum/Vestergaard; welfare contestation (0 relevant); adverse action explanation (0 relevant) -> kept 7 (incl. Are 2024, Stephany et al 2026, Brenøe RCT)
- 14:3x [RA] websearch "independent evaluation of AI skills training programme ... AI literacy" -> 10 hits; opened gov.uk Flexible AI Upskilling Fund evaluation, newyorkfed sr1165, anthropic retraining review -> kept 3; no independent outcome evaluation of Microsoft Elevate, Google AI Essentials or OpenAI Academy found
- 14:3x [RA] websearch "job postings requiring AI certification analysis Lightcast" -> 17 hits; opened Atlanta Fed Workforce Currents 2025-1 -> kept; no study of AI-literacy *certificates* used as a screen found (skills only)
- 14:4x [RA] websearch "Google AI Essentials OR OpenAI Academy OR Microsoft Elevate independent evaluation outcomes" -> 15 hits; only self-published reports (Google impact report, Coursera blog, OpenAI post); opened openai.com understanding-ai-and-learning-outcomes -> RESERVE; no independent evaluation found (supports L234 as of 4 Dec 2026, search-limited)
- 14:5x [RV] websearch "中小学生成式人工智能使用指南（2025年版） 教育部 基础教育教学指导委员会 发布" -> 9 hits; opened eol.cn t20250512_2667831 and _2667827 (reprints) -> kept 2; websearch "moe.gov.cn ... 2025年版 发布 通知" -> 9 hits, no moe.gov.cn original found
- 14:5x [RV] websearch "African Union Continental Artificial Intelligence Strategy July 2024" -> 10 hits; opened au.int document page -> kept
- 14:5x [RV] websearch "Plano Brasileiro de Inteligência Artificial 2024-2028 ..." and "gov.br MCTI ... versão final 2025" -> 16+20 hits; opened gov.br ai-for-the-good-of-all-2025.pdf (front matter via WebFetch cache) -> kept
- 14:5x [RV] websearch "Chile Política Nacional de Inteligencia Artificial actualización 2024" -> 18 hits; bcn.cl idNorma=1210664 did not render; opened Diario Oficial 2600578 p.1 -> kept
- 14:5x [RV] websearch "Kenya Artificial Intelligence Strategy 2025-2030" -> 16 hits; opened ict.go.ke launch page -> kept
- 14:5x [RV] websearch "Nigeria National Artificial Intelligence Strategy 2025 NITDA" -> 19 hits; fetched ncair PDF once with curl to read pp.1-3 (cover, acknowledgements, contents), file deleted immediately -> kept. Note: this was a whole-file fetch; no copy retained
- 14:5x [RV] websearch "PIB Cabinet approves IndiaAI Mission ..." -> 19 hits; pib.gov.in 403, pmindia.gov.in 403 -> RESERVE UNVERIFIED
- 14:5x [RV] websearch "Japan Act on Promotion of R&D and Utilization of AI ... English translation" -> 20 hits; japaneselawtranslation.go.jp 303 to redirect.html (not followed); opened cao.go.jp outline PDF p.1 -> kept outline
- 14:5x [RV] unesco.org AI competency framework for teachers page -> kept; un.org/en/ai-advisory-body -> 403 (UN HLAB report not pursued)
- 09:32:29 crossref q "Almada human intervention in automated decision-making toward the construction of contestable systems" -> 200, top: Human intervention in automated decision-making | Almada, Marco | 2019-6-17 | Proceedings of the Seventeenth International Conference on Artificial Intelligence and Law | v() pp2-11 | proceedings-article | 10.1145/332264
- 09:32:31 crossref q "Buhmann Paßmann Fieseler managing algorithmic accountability Journal of Business Ethics" -> 200, top: Managing Algorithmic Accountability: Balancing Reputational Concerns, Engagement Strategies, and the Potential of Rational Discourse | Buhmann, Alexander; Paßmann, Johannes; Fieseler, Christian | 2019-6-12 | Journal of B
- 09:32:33 crossref q "Pettit On the People's Terms republican theory and model of democracy" -> 200, top: On the People's Terms | Pettit, Philip | 2012-12-6 |  | v() pp | monograph | 10.1017/cbo9781139017428
- 09:32:35 crossref q "Bartha By Parallel Reasoning the construction and evaluation of analogical arguments" -> 200, top: Analogical Arguments | Bartha, Paul F. A. | 2010-2-17 | By Parallel Reasoning | v() pp1-34 | book-chapter | 10.1093/acprof:oso/9780195325539.003.0001
- 09:32:37 crossref q "Scherer Neesham organized immaturity Business Ethics Quarterly digital technologies" -> 200, top: Guest Editors’ Introduction: New Challenges to the Enlightenment: How Twenty-First-Century Sociotechnological Systems Facilitate Organized Immaturity and How to Counteract It | Scherer, Andreas Georg; Neesham, Cristina; 
- 09:32:39 crossref q "contestability algorithmic decisions business ethics Journal of Business Ethics explanation right" -> 200, top: Making Decisions in Business Ethics Descriptive Ethical Theories | Crane, Andrew; Matten, Dirk; Glozer, Sarah; Spence, Laura J. | 2019-6-27 | Business Ethics | v() pp | book-chapter | 10.1093/hebz/9780198810070.003.0005
- 09:33:09 crossref doi 10.3389/feduc.2026.1702457 -> 200: The “skills-first” illusion: a critical discourse analysis of Microsoft’s AI skilling initiative | Balán, Laura | 2026-3-31 | Frontiers in Education | v11() pp | journal-article | 10.3389/feduc.2026.1702457
- 09:33:09 crossref doi 10.1080/17439884.2026.2652638 -> 200: Metacognitive AI literacy: going beyond the AI skills gap agenda | Shapiro, Hanne; Souto-Otero, Manuel; Watermeyer, Richard | 2026-4-13 | Learning, Media and Technology | v() pp1-15 | journal-article | 10.1080/17439884.2
- 09:33:10 crossref doi 10.1177/20539517231219958 -> 200: Responsible AI literacy: A stakeholder-first approach | Domínguez Figaredo, Daniel; Stoyanovich, Julia | 2023-7 | Big Data &amp; Society | v10(2) pp | journal-article | 10.1177/20539517231219958
- 09:33:10 crossref doi 10.1145/3322640.3326699 -> 200: Human intervention in automated decision-making | Almada, Marco | 2019-6-17 | Proceedings of the Seventeenth International Conference on Artificial Intelligence and Law | v() pp2-11 | proceedings-article | 10.1145/332264
- 09:33:10 crossref doi 10.1007/s10551-019-04226-4 -> 200: Managing Algorithmic Accountability: Balancing Reputational Concerns, Engagement Strategies, and the Potential of Rational Discourse | Buhmann, Alexander; Paßmann, Johannes; Fieseler, Christian | 2019-6-12 | Journal of B
- 09:33:10 crossref doi 10.1017/cbo9781139017428 -> 200: On the People's Terms | Pettit, Philip | 2012-12-6 |  | v() pp | monograph | 10.1017/cbo9781139017428
- 09:33:11 crossref doi 10.1093/acprof:oso/9780195325539.001.0001 -> 200: By Parallel Reasoning | Bartha, Paul | 2010-2-17 |  | v() pp | monograph | 10.1093/acprof:oso/9780195325539.001.0001
- 09:33:18 crossref q "Push and Pushback in Contesting AI: Demands for and Resistance to Accountability" -> 200, top: Push and Pushback in Contesting AI: Demands for and Resistance to Accountability | Pi, Yulu; Lichner, Lucas; Lee, Jae Woo; Xiao, Sijia | 2026-6-25 | Proceedings of the 2026 ACM Conference on Fairness, Accountability, and
- 09:33:20 crossref q "Lyons Velloso Miller Conceptualising contestability perspectives on contesting algorithmic decisions" -> 200, top: Conceptualising Contestability | Lyons, Henrietta; Velloso, Eduardo; Miller, Tim | 2021-4-13 | Proceedings of the ACM on Human-Computer Interaction | v5(CSCW1) pp1-25 | journal-article | 10.1145/3449180
- 09:33:23 crossref q "Gädeke Does a Mugger Dominate episodic power structural domination" -> 200, top: Does a Mugger Dominate? Episodic Power and the Structural Dimension of Domination | Gädeke, Dorothea | 2019-9-10 | Journal of Political Philosophy | v28(2) pp199-221 | journal-article | 10.1111/jopp.12202
- 09:33:23 openalex doi 10.3389/feduc.2026.1702457 | OA=True gold | The “skills-first” illusion: a critical discourse analysis of Microsoft’s AI ski | cites=0
- 09:33:23 openalex doi 10.1080/17439884.2026.2652638 | OA=True hybrid | Metacognitive AI literacy: going beyond the AI skills gap agenda | cites=17
- 09:33:24 openalex doi 10.1177/20539517231219958 | OA=True gold | Responsible AI literacy: A stakeholder-first approach | cites=117
- 09:33:24 openalex doi 10.1145/3322640.3326699 | OA=False closed | Human intervention in automated decision-making: Toward the construction of cont | cites=198
- 09:33:24 openalex doi 10.1007/s10551-019-04226-4 | OA=True green | Managing Algorithmic Accountability: Balancing Reputational Concerns, Engagement | cites=213
- 09:33:35 crossref doi 10.1007/s00146-022-01400-7 -> 200: Machine learning and power relations | Maas, Jonne | 2022-2-25 | AI &amp; SOCIETY | v38(4) pp1493-1500 | journal-article | 10.1007/s00146-022-01400-7
- 09:33:36 crossref doi 10.1007/s13347-023-00618-7 -> 200: Digital Domination and the Promise of Radical Republicanism | Hoeksema, Bernd | 2023-3 | Philosophy &amp; Technology | v36(1) pp | journal-article | 10.1007/s13347-023-00618-7
- 09:33:36 crossref doi 10.1609/aies.v7i2.31902 -> 200: Making Sense of Digital Domination | Maas, Jonne | 2025-1-22 | Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society | v7(2) pp32-34 | journal-article | 10.1609/aies.v7i2.31902
- 09:33:36 openalex doi 10.1007/s00146-022-01400-7 | OA=True hybrid | Machine learning and power relations | cites=64
- 09:33:37 openalex doi 10.1007/s13347-023-00618-7 | OA=True hybrid | Digital Domination and the Promise of Radical Republicanism | cites=21
- 09:33:37 openalex doi 10.1145/3805689.3812323 | OA=True hybrid | Push and Pushback in Contesting AI: Demands for and Resistance to Accountability | cites=5
- 09:33:44 crossref doi 10.7551/mitpress/14962.003.0004 -> 200: Automatic Authorities: Power and AI | Lazar, Seth | 2024-12-17 | Collaborative Intelligence | v() pp37-60 | book-chapter | 10.7551/mitpress/14962.003.0004
- 09:33:45 crossref doi 10.1093/9780198945215.003.0087 -> 200: Digital Domination | Hamilton, Matthew David | 2025-3-20 | Oxford Intersections: AI in Society | v() pp | book-section | 10.1093/9780198945215.003.0087
- 15:0x [RS] dedupe grep for Nama (both carded), Martin, Scherer, Kim/Routledge, Gädeke, Bartha SEP, Alfrink, Lyons, Almada (uncarded), Pettit 2012 (bib only), Bartha 2010 (absent)
- 15:0x [RS] crossref: Almada 2019; Buhmann/Paßmann/Fieseler; Pettit On the People's Terms; Bartha By Parallel Reasoning; Scherer/Neesham organized immaturity (carded); "contestability ... Journal of Business Ethics" (only Kim & Routledge, carded) -> kept 4
- 15:0x [RS-novelty] Consensus q "AI literacy compared to the history of mass literacy campaigns: lessons and design errors for AI education" (page_size 30) -> 30 hits, all 30 titles read: AI-literacy reviews/frameworks; closest: Kalantzis & Cope 2024 (carded), Lund & Teel 2026 (carded); none tests AI distribution against literacy history error by error
- 15:0x [RS-novelty] Scholar Gateway semanticSearch (same question, natural language) -> ACCESS_DENIED (connector not available); not retried
- 15:0x [RS-novelty] Consensus q "corporate AI literacy initiatives critique power accountability affected persons recourse rather than skills" (page_size 20) -> 20 hits read; new closest: Balán 2026 (Microsoft skilling CDA), Shapiro et al. 2026, Domínguez Figaredo & Stoyanovich 2023, Pi et al. 2026; carded: Oleart & Flores Moleón 2026 -> kept 4
- 15:0x [RS-novelty] Consensus q "republican non-domination artificial intelligence corporations arbitrary power business ethics" (page_size 20) -> 20 hits read; kept Maas 2022, Maas 2025 (reserve), Lazar 2024; carded: Hoeksema 2023, Sparrow 2026, Hamilton 2025
- 15:0x [RS-novelty] provisional verdict for the RS drafter (not a finding): across 70 Consensus records no work was found that tests AI distribution against literacy history error by error, or that sorts programmes by tool/competence/control/record/recourse for the affected person; nearest are critiques of skills-first framing (Balán 2026; Oleart & Flores Moleón 2026; Lund & Teel 2026) and stakeholder-first literacy (Domínguez Figaredo & Stoyanovich 2023). Balán 2026 must be read before any novelty claim. RS_NOVELTY_SEARCH.md is the RS drafter's file (outside RUN/scout/), not written here
- 09:34:41 [RH] archive.org advancedsearch q=title:("school in the bush") -> see SOURCES.tsv
- 09:34:41 [RH] archive.org advancedsearch q=title:(slavery) AND creator:(phule) AND date:[1985-01-01 TO 2000-12-31] -> see SOURCES.tsv
- 09:34:42 [RH] archive.org advancedsearch q=title:("collected works of mahatma jotirao phule") -> see SOURCES.tsv
- 09:34:43 [RH] archive.org advancedsearch q=title:("bibliotheca hispana nova") -> see SOURCES.tsv
- 09:34:44 [RH] archive.org advancedsearch q=title:("congressional globe") AND date:1866 -> see SOURCES.tsv
- 09:34:44 [RH] archive.org advancedsearch q=title:(декреты советской власти) -> see SOURCES.tsv
- 09:34:45 [RH] archive.org advancedsearch q=title:("my duties") AND creator:(murdoch) -> see SOURCES.tsv
- 09:34:53 [RH] archive.org advancedsearch q=identifier:dekretysovetskojvlasti* AND title:("Т. 7") -> see SOURCES.tsv
- 09:34:54 [RH] archive.org advancedsearch q=title:(декреты советской власти) AND title:(1919) -> see SOURCES.tsv
- 09:34:55 [RH] archive.org advancedsearch q=identifier:sim_united-states-congress-congressional-globe_1866-01* -> see SOURCES.tsv
- 09:34:56 [RH] archive.org advancedsearch q=creator:(antonio, nicolas) AND date:[1600-01-01 TO 1700-12-31] -> see SOURCES.tsv
- 09:34:57 [RH] archive.org advancedsearch q=title:(gynaeceum) -> see SOURCES.tsv
- 09:35:53 [RH] loc.gov search json 'congressional globe 39th congress 1st session part 1' -> see rows; memory.loc.gov ampage llcg070 -> 404 (legacy URLs retired)
- 09:37:03 [RH] openlibrary search.json title=the+school+in+the+bush&author=murray -> see rows
- 09:37:07 [RH] openlibrary search.json title=my+duties&author=murdoch -> see rows
- 09:37:09 [RH] openlibrary search.json title=slavery&author=phule -> see rows
- 09:37:09 [RH] catalog.hathitrust.org search -> Cloudflare challenge (not circumvented); HathiTrust not used
- 09:37:16 [RH] archive.org metadata schoolinbushcrit0000murr -> fetched
- 09:37:23 [RH] archive.org metadata in.ernet.dli.2015.503568 -> fetched
- 09:37:25 [RH] archive.org metadata PARI.collected-works-of-mahatma-jotirao-phule -> fetched
- 09:37:29 [RH] archive.org metadata bub_gb_IVTTeNL0ra4C -> fetched
- 09:37:36 [RH] archive.org metadata bub_gb_M7w0ZXAUj7cC -> fetched
- 09:37:44 crossref q "Gluschenko literacy Soviet Union 1919 decree history" -> 200, top: 5. The Soviet Union |  | 1945-12-31 | Poland and Russia 1919-1945 | v() pp49-59 | book-chapter | 10.7312/shot92346-006
- 09:37:46 crossref q "Kallaway 2022 missionary education Africa Victor Murray school in the bush" -> 200, top: The Missionary Societies | Murray, A. Victor | 2019-6-4 | The School in the Bush | v() pp247-269 | book-chapter | 10.4324/9780429202988-12
- 09:37:49 crossref q "Castillo Gómez women writing early modern Spain Nicolás Antonio Gynaeceum 2024" -> 200, top: 2. Constanza de Castilla and the Gynaeceum of Compassion |  | 1995-12-31 | Writing Women in Late Medieval and Early Modern Spain | v() pp41-67 | book-chapter | 10.9783/9781512808179-006
- 09:37:50 crossref q "Branch 2015 literacy test suffrage Reconstruction Boutwell" -> 200, top: "A Mockery in the Name of a Barrier":  Literacy Test Debates in the Reconstruction Era Congress, 1864-1869 | Branch, Kirk | 2015-7-1 | Literacy in Composition Studies | v3(2) pp44-65 | journal-article | 10.21623/1.3.2.4
- 15:1x [RH] dedupe: hansard1807parochial, phule1873slavery, bhola1984campaigning carded; Branch 2015, Castillo Gómez & Martínez 2024, Gluschenko 2015, Kallaway 2022 NOT carded and not in references.bib although DRAFT_v6 cites them
- 15:1x [RH] websearch "Декрет СНК 26 декабря 1919 О ликвидации безграмотности ... от 8 до 50 лет" -> 10 hits; prlib.ru -> browser "Security Check" (not circumvented); opened ru.wikisource transcription -> kept
- 15:1x [RH] websearch "loc.gov Congressional Globe 39th Congress 1st Session January 1866 page 310 Boutwell" -> 17 hits; Cornell record -> 405; websearch "digital.library.unt.edu Congressional Globe Thirty-Ninth Congress First Session Part 1" -> 16 hits; opened UNT metadc30867 record -> kept; page m1/320 -> "Validating your request" (stopped)
- 15:1x [RH] crossref: Gluschenko (0 relevant), Kallaway/Murray (Routledge reissue of Murray; Kallaway 2020 chapter), Castillo Gómez & Martínez 2024 (found), Branch 2015 (found)

## Summary (scout, 4 Dec 2026)

Rows written to SOURCES.tsv per facet and pick are tallied in the reply to the lead. Blocked or bot-walled this run (not circumvented):
rechtspraak.nl (403 / "Request Rejected"), EUR-Lex HTML (empty), robodebt.royalcommission.gov.au (timeout), pib.gov.in and
pmindia.gov.in (403), mastercard.com regional newsroom (403), japaneselawtranslation.go.jp (redirect), prlib.ru (browser check),
catalog.hathitrust.org (Cloudflare), UNT page view (validation), Cornell digital collections (405), un.org AI advisory body (403),
Scholar Gateway (ACCESS_DENIED), OpenAlex search (429; DOI lookups worked). No full text kept: one Nigeria PDF was fetched whole
to read its front matter and deleted at once; PDFs fetched by WebFetch sit only in the session's tool-results cache.
