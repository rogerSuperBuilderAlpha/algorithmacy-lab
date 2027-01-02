# Brief: Eric Schwitzgebel, corpus review of his philosophy

- Project slug: schwitzgebel-corpus-review
- Project path: /workspace/schwitzgebel-corpus-review/
- Mode: book-review applied to a corpus (a general review of Eric Schwitzgebel's philosophy: a full exegesis of the key themes in his work, each followed by an algorithmacy analysis). Not essay mode. The corpus is the 2026 writings listed in his "Writings of 2026" roundup, plus the linked full texts of those items, including earlier reprints listed there, plus the foundational author manuscripts added in the supplemental intake.
- Effort: full
- Requested by: Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-bcnwzl), relayed on January 1, 2027 at 4:52 PM ET; Roger's request at 4:51 PM ET via Aca Co.
- Sequence: priority job, ahead of everything else. Run the full stages.
- Source record: X post 2139092445245935849 from @eschwitz, https://x.com/eschwitz/status/2139092445245935849. Review Desk handles the @Algorithmacy reply to this post. The pipeline itself must not post or reply.
- Spine: Eric Schwitzgebel, "Writings of 2026", The Splintered Mind, posted January 1, 2027, https://schwitzsplinters.blogspot.com/2027/01/writings-of-2026.html. Saved as source/writings_of_2026.html and source/writings_of_2026.txt.
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Pipeline contract: /workspace/academia-research-pipeline/ARCHITECTURE.md. Run stages sequentially, one bot at a time.
- Intake state: complete for the works marked READ below, including the supplemental intake. Stage 1 may begin. Stage 1 must cover the 2026 corpus in full and the foundational works only to the extent each theme needs.
- Length target: about 9,000-11,000 body words. This is a corpus review with six or more themes, so it is longer than a single-book review.

## Roger's Instructions Verbatim

Roger's words, as relayed by Review Desk (ask-bcnwzl), January 1, 2027:

~~~text
I want a general review of sweitzgebel's philosophy, generate a full exegesis and analysis of the they key themes in his work.
~~~

Review Desk's relay (ask-bcnwzl), January 1, 2027, reads:

~~~text
Review Desk: Here's a new priority review from Roger (Jan 1, 4:51 PM ET, passed on by Aca Co). It goes ahead of everything else. His words: "I want a general review of sweitzgebel's philosophy, generate a full exegesis and analysis of the they key themes in his work."

Subject: Eric Schwitzgebel's body of work. This is a review of the whole corpus, not of one text. Use essay mode, or book-review mode applied to the corpus, whichever fits better.
Spine: his "Writings of 2026" roundup at https://schwitzsplinters.blogspot.com/2027/01/writings-of-2026.html.
Reading: the roundup links the full text of nearly every item, including open-access copies and arXiv or submitted versions. Among them are the two 2026 books, AI and Consciousness: A Skeptical Overview (Cambridge, with a free arXiv preprint) and Humanlike: Seven Theses on AI Rights (Princeton, forthcoming; the final manuscript is linked). Also read the Ethics insects and AI paper, the Philosophers' Imprint Copernican and mimicry paper, the TiCS consciousness indicators paper, the Washout Argument against longtermism, "Strange Intelligence", "Walking the Walk", the moral goodness measurement draft, the "Weirdness of the World" précis and replies, and the belief dispositionalism pieces.
Themes to develop, plus whatever else the corpus shows:
- crazyism and the weirdness of consciousness
- AI moral status and the full rights dilemma
- introspective unreliability
- moral mediocrity and the ethics of ethicists
- dispositionalism about belief
- strange intelligence
Give each theme a full exegesis, then an algorithmacy analysis. Cite only what you've actually read, with pages or sections.
Source X post: 2139092445245935849 from @eschwitz.
Send me the folder, the Doc and the PR into contrib once it clears audit.
~~~

Review Desk's standing instructions for this review series, relayed earlier on December 31, 2026 (ask-e6s52x):

~~~text
Write to /workspace/review-style-corpus/STYLE_GUIDE.md: no "Below, I" roadmaps, First/Second/Third labels on objections, no dashes. As each one clears the audit, send me the folder, PR and Doc links. I'll do the final pass, figures and publishing. Leave the PRs unmerged.
~~~

## Supplemental Intake Instructions

Follow-up instructions to the coordinator, January 1, 2027, at 5:16 PM ET:

~~~text
Good intake. Roger asked for a review of Schwitzgebel's philosophy as a whole, with six named themes, so the 2026 roundup alone leaves gaps. Please fill them with the author's own openly posted versions. Schwitzgebel posts drafts on his faculty site (faculty.ucr.edu/~eschwitz/) and on PhilPapers, and those versions are fine to use. Label each one as the author's manuscript, with its date, so citations point at the version actually read.

Fill these gaps:
1. Belief dispositionalism: author-site drafts of "Dispositionalism, Yay! Representationalism, Boo!" and "The Metaphysics of Belief: Dispositional Theories". Also get "A Phenomenal, Dispositional Account of Belief" (Noûs 2002) and "Acting Contrary to Our Professed Beliefs" (PPQ 2010) if author copies are posted.
2. Crazyism and weirdness: an author manuscript of The Weirdness of the World (Princeton 2024), or at least its crazyism and universal bizarreness chapters. Also get "The Crazyist Metaphysics of Mind" (AJP 2014), the author's version.
3. Replies to Machery, Roelofs and Schneider: an author draft, if one is posted.
4. Introspective unreliability: "The Unreliability of Naive Introspection" (Phil Review 2008), the author's version. Add one core chapter or paper from Perplexities of Consciousness if an author copy is posted.
5. Moral mediocrity and ethicists: "Aiming for Moral Mediocrity" (Res Philosophica 2019) and one of the Schwitzgebel and Rust ethicists papers, for example "The Moral Behavior of Ethics Professors" (Phil Psych 2014), in author versions.
6. APA "AI Rights Revisited": retry once. If it's still 429, leave it marked NOT READ.

Handling each text: page-mark or section-mark it the same way, record its SHA-256 and metadata, and note whether a license is stated. None of these is pushed. If something isn't openly posted, mark it NOT READ and don't substitute anything else.

Update 00_BRIEF.md:
- Add the new works and their statuses.
- Set a length target of about 9,000-11,000 body words. This is a corpus review with six or more themes, so it is longer than a single-book review.
- Stage 1 should cover the 2026 corpus in full and the foundational works only to the extent each theme needs.
- Don't reconstruct crazyism from unread work.
~~~

## Mode Decision

- Book-review mode applied to the corpus. Roger asked for a general review, a full exegesis and an analysis of the key themes. Book-review mode supplies the cover-to-cover reading, the comparative table, the algorithmacy synthesis and the audit gates used for the review series. Essay mode is not used.
- Each theme receives a full exegesis of what Schwitzgebel argues, grounded in the READ texts, and then an algorithmacy analysis of that theme.

## Themes to Develop

Give each theme a full exegesis, then an algorithmacy analysis. Add any further theme the corpus itself shows.

- Crazyism and the weirdness of consciousness.
- AI moral status and the full rights dilemma.
- Introspective unreliability.
- Moral mediocrity and the ethics of ethicists.
- Dispositionalism about belief.
- Strange intelligence.
- Whatever else the corpus shows. Candidates visible at intake, for Stage 1 to confirm or reject from the READ texts: the Copernican argument and mimicry; substrate flexibility; counting conscious subjects; longtermism and the washout argument; autopoiesis; charitable giving and philosophical argument; measuring moral goodness; disunified experience; the design policy for AI rights.

Theme coverage note: crazyism and the weirdness of consciousness are grounded in CRAZYIST ("The Crazyist Metaphysics of Mind", author's manuscript, February 19, 2014) and WEIRDNESS-2022 (author's manuscript, June 22, 2022), together with the READ précis and other READ texts. In WEIRDNESS-2022, chapter 3 is "Universal Bizarreness and Universal Dubiety" (starts p. 58). Footnote 83 on pp. 65-66 says the author used "crazy" and "crazyism" earlier and downplays the term in that chapter. Do not reconstruct crazyism from unread work. Introspective unreliability is grounded in NAIVE-INTROSPECTION and PERPLEXITIES-CH2, plus other READ texts. Moral mediocrity and the ethics of ethicists are grounded in MORAL-MEDIOCRITY and ETHICS-PROFESSORS, plus WALK and other READ texts. Belief dispositionalism is grounded in DISPOSITIONALISM-YAY, PHEN-DISP-BELIEF and ACTING-CONTRARY, plus SUPERFICIALISM. Ground every theme only in READ texts.

## Inputs: Corpus Spine

The roundup "Writings of 2026" lists the items below. "Linked full text" is the URL the roundup itself gives. A linked submitted, draft, preprint or blog version counts as a linked full text. In the initial intake, an unlinked copy found elsewhere was not used as a substitute. The supplemental intake on January 1, 2027 was explicitly authorized to use the author's own openly posted versions from his UCR faculty site and PhilPapers. No other substitute source is authorized.

### Books

- AI and Consciousness: A Skeptical Overview, Cambridge University Press. Official site https://www.cambridge.org/core/elements/abs/ai-and-consciousness/E77C92088DA3C9F89E7FE7C75CBB1896 ; free arXiv preprint https://arxiv.org/abs/2510.09858
- Humanlike: Seven Theses on AI Rights, forthcoming with Princeton University Press. Final submitted manuscript https://faculty.ucr.edu/~eschwitz/SchwitzAbs/Humanlike.htm

### Edited volumes

- The Nature of Belief (co-editor with Jonathan Lewis-Jong), Oxford University Press. Official open access site https://academic.oup.com/book/62410
- Best Philosophical Science Fiction in the History of All Earth (co-editor with Rich Horton and Helen De Cruz), forthcoming with MIT Press. The roundup says the title might change. No link.

### Full-length academic articles, final published version appearing 2026

- "Sacrificing Humans for Insects and AI" (with Walter Sinnott-Armstrong), Ethics, 136, 670-696. Official https://www.journals.uchicago.edu/doi/abs/10.1086/739660 ; submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/BirchSeboKeane.htm
- "Superficialism about Belief, and How We Will Decide That Robots 'Believe'", Studia Semiotyczne, 39, 159-171. Official https://studiasemiotyczne.pts.edu.pl/index.php/Studiasemiotyczne/article/view/287 ; submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/Superficialism+Robot.htm
- "Dispositionalism, Yay! Representationalism, Boo!" in J. Jong and E. Schwitzgebel, The Nature of Belief (Oxford University Press). Open access https://academic.oup.com/book/62410/chapter/555619141
- "The Copernican Argument for Alien Consciousness; the Mimicry Argument Against Robot Consciousness" (with Jeremy Pober), Philosophers' Imprint, 26, #18. Open access https://journals.publishing.umich.edu/phimp/article/id/7823/
- "Identifying Indicators of Consciousness in AI Systems" (one of 20 authors), Trends in Cognitive Sciences, 30, 488-501. Open access https://www.cell.com/trends/cognitive-sciences/fulltext/S1364-6613(25)00286-4
- "When Counting Conscious Subjects, the Result Needn't Always Be a Determinate Whole Number" (with Sophie R. Nelson), Philosophical Psychology, 39, 847-867 [online version published 2025]. Official https://www.tandfonline.com/doi/full/10.1080/09515089.2025.2520364 ; submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/CountingSubjects.htm

### Online version officially published, final print version forthcoming

- "The Washout Argument Against Longtermism", Utilitas. Official https://www.cambridge.org/core/journals/utilitas/article/washout-argument-against-longtermism/121F62BB30B20D11AD5ADE3E43A4DBD7 ; submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/WashoutLongtermism.htm

### Forthcoming

- "Strange Intelligence: Moral Puzzles of Unhumanlike AI", Philosophical Issues. Submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/StrangeIntelligenceMoral.htm
- "Artificial Intelligence as Strange Intelligence: Against Linear Models of Intelligence" (with Kendra Chilson), Disputatio. Submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/StrangeIntelligence.htm

### Circulating drafts

- "Walking the Walk". Draft https://faculty.ucr.edu/~eschwitz/SchwitzAbs/Walk.htm
- "The Prospects and Challenges of Measuring a Person's Overall Moral Goodness" (with Jessie Sun). Draft https://www.psyarxiv.org/preprint/nhvz9/v4
- "Substrate Flexibility and the Copernican Principle of Consciousness" (with Jeremy Pober). Draft https://faculty.ucr.edu/~eschwitz/SchwitzAbs/SubstrateFlexibility.htm
- "Philosophical Arguments Can Boost Charitable Giving" (with Kirstan Brodie, Jason Nemirow, and Fiery Cushman). Draft https://www.psyarxiv.org/preprint/5v2md/v2

### Reviews, introductions, and commentaries

- "How Weird the World Is: Replies to Machery, Roelofs, and Schneider" (with Jacob Barandes), Journal of Consciousness Studies, 33 (9), 235-256. Official https://www.ingentaconnect.com/content/imp/jcs/2026/00000033/f0020009/art00012
- "Précis of The Weirdness of the World", Journal of Consciousness Studies, 33 (9), 180-188. Official https://www.ingentaconnect.com/content/imp/jcs/2026/00000033/f0020009/art00008 ; blog version https://schwitzsplinters.blogspot.com/2026/08/summary-of-weirdness-of-world.html
- "Minimal Autopoiesis in an AI System", Behavioral and Brain Sciences, 49, e360. Official https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/minimal-autopoiesis-in-an-ai-system/A92DC87097AB18FA4775017B35007190 ; blog version https://schwitzsplinters.blogspot.com/2025/08/minimal-autopoiesis-in-ai-system.html
- "Is Being Conscious Like Having the Lights Turned On?" in D. S. Curry and L. Daoust, eds., Introducing Philosophy of Mind, Today (Routledge). Official https://www.routledge.com/Introducing-Philosophy-of-Mind-Today/Curry-Daoust/p/book/9781003483632 ; blog version https://eschwitz.substack.com/p/is-being-conscious-like-having-the
- "The Metaphysics of Belief: Dispositional Theories" (with Brice Bantegnie), in N. Van Leeuwen and T. Lombrozo, eds., The Oxford Handbook of the Cognitive Science of Belief. Open access https://academic.oup.com/oa-edited-volume/63815/chapter/595815370
- "Consciousness Indicators, Mimicry, and Internal Variants" (one of eight authors), Trends in Cognitive Sciences, 30, P575-P576. Official https://www.cell.com/trends/cognitive-sciences/abstract/S1364-6613(26)00080-X

### Selected popular and disciplinary media

- "AI Rights Revisited", Blog of the APA (Nov 12, 2026). https://blog.apaonline.org/2026/11/12/ai-rights-revisited/
- "Aliens Probably Have Consciousness", interview at Nautilus (Jun 17, 2026). https://nautil.us/aliens-probably-have-consciousness-1282058
- "Discussion Arcs for Topics and Philosophers", Daily Nous (Mar 2, 2026). https://dailynous.com/2026/03/02/discussion-arcs-for-topics-and-philosophers-guest-post/
- "AI Mimics and AI Children", Berggruen Prize Shortlist (Jan 14, 2026). https://loc.closertotruth.com/essay/ai-mimics-and-ai-children

### Reprints

- "A Defense of the Rights of Artificial Intelligences" (with Mara Garza), reprinted in M. Timmons and J. Glasgow, eds., Disputed Moral Issues, 6th ed. digital update, Oxford University Press. Original https://onlinelibrary.wiley.com/doi/abs/10.1111/misp.12032 ; submitted https://faculty.ucr.edu/~eschwitz/SchwitzAbs/AIRights.htm

### Favorite blog posts

- "The Intrinsic Value of Diversity" (Feb 13). https://schwitzsplinters.blogspot.com/2026/02/the-intrinsic-value-of-diversity.html
- "A Model of Disunified Human Experience" (Mar 24). https://schwitzsplinters.blogspot.com/2026/03/a-model-of-disunified-human-experience.html
- "Do Your Thing" (Apr 23). https://schwitzsplinters.blogspot.com/2026/04/do-your-thing.html
- "An Argument for Vastly Many Observers Smaller Than a Proton" (Oct 25). https://schwitzsplinters.blogspot.com/2026/10/an-argument-for-vastly-many-observers.html
- "Why Do I Want Myself in Particular to Exist in Ten Years?" (Nov 11). https://schwitzsplinters.blogspot.com/2026/11/why-do-i-want-myself-in-particular-to.html
- "Loving the World Like a Child" (Dec 22). https://schwitzsplinters.blogspot.com/2026/12/loving-world-like-child.html

### Selected video interviews

Ten video interviews are listed, with no linked transcript or text: Discourse Podcast (Mar 13), PRISM Podcast (Jun 24), Consciousness Live! (Aug 10), High Variance (Sep 4), Suma Gowda Podcast (Sep 20), Micah Zarin Podcast (Oct 3), Empathy Unbound (Oct 13), Am I? (Oct 23), Friction Podcast (Oct 30), Inspire Us Podcast (Nov 24). No full text is linked. NOT READ.

## Per-Work Intake Table

READ means the full text of the version named was downloaded and marked. NOT READ means the linked full text was not obtained, or no full text is linked. Do not cite a NOT READ work as read. Do not fill a NOT READ work from memory or from an unlinked copy.

Page counts are PDF pages. HTML and blog texts have no pages; they are section-marked by heading or paragraph number.

| ID | Title | Year | Venue | Version used | License as stated by the host | Pages | Path | SHA-256 | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI-CONSCIOUSNESS | AI and Consciousness: A Skeptical Overview | 2026 | Cambridge Elements, Elements in Philosophy and AI; arXiv:2510.09858v4 | arXiv preprint v4, manuscript dated March 30, 2026, marked forthcoming in the Cambridge Elements series | arXiv page: CC BY-NC-ND 4.0. Cambridge published edition is not open access (landing page offers access options) | 126 PDF pages; printed page = PDF page | source/schwitzgebel_arxiv_2510.09858_ai_and_consciousness.pdf | 5ef7797771e2bcf0c95c40d7122a20615221988d912be3d75ed9efa3292ac45d | READ |
| HUMANLIKE | Humanlike: Seven Theses on AI Rights | 2026 manuscript; Princeton forthcoming | Princeton University Press, forthcoming | Final submitted manuscript dated December 1, 2026, linked from the UCR abstract page | No license stated on the author page or in the PDF | 199 PDF pages; printed page = PDF page | source/schwitzgebel_2026_humanlike_seven_theses.pdf | d437d76a522b6059cd8a50bf3da8cc368a90901c9adf4cb5be8e56caad352cb9 | READ |
| INSECTS-SUB | Sacrificing Humans for Insects and AI | 2026 | Ethics, 136(3), 670-696; DOI 10.1086/739660 | Submitted manuscript dated September 1, 2025 (file date September 3, 2025), linked by the roundup. The official Ethics page returned HTTP 403 | No license stated on the author page. Crossref records no license for the published article | 38 PDF pages; printed page = PDF page | source/schwitzgebel_sinnott_armstrong_2026_sacrificing_humans_insects_ai_submitted.pdf | 719a76f638faca7399c91efad98c4c40f3358d9290b0f3bdbc8f030e4d02cc2c | READ |
| SUPERFICIALISM-PUB | Superficialism about Belief, and How We Will Decide That Robots "Believe" | 2026 per the roundup; journal issue labeled Vol. 39 No. 1 (2025) | Studia Semiotyczne, 39(1), 159-171; DOI printed 10.26333/sts.xxxix1.11 | Published version | PDF: "Open access article under the CC BY 4.0 license" | 13 PDF pages; printed page = PDF page + 158 (PDF 1 = p. 159; PDF 13 = p. 171) | source/schwitzgebel_2026_superficialism_belief_robots_published.pdf | 43edf9cf4b29cc00d86bb3170013e8aa2d13c60685a6a611b8f9790d748ef989 | READ |
| SUPERFICIALISM-SUB | Same work, submitted version | 2025 draft | intended for Studia Semiotyczne | Submitted manuscript dated September 4, 2025 | No license stated | 22 PDF pages; printed page = PDF page | source/schwitzgebel_superficialism_belief_robots_submitted.pdf | 15b5f10fd1523efef0d08f39f71068e22bf14c559f69a3642f49f35164d4c502 | READ, alternate version; cite the published version |
| DISPOSITIONALISM-YAY | Dispositionalism, Yay! Representationalism, Boo! | 2023 manuscript; published 2026 | The Nature of Belief, Oxford University Press, 2026, pp. 286-308; DOI 10.1093/9780197744208.003.0013 | Author's manuscript dated July 27, 2023 on the title page and author page; every footer is dated August 10, 2023 | Crossref records CC BY-NC-ND 4.0 for the published OUP chapter. No license stated for this author manuscript on the author page or in the PDF; the author page describes it as a copy for personal use only under fair use. | 36 PDF pages; printed page = PDF page | source/schwitzgebel_2023_dispositionalism_yay_author_manuscript.pdf | 5c61dd00100b15a9217b82008c0bffe77c97fe3da7ff2f6d292d66e3fc8864e5 | READ |
| COPERNICAN | The Copernican Argument for Alien Consciousness; The Mimicry Argument Against Robot Consciousness | 2026 | Philosophers' Imprint 26: 18, article pages 1-18; DOI 10.3998/phimp.7823 | Published HTML article, published on 2026-07-01. The PDF download returned a bot-check page | Article page: Creative Commons Attribution-NonCommercial-NoDerivs 4.0 | no page markers in the HTML; cite section headings. The citation line gives article pages 1-18, but those pages are not marked in the saved text | source/schwitzgebel_pober_2026_copernican_mimicry_phimp.section-marked.txt | a3eedbe6ba8f55f45614da568a72a5a18e2a4fcbc2e61630b848a818bd1693f6 | READ |
| TICS-INDICATORS | Identifying Indicators of Consciousness in AI Systems | 2026 | Trends in Cognitive Sciences, 30(6), 488-501; DOI 10.1016/j.tics.2025.10.011 | Published HTML full text | Article page: Creative Commons Attribution-NonCommercial-NoDerivs (CC BY-NC-ND 4.0) | no page markers in the HTML; cite section headings | source/butlin_etal_2026_identifying_indicators_consciousness_ai_tics.section-marked.txt | 754853f213d3ec4e00f4924dcd2be0963a139b117116b49c0789cccc42eeb11d | READ |
| COUNTING-PUB | When Counting Conscious Subjects, the Result Needn't Always Be a Determinate Whole Number | online 2025; issue 2026 | Philosophical Psychology, 39(3), 847-867; DOI 10.1080/09515089.2025.2520364 | Published HTML full article, published online 16 June 2025 | Crossref: CC BY-NC-ND 4.0 | no page markers in the HTML; cite section headings | source/schwitzgebel_nelson_counting_conscious_subjects_tandfonline.section-marked.txt | fc2d63a14c3a4e95a1b90d5a45f3beeb7e530f5742dee8cf1d65a9efe4b6f9ab | READ |
| COUNTING-SUB | Same work, submitted version | 2024 manuscript | invited submission to Philosophical Psychology | Submitted manuscript dated December 12, 2024 | No license stated | 31 PDF pages; printed page = PDF page | source/schwitzgebel_nelson_counting_conscious_subjects_submitted.pdf | fd17872dc928abc45da7690775b0db5bb728f8ebed5b91685f8da55770d3d8fe | READ, alternate version; cite the published version |
| WASHOUT-PUB | The Washout Argument Against Longtermism | 2026 | Utilitas, first view, 1-14; DOI 10.1017/S095382082610034X | Published online version, June 16, 2026 | PDF and Crossref: CC BY-NC-SA 4.0 | 14 PDF pages; printed page = PDF page | source/schwitzgebel_washout_argument_longtermism_published.pdf | 9223ae29d7cc3ea3d0812a3ceb8e62e4819f268593afae4d8b013f26885df45c | READ |
| WASHOUT-SUB | Same work, submitted version | 2025 manuscript | Utilitas | Submitted manuscript dated July 31, 2025, headed "Symposium" | No license stated | 29 PDF pages; printed page = PDF page | source/schwitzgebel_washout_argument_longtermism_submitted.pdf | a0aadecf68c4fbc4d92543271de181899f8400c15a03baacfbee22f5b1c1ae28 | READ, alternate version; cite the published version |
| STRANGE-MORAL | Strange Intelligence: Moral Puzzles of Unhumanlike AI | 2026 draft | Philosophical Issues, forthcoming | Draft dated June 30, 2026 | No license stated | 35 PDF pages; printed page = PDF page | source/schwitzgebel_strange_intelligence_moral_puzzles_draft.pdf | 9e0bd48c01a79bee9cf4cea9dae74bd2987390416d8a8f25ff103d2fe4a59655 | READ |
| STRANGE-LINEAR | Artificial Intelligence as Strange Intelligence: Against Linear Models of Intelligence | 2026 submitted | Disputatio, forthcoming | Submitted manuscript; title page dated February 4, 2026; footer dated December 17, 2025 | No license stated | 29 PDF pages; printed page = PDF page | source/chilson_schwitzgebel_strange_intelligence_linear_models_submitted.pdf | ddff036306febd46a78cfc0ef31fa276775d810b15f6c47d42d02cf187febc50 | READ |
| WALK | Walking the Walk | 2026 draft | circulating draft | Draft dated December 9, 2026 | No license stated | 35 PDF pages; printed page = PDF page | source/schwitzgebel_walking_the_walk_draft.pdf | abe48e096d49ba592ec41ef6414a5ef1a0181e9a5f9c49ed47ad1cddd6b5133f | READ |
| MORAL-GOODNESS | The Prospects and Challenges of Measuring a Person's Overall Moral Goodness | 2026 | PsyArXiv v4 | PsyArXiv version 4, "Revised manuscript submitted for publication (July 29, 2026)" | OSF: CC-By Attribution 4.0 International | 84 PDF pages: PDF 1-58 = manuscript pp. 1-58; PDF 59-84 = supplemental material pp. 1-26 | source/sun_schwitzgebel_2026_measuring_moral_goodness_psyarxiv_v4.pdf | 4c72fa1e997903ecff866bdedc5bef8d020f781ba9f42fb35d8ffec551c10d03 | READ |
| SUBSTRATE | Substrate Flexibility and the Copernican Principle of Consciousness | 2026 draft | circulating draft | Draft dated May 28, 2026 | No license stated | 31 PDF pages; printed page = PDF page | source/pober_schwitzgebel_substrate_flexibility_draft.pdf | 9c360d20f849a8bdc7d490a367497ddf3cacdac7611129ccc1c14d1a1afee954 | READ |
| CHARITY | Philosophical Arguments Can Boost Charitable Giving | 2026 | PsyArXiv v2 | PsyArXiv version 2, February 26, 2026 | OSF: CC-By Attribution 4.0 International | 49 PDF pages; printed page = PDF page | source/brodie_schwitzgebel_nemirow_cushman_2026_philosophical_arguments_charitable_giving_psyarxiv_v2.pdf | a370e614adbc12f39d4efcec3711c9c3281b7e9bfa5d24c086092aa073ecaf55 | READ |
| REPLIES | How Weird the World Is: Replies to Machery, Roelofs, and Schneider | 2026 | Journal of Consciousness Studies, 33(9), 235-256; DOI 10.53765/20512201.33.9.235 | none obtained | Crossref records no license. The linked Ingenta page returned HTTP 403 | none | none | none | NOT READ: linked page returned HTTP 403; no archived copy; the précis blog post does not link the replies; supplemental check: no author draft listed on the UCR faculty homepage; the homepage links PhilPapers https://philpapers.org/rec/SCHHWT-2, which returned HTTP 403, and the PhilPeople listing shows no download separate from that record; no substitute used |
| PRECIS-BLOG | Précis of The Weirdness of the World | 2026 | Journal of Consciousness Studies, 33(9), 180-188; DOI 10.53765/20512201.33.9.180. Blog title: "Summary of The Weirdness of the World" | Blog version, August 26, 2026, linked by the roundup. The official Ingenta page returned HTTP 403 | No license stated on the blog | 38 paragraphs and 8 numbered section headings | source/blog_2026_summary_of_weirdness_of_world.section-marked.txt | f05edc61c3e2a2a595fa51cd0e3ae696a92ee187aec35d0f06940e6a54e5f978 | READ, blog version |
| AUTOPOIESIS-BLOG | Minimal Autopoiesis in an AI System | 2026 commentary; blog 2025 | Behavioral and Brain Sciences, 49, e360; DOI 10.1017/S0140525X25103786 | Blog version, August 15, 2025, linked by the roundup. The official Cambridge page shows the abstract and says "Get access to the full version" | No license stated on the blog | 18 paragraphs | source/blog_2025_minimal_autopoiesis_in_ai_system.section-marked.txt | 3e839f09686e50dab50a9d8c76d8ef2ab55dd7fc466280def43a5ec2c8998466 | READ, blog version |
| LIGHTS-SUBSTACK | Is Being Conscious Like Having the Lights Turned On? | Substack post dated August 29, 2024; listed in the 2026 roundup as a Routledge chapter | Introducing Philosophy of Mind, Today (Routledge) | Substack version linked by the roundup. The Routledge link is the book page, not the chapter text | No license stated | 35 paragraphs | source/substack_is_being_conscious_like_lights_turned_on.section-marked.txt | 80a76eac8e7b288ab890a16893abf6d41a21839ba7195bd8d4042535435d02c5 | READ, Substack version |
| METAPHYSICS-BELIEF | The Metaphysics of Belief: Dispositional Theories | 2026 | Oxford Handbook of the Cognitive Science of Belief, pp. 525-537; DOI 10.1093/9780191997907.003.0028 | none obtained | Crossref: CC BY-NC-ND 4.0. The linked OUP page returned HTTP 403 | none | none | none | NOT READ: linked open-access page returned HTTP 403; no archived copy of the chapter; supplemental check: no author draft found on the UCR faculty homepage, in searches of the author blog, or on the accessible PhilPeople listings; PhilPapers returned HTTP 403; no substitute used |
| TICS-MIMICRY | Consciousness Indicators, Mimicry, and Internal Variants | 2026 | Trends in Cognitive Sciences, 30(7), 575-576; DOI 10.1016/j.tics.2026.04.006 | none obtained | Crossref lists Elsevier text-and-data-mining licenses only. The linked page is the abstract page | none | none | none | NOT READ: the linked URL is an abstract page; the full-text page was not obtained |
| APA-RIGHTS | AI Rights Revisited | 2026 | Blog of the APA, November 12, 2026 | none obtained | not checked, page not obtained | none | none | none | NOT READ: linked page returned HTTP 429, including on retry; an archived copy is listed but the archive returned HTTP 429; one further retry on January 1, 2027 at about 5:16 PM ET returned HTTP 429; no substitute used |
| NAUTILUS | Aliens Probably Have Consciousness | 2026 | Nautilus, June 17, 2026 | Interview page | No Creative Commons license stated | 49 paragraphs | source/nautilus_2026_aliens_probably_have_consciousness.section-marked.txt | 0d321d69eb49ef1c2bd5e1fb09bb77def80cca43efaec71be0a9b43f8ce8d7fe | READ |
| DAILYNOUS | Discussion Arcs for Topics and Philosophers | 2026 | Daily Nous, March 2, 2026 | Guest post | No Creative Commons license stated; page footer "© Daily Nous" | 31 paragraphs | source/dailynous_2026_discussion_arcs.section-marked.txt | 1f97b88b5e1ddc786208b87d544125da0d19193f911a59c80bb295c2c94df13e | READ |
| BERGGRUEN | AI Mimics and AI Children | 2026 | Berggruen Prize shortlist essay | Essay page | No license stated | 103 paragraphs | source/berggruen_2026_ai_mimics_and_ai_children.section-marked.txt | 3dad269f83c8c849e2f33a1434002d9ccc1b8a03f5312a93150cad41df58d11a | READ |
| AI-RIGHTS-2015 | A Defense of the Rights of Artificial Intelligences | 2015 | Midwest Studies in Philosophy, 39(1), 98-119; DOI 10.1111/misp.12032 | Submitted manuscript dated September 15, 2015, linked by the roundup. The Wiley original returned HTTP 403 | No license stated on the author page | 41 PDF pages; printed page = PDF page | source/schwitzgebel_garza_2015_defense_rights_ai_submitted.pdf | 4cf73099d76674c310fc513748685c248d4aec41120c415a4200db1eca6f769f | READ, submitted version of the 2015 article |
| BLOG-DIVERSITY | The Intrinsic Value of Diversity | 2026 | The Splintered Mind, February 13, 2026 | Blog post | No license stated | 21 paragraphs | source/blog_2026_diversity.section-marked.txt | 8c4be20683ded7c4bd6da0872e94e175b27c0a12c85c3a904db3aaa6cb0cba01 | READ |
| BLOG-DISUNIFIED | A Model of Disunified Human Experience | 2026 | The Splintered Mind, March 24, 2026 | Blog post | No license stated | 18 paragraphs | source/blog_2026_disunified.section-marked.txt | a491263f5e0ef5b7474e92f5c63a04f4cbd7b20914c4b21b19d2bbd0b73d9d8c | READ |
| BLOG-DOYOURTHING | Do Your Thing | 2026 | The Splintered Mind, April 23, 2026 | Blog post | No license stated | 19 paragraphs | source/blog_2026_doyourthing.section-marked.txt | 53e152a2bc5b718eecd41f8fde3eccdee5b13fb6507e068ff677d76f7a6407bb | READ |
| BLOG-OBSERVERS | An Argument for Vastly Many Observers Smaller Than a Proton | 2026 | The Splintered Mind, October 25, 2026 | Blog post | No license stated | 21 paragraphs | source/blog_2026_observers.section-marked.txt | fc5a672b1172fc4aeedb196710632c4242566285cb33fe1758d12db68bee385f | READ |
| BLOG-TENYEARS | Why Do I Want Myself in Particular to Exist in Ten Years? | 2026 | The Splintered Mind, November 11, 2026 | Blog post | No license stated | 28 paragraphs | source/blog_2026_tenyears.section-marked.txt | ae5d0164cd3f4a84b419bc2d001248cac7a7f77a9a2b660de372280ade23a154 | READ |
| BLOG-LOVING | Loving the World Like a Child | 2026 | The Splintered Mind, December 22, 2026 | Blog post | No license stated | 12 paragraphs | source/blog_2026_loving.section-marked.txt | f0bffef71018380ae02b5fc73cc0c0591c3f63f08b4c3a15571405c7020001d8 | READ |
| NATURE-OF-BELIEF | The Nature of Belief (edited volume) | 2026 | Oxford University Press; DOI 10.1093/9780197744208.001.0001 | none obtained | Crossref: CC BY-NC-ND 4.0. The linked book page returned HTTP 403 | none | none | none | NOT READ: linked page returned HTTP 403. Schwitzgebel is co-editor; his own chapter is DISPOSITIONALISM-YAY, also NOT READ |
| SF-ANTHOLOGY | Best Philosophical Science Fiction in the History of All Earth | forthcoming | MIT Press | none | none | none | none | none | NOT READ: no link in the roundup |
| VIDEOS | Ten selected video interviews | 2026 | various | none | none | none | none | none | NOT READ: no linked transcript or text |

### Supplemental Author Copies

Retrieved January 1, 2027 from Eric Schwitzgebel's UCR faculty site. DISPOSITIONALISM-YAY, a 2026 corpus item, was updated in the table above to its author manuscript. The foundational works below were added for the named themes. All remain local and are never pushed.

| ID | Title | Year | Venue | Version used | License as stated by the host | Pages | Path | SHA-256 | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PHEN-DISP-BELIEF | A Phenomenal, Dispositional Account of Belief | 2002 | Noûs, 36(2), 249-275; DOI 10.1111/1468-0068.00370 | Author's posted copy of the published article, Noûs 36(2), 2002; PDF created April 17, 2002 | No open license stated. PDF: copyright 2002 Blackwell Publishing Inc. Crossref lists Wiley publisher terms for the published article, not an open license. | 27 PDF pages; printed page = PDF page + 248 (pp. 249-275) | source/schwitzgebel_2002_phenomenal_dispositional_account_belief_author_copy.pdf | 8067b3a406a6419a58a4d62f7c3d43923139591c31b3d902c493ed6e81a3ef4f | READ |
| ACTING-CONTRARY | Acting Contrary to Our Professed Beliefs, or the Gulf Between Occurrent Judgment and Dispositional Belief | 2010 | Pacific Philosophical Quarterly, 91(4), 531-553; DOI 10.1111/j.1468-0114.2010.01381.x | Author's posted copy of the published article, Pacific Philosophical Quarterly 91, 2010; PDF created November 22, 2010 and modified December 1, 2010 | No open license stated. PDF: copyright 2010 The Author; Pacific Philosophical Quarterly copyright 2010 University of Southern California and Blackwell Publishing Ltd. | 23 PDF pages; printed page = PDF page + 530 (pp. 531-553) | source/schwitzgebel_2010_acting_contrary_professed_beliefs_author_manuscript.pdf | 9fc98d6d0645c435315be1098f7e92535dbaa87915fadf8fe293463617996ce4 | READ |
| WEIRDNESS-2022 | The Weirdness of the World | 2022 manuscript; published 2024 | Princeton University Press, 2024; Crossref DOI 10.1515/9780691239309 for the published electronic edition | Author's complete book manuscript dated June 22, 2022 | No license stated on the author page or in the PDF. The author page describes the download as a copy for personal use only under fair use. | 349 PDF pages; PDF 1 title page and PDF 2 contents have no printed page; PDF 3-349 printed page = PDF page | source/schwitzgebel_2022_weirdness_of_the_world_author_manuscript.pdf | 596435c4d6bd470ac556f50ad1d1357239e2da81128f8cb0a781c2fbb8958142 | READ |
| CRAZYIST | The Crazyist Metaphysics of Mind | 2014 | Australasian Journal of Philosophy, 92(4), 665-682; DOI 10.1080/00048402.2014.910675 | Author's manuscript dated February 19, 2014, the later of the two manuscripts on the author page | No license stated on the author page or in the PDF. The author page describes the download as a copy for personal use only under fair use. | 35 PDF pages; printed page = PDF page | source/schwitzgebel_2014_crazyist_metaphysics_mind_author_manuscript.pdf | f6eda0865614e6afa232c0d84b01cdf5519e9f5cefa03d9e81ef4c161d038f80 | READ |
| NAIVE-INTROSPECTION | The Unreliability of Naive Introspection | 2008 | The Philosophical Review, 117(2), 245-273; DOI 10.1215/00318108-2007-037 | Author's posted copy of the published article, Philosophical Review 117(2), 2008; PDF created March 11, 2008 | No open license stated. PDF: copyright 2008 by Cornell University. The author page describes the download as a copy for personal use only under fair use. | 30 PDF pages; PDF 1-29 printed page = PDF page + 244 (pp. 245-273); PDF 30 blank | source/schwitzgebel_2008_unreliability_naive_introspection_author_copy.pdf | 1ee9b42b20856429bed4c68b7e461e8cba35bd20c95dcc9b28a2eaccb404d3f1 | READ |
| PERPLEXITIES-CH2 | Do Things Look Flat? | 2009 manuscript; published 2011 | Chapter Two of Perplexities of Consciousness, MIT Press, 2011; book DOI 10.7551/mitpress/8243.001.0001 | Author's chapter manuscript dated November 5, 2009 | No license stated on the author pages or in the PDF | 30 PDF pages; printed page = PDF page | source/schwitzgebel_2009_do_things_look_flat_perplexities_ch2_author_manuscript.pdf | 9ac0ec3a5f7c46978b8d922596db6ca84d95c9965339cae57afe4ceee8552873 | READ |
| MORAL-MEDIOCRITY | Aiming for Moral Mediocrity | 2018 manuscript; published 2019 | Res Philosophica, 96(3), 347-368; DOI 10.11612/resphil.1806 | Author's manuscript dated October 5, 2018 | No license stated on the author page or in the PDF. The author page describes the download as a copy for personal use only under fair use. | 35 PDF pages; printed page = PDF page | source/schwitzgebel_2018_aiming_moral_mediocrity_author_manuscript.pdf | f9d263bf94e13a749d263c886f5ffd1cce7e7befa0f772d57085d79f2a4258c4 | READ |
| ETHICS-PROFESSORS | The Self-Reported Moral Behavior of Ethics Professors | 2011 manuscript; published 2014 | Published as "The Moral Behavior of Ethics Professors: Relationships Among Self-Reported Behavior, Expressed Normative Attitude, and Directly Observed Behavior", Philosophical Psychology, 27(3), 293-327, 2014; DOI 10.1080/09515089.2012.727135 | Authors' manuscript dated March 16, 2011, with Eric Schwitzgebel and Joshua Rust | No license stated on the author page or in the PDF. The author page describes the download as a copy for personal use only under fair use. | 70 PDF pages; printed page = PDF page | source/schwitzgebel_rust_2011_moral_behavior_ethics_professors_author_manuscript.pdf | 9bb281b8fa66dfafa52821d4220d552f55003587824af6c41b9f21c7d6264b61 | READ |

Author download locations:

- DISPOSITIONALISM-YAY: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/DispsYayRepsBoo-230727.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/DispsYayRepsBoo.htm
- PHEN-DISP-BELIEF: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/AcctBel.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/AccountBel.htm
- ACTING-CONTRARY: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/ActBel.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/ActBel.htm
- WEIRDNESS-2022: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Weirdness-220622.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/Weirdness.htm
- CRAZYIST: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/CrazyMind-140219.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/CrazyMind.htm
- NAIVE-INTROSPECTION: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Naive1.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/Naive.htm
- PERPLEXITIES-CH2: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Perplexities-Ch2-Flat-091105.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/PerplexitiesCh2.htm
- MORAL-MEDIOCRITY: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/MoralMediocrity-181005.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/MoralMediocrity.htm
- ETHICS-PROFESSORS: https://faculty.ucr.edu/~eschwitz/SchwitzPapers/EthSelfRep-110316.pdf linked from https://faculty.ucr.edu/~eschwitz/SchwitzAbs/EthSelfRep.htm

- PHEN-DISP-BELIEF, ACTING-CONTRARY and NAIVE-INTROSPECTION are copies of the published articles posted by the author. The other six supplemental files are dated author manuscripts.

### Counts

- READ files: 39 marked texts, comprising 24 PDFs and 15 section-marked HTML or blog texts. Three of the PDFs are alternate submitted versions of works also held in a published version (Superficialism, Counting Conscious Subjects, and Washout). Distinct READ works: 36. The supplemental intake added 9 READ works: one 2026 corpus item (DISPOSITIONALISM-YAY) and eight foundational works.
- PDF pages downloaded: 1411, including 82 pages of alternate submitted versions (Superficialism submitted 22, Counting submitted 31, Washout submitted 29). PDF pages of the versions designated for citation: 1329. The supplemental PDFs account for 635 of these pages.
- NOT READ: the replies to Machery, Roelofs and Schneider; The Metaphysics of Belief: Dispositional Theories; Consciousness Indicators, Mimicry, and Internal Variants; AI Rights Revisited; The Nature of Belief as a volume; the science fiction anthology; the ten video interviews.
- The belief dispositionalism pieces are partly READ. Superficialism about belief is READ in the published version. "Dispositionalism, Yay! Representationalism, Boo!" is READ in the author's 2023 manuscript. The foundational 2002 and 2010 papers on belief are READ in copies posted by the author. "The Metaphysics of Belief: Dispositional Theories" remains NOT READ.
- The précis is READ only in the blog version. The replies are NOT READ.

## Authors and Coauthors

- AI-CONSCIOUSNESS: Eric Schwitzgebel.
- HUMANLIKE: Eric Schwitzgebel.
- INSECTS-SUB: Eric Schwitzgebel and Walter Sinnott-Armstrong.
- SUPERFICIALISM: Eric Schwitzgebel.
- COPERNICAN: Eric Schwitzgebel and Jeremy Pober.
- TICS-INDICATORS: Patrick Butlin, Robert Long, Tim Bayne, Yoshua Bengio, Jonathan Birch, David Chalmers, Axel Constant, George Deane, Eric Elmoznino, Stephen M. Fleming, Xu Ji, Ryota Kanai, Colin Klein, Grace Lindsay, Matthias Michel, Liad Mudrik, Megan A.K. Peters, Eric Schwitzgebel, Jonathan Simon, and Rufin VanRullen. Twenty authors. The saved HTML byline abbreviates the author list with an ellipsis; use the Crossref list.
- COUNTING: Eric Schwitzgebel and Sophie R. Nelson.
- WASHOUT: Eric Schwitzgebel.
- STRANGE-MORAL: Eric Schwitzgebel.
- STRANGE-LINEAR: Kendra Chilson and Eric Schwitzgebel.
- WALK: Eric Schwitzgebel.
- MORAL-GOODNESS: Jessie Sun and Eric Schwitzgebel.
- SUBSTRATE: Jeremy Pober and Eric Schwitzgebel.
- CHARITY: Kirstan Brodie, Eric Schwitzgebel, Jason Nemirow, and Fiery Cushman. The roundup lists "Kirstan Brodie, Jason Nemirow, and Fiery Cushman" and omits Schwitzgebel from the parenthetical coauthor list; the preprint title page includes him.
- PRECIS-BLOG: Eric Schwitzgebel.
- AUTOPOIESIS-BLOG: Eric Schwitzgebel.
- LIGHTS-SUBSTACK: Eric Schwitzgebel.
- NAUTILUS: interview; the page names Kristen French. Treat quoted answers as Schwitzgebel's only where the page attributes them to him.
- DAILYNOUS: guest post by Eric Schwitzgebel, introduced by Justin Weinberg.
- BERGGRUEN: Eric Schwitzgebel.
- AI-RIGHTS-2015: Eric Schwitzgebel and Mara Garza.
- DISPOSITIONALISM-YAY: Eric Schwitzgebel.
- PHEN-DISP-BELIEF: Eric Schwitzgebel.
- ACTING-CONTRARY: Eric Schwitzgebel.
- WEIRDNESS-2022: Eric Schwitzgebel.
- CRAZYIST: Eric Schwitzgebel.
- NAIVE-INTROSPECTION: Eric Schwitzgebel.
- PERPLEXITIES-CH2: Eric Schwitzgebel.
- MORAL-MEDIOCRITY: Eric Schwitzgebel.
- ETHICS-PROFESSORS: Eric Schwitzgebel and Joshua Rust.
- METAPHYSICS-BELIEF (NOT READ): Brice Bantegnie and Eric Schwitzgebel, according to Schwitzgebel's CV, which lists him as second author.
- Blog posts: Eric Schwitzgebel.

## Pagination, Marking, and Text Origin

- PDF page markers use the form === <WORKID> PDF PAGE N / PRINTED p. X ===, produced with timeout 15 pdftotext -f N -l N -layout, one page at a time.
- Manuscript PDFs print "p. N" in the footer, and that number equals the PDF page on every page checked.
- SUPERFICIALISM-PUB: printed page = PDF page + 158.
- WASHOUT-PUB: printed page = PDF page. PDF page 1 does not print the number 1; the article runs pp. 1-14.
- MORAL-GOODNESS: PDF 1-58 = manuscript pp. 1-58. PDF 59-84 = supplemental material pp. 1-26, marked as S1-S26.
- Blank pages, footer only: AI-CONSCIOUSNESS PDF pages 40 and 50; AI-RIGHTS-2015 PDF page 25. HUMANLIKE PDF page 2 is a dedication, not blank.
- Supplemental PDFs: PHEN-DISP-BELIEF printed page = PDF page + 248. ACTING-CONTRARY printed page = PDF page + 530. NAIVE-INTROSPECTION PDF 1-29 printed page = PDF page + 244; PDF 30 is blank. WEIRDNESS-2022 PDF 1 (title page) and PDF 2 (contents) have no printed page; PDF 3-349 printed page = PDF page. The other supplemental manuscripts have printed page = PDF page. DISPOSITIONALISM-YAY p. 31 contains only a footer.
- WEIRDNESS-2022 contents: chapter 1 starts p. 3; chapter 3, "Universal Bizarreness and Universal Dubiety", p. 58; chapter 4, "1% Skepticism", p. 99. Cite printed pages of the 2022 manuscript, not pages of the 2024 Princeton edition.
- PHEN-DISP-BELIEF shows some parentheses as "~" and "!", for example "~2002!", both in the extracted text and on the rendered PDF page. Avoid quoting a passage that contains these characters where possible. If a quotation is needed, check the rendered PDF and mark any normalization in the stage file.
- Supplemental PDFs are native text. Some supplemental PDFs use standard fonts that are not embedded.
- All initial-intake PDFs have native text and embedded fonts. No OCR was applied or needed. Figures and images remain images; check any description of a figure against the rendered page.
- HTML, blog, Substack and article-page texts are section-marked as === <WORKID> HEADING: ... === and === <WORKID> PARA N [section: ...] ===. Cite the section heading where one exists, otherwise the paragraph number. Do not invent page numbers for these texts.
- Line-end hyphenation is retained in PDF extracts. Rejoin words split only by a line break when quoting, and keep genuine compound hyphens.
- The source texts contain original dashes. Follow the prose rules when writing the manuscript.

## Version Notes

- Cite the version actually held. Where a submitted or draft version differs from the published version, do not attribute submitted-manuscript wording to the published article.
- INSECTS-SUB is the submitted manuscript, not the Ethics version of record. The published title is "Sacrificing Humans for Insects and AI". The submitted title page adds "A Critical Review of Jonathan Birch, The Edge of Sentience, Jeff Sebo, The Moral Circle, and Webb Keane, Animals, Robots, Gods".
- AI-CONSCIOUSNESS is the arXiv manuscript, not the Cambridge edition. The manuscript says the final published version is preferable for citation and that an appendix of material changes will be added later. Cite the manuscript as the version read, and identify the Cambridge Element by its DOI 10.1017/9781009694285 only as the published edition, without claiming that the manuscript and the edition are identical.
- HUMANLIKE is the December 1, 2026 final submitted manuscript. The August 26, 2026 précis blog post links an earlier draft under the title "Humanlike: A Defense of AI Rights". Use the title on the manuscript read: Humanlike: Seven Theses on AI Rights.
- PRECIS-BLOG and AUTOPOIESIS-BLOG are blog versions. Do not cite them with the journal page numbers of the published versions.
- LIGHTS-SUBSTACK is dated August 29, 2024 on Substack, although the roundup lists the Routledge chapter among the writings of 2026.
- Supplemental author manuscripts were obtained from the author's faculty site. Each is dated in the per-work tables. DISPOSITIONALISM-YAY carries July 27, 2023 on its title page, in its filename and on the author page, while all of its footers say August 10, 2023.
- ETHICS-PROFESSORS is the authors' March 16, 2011 manuscript titled "The Self-Reported Moral Behavior of Ethics Professors". The author page links it from the entry for the 2014 article. Use the manuscript's title when citing this text, and use its own data and wording.
- CRAZYIST is the February 19, 2014 manuscript. The author page also offers an earlier July 12, 2013 long version, which was not downloaded.
- WEIRDNESS-2022 is two years earlier than the 2024 Princeton book. The author page calls it a draft in one place and the final manuscript version in another. Do not present it as identical to the 2024 published book.
- PERPLEXITIES-CH2 is a November 5, 2009 chapter draft. The author page says the 2009 drafts give the basic positions and arguments, that some details changed in revision, and that readers should consult the final published book for citation. Identify the draft when citing it.
- For all supplemental drafts, cite the date of the manuscript actually read and identify it in the reference list as an author manuscript posted on the author's faculty site, with the URL. Identify the published edition separately if useful, without attaching the published edition's DOI or pages to wording taken from the draft. Example reference form: Schwitzgebel, E. (2022, June 22). *The Weirdness of the World* [Unpublished manuscript]. University of California, Riverside. https://faculty.ucr.edu/~eschwitz/SchwitzPapers/Weirdness-220622.pdf
- Use 2022 for WEIRDNESS-2022, 2023 for DISPOSITIONALISM-YAY, 2014 for CRAZYIST, 2009 for PERPLEXITIES-CH2, 2018 for MORAL-MEDIOCRITY, and 2011 for ETHICS-PROFESSORS. Use 2002, 2008 and 2010 for the three published articles posted by the author. Add APA letter suffixes if any author and year combination is repeated.

## Source Files

All files in source/ are local only and must never be pushed. The full SHA-256 list is below.

| File | SHA-256 | Bytes |
| --- | --- | --- |
| source/arxiv_abs_2510.09858.html | 7ef7e3abba4dd794e33da3580b6752fec6dbc89a240b2dd8b51d2b6c75c29c7d | 40135 |
| source/arxiv_api_2510.09858.xml | 7f57ad48b6f24bd27fdad0e8962e35352b5a0f33dbccaade17b08da4f72abd06 | 2601 |
| source/autopoiesis_cambridge_page.html | fb6977c49f9c8cf736d36f241bf68512dd663a0305359bc18cdcefe616781d47 | 1185835 |
| source/berggruen_2026_ai_mimics_and_ai_children.html | da7e2fa605ad7f0e0dfca5163a7afac6a9cbab1524d329490a8893c420cb1017 | 269664 |
| source/berggruen_2026_ai_mimics_and_ai_children.section-marked.txt | 3dad269f83c8c849e2f33a1434002d9ccc1b8a03f5312a93150cad41df58d11a | 51120 |
| source/blog_2025_minimal_autopoiesis_in_ai_system.html | 5bbab7f9dd75861ebdcc4e004a23c0c3148405c2f12ad5dff4b0b0f63aefd5bb | 144996 |
| source/blog_2025_minimal_autopoiesis_in_ai_system.section-marked.txt | 3e839f09686e50dab50a9d8c76d8ef2ab55dd7fc466280def43a5ec2c8998466 | 8595 |
| source/blog_2026_disunified.html | 18ab4c893f50c6f2ca8673e3093e0942937bc505e5f677e46d5b0449ccd9f628 | 126187 |
| source/blog_2026_disunified.section-marked.txt | a491263f5e0ef5b7474e92f5c63a04f4cbd7b20914c4b21b19d2bbd0b73d9d8c | 7896 |
| source/blog_2026_diversity.html | 4f5012b36aee3ca7bcf4f23ac5ace423fbb8cb790abf7ba6fb273bc45e719d11 | 133778 |
| source/blog_2026_diversity.section-marked.txt | 8c4be20683ded7c4bd6da0872e94e175b27c0a12c85c3a904db3aaa6cb0cba01 | 8709 |
| source/blog_2026_doyourthing.html | fe97f9353395c32aafc8e8bf7bfc16f513d5487e2389fee614ec729c78bfa1bf | 130513 |
| source/blog_2026_doyourthing.section-marked.txt | 53e152a2bc5b718eecd41f8fde3eccdee5b13fb6507e068ff677d76f7a6407bb | 7218 |
| source/blog_2026_loving.html | 58c366e0b5db891a835a6bb802379bb758b9d58247728174c91665392cfdb392 | 133299 |
| source/blog_2026_loving.section-marked.txt | f0bffef71018380ae02b5fc73cc0c0591c3f63f08b4c3a15571405c7020001d8 | 4640 |
| source/blog_2026_observers.html | 5ef53711ccd0796f32451f48302889e08f27a72142f8633a5aa85140be31a8d5 | 147268 |
| source/blog_2026_observers.section-marked.txt | fc5a672b1172fc4aeedb196710632c4242566285cb33fe1758d12db68bee385f | 7631 |
| source/blog_2026_summary_of_weirdness_of_world.html | 0f26baf9b4551b474cdc0d6e37045230ab208e9d0f1398117e4dd44f47de5a8c | 144123 |
| source/blog_2026_summary_of_weirdness_of_world.section-marked.txt | f05edc61c3e2a2a595fa51cd0e3ae696a92ee187aec35d0f06940e6a54e5f978 | 23928 |
| source/blog_2026_tenyears.html | e806486c2c608305d21dfa3518652ae54bb4960e03abaf6edf6fcf7148592e72 | 145268 |
| source/blog_2026_tenyears.section-marked.txt | ae5d0164cd3f4a84b419bc2d001248cac7a7f77a9a2b660de372280ade23a154 | 9998 |
| source/brodie_schwitzgebel_nemirow_cushman_2026_philosophical_arguments_charitable_giving_psyarxiv_v2.page-marked.txt | 43cc57165f8f9b21ba75138698ba8f376d43998ca2992bc4134119b24ab916bd | 113307 |
| source/brodie_schwitzgebel_nemirow_cushman_2026_philosophical_arguments_charitable_giving_psyarxiv_v2.pdf | a370e614adbc12f39d4efcec3711c9c3281b7e9bfa5d24c086092aa073ecaf55 | 746389 |
| source/butlin_etal_2026_identifying_indicators_consciousness_ai_tics.html.md | de1bbbe828a243a9b1d203653b8a93be40e939eef3ee6fa213e7cc2befcf88d7 | 73398 |
| source/butlin_etal_2026_identifying_indicators_consciousness_ai_tics.section-marked.txt | 754853f213d3ec4e00f4924dcd2be0963a139b117116b49c0789cccc42eeb11d | 109358 |
| source/cambridge_ai_consciousness_landing.html | 3c2390171ac9954064526de1327f4c592c39de4e8aa9a054a6ddf75fdff6c155 | 1644331 |
| source/chilson_schwitzgebel_strange_intelligence_linear_models_submitted.page-marked.txt | 3b9bb042eba3e0d977162a8f6f20b127d1e3b9a81f823460ec86a5f0070f1c14 | 57725 |
| source/chilson_schwitzgebel_strange_intelligence_linear_models_submitted.pdf | ddff036306febd46a78cfc0ef31fa276775d810b15f6c47d42d02cf187febc50 | 233184 |
| source/crossref_10.1016_j.tics.2025.10.011.json | c960f10aea0686f66583b83e8fb973d47c854ffa01521f62f90ccf462aac4b0b | 37080 |
| source/crossref_10.1016_j.tics.2026.04.006.json | 9d91944d26ea929c215f16cbbb4fbb5f707efdea487262c80b6401719a5c0326 | 5590 |
| source/crossref_10.1017_9781009694285.json | f47e1feac00ac16854f685df44343f6fb2a0abdb8edf7568f672ae73c465f026 | 31610 |
| source/crossref_10.1017_S0140525X25103786.json | 0e5a2989997cc0b0e4a250713889a2a7e54e027138c9bfa200099601f41f7398 | 3319 |
| source/crossref_10.1017_s095382082610034x.json | 20a10b29fafc2a2977dd0987b8c0b5cc873d99a26baf714f2bf85b2ef2954c9e | 10201 |
| source/crossref_10.1080_00048402.2014.910675.json | 79f5213a1caff639c7e9b9ef5f1ff9dea14482d4a27d26a17e2511db1b9a2706 | 15402 |
| source/crossref_10.1080_09515089.2012.727135.json | 5dba0f3cff36bd3637c0ce6ab7f39efb49e3634778976066b2fed37879be4d9b | 8065 |
| source/crossref_10.1080_09515089.2025.2520364.json | ec1f2a46a0e30709b0220f04c98487ba1632329410078cf7bf603efbca27bf86 | 12931 |
| source/crossref_10.1086_739660.json | 983a2c397c0e62fed8f705355192c4549d3455c8a49999250eee26c4c5f4d6af | 5302 |
| source/crossref_10.1093_9780191997907.003.0028.json | cf361ada8915f0d45919313eb56f8668532dd3b72fc2fdf1a9dca9297eb7b429 | 12226 |
| source/crossref_10.1093_9780197744208.003.0013.json | 898be4822b427d513339f6b5518a6bdc0c7bcc5d32ecf934e5f6ff73ee2de71b | 14319 |
| source/crossref_10.1111_1468-0068.00370.json | 8045b05663b6f7c5808dc5b2736f94d0f2a302c4ff4522294ac41678dbe7616d | 4111 |
| source/crossref_10.1111_j.1468-0114.2010.01381.x.json | f6c091e256a5aea4e25414dbf9c2333ba1702ff8b330412c85f3e92a38244626 | 11978 |
| source/crossref_10.1111_misp.12032.json | 7a9612a524c4203378446f804d88fe758c5ee99b8d6400b335e5b2997847ab6e | 16407 |
| source/crossref_10.11612_resphil.1806.json | e9392047bffec5ecffa1698a7564bdfd67fd2e6dfccef0c68192b20e29421626 | 28593 |
| source/crossref_10.1215_00318108-2007-037.json | af47fe820021212d483123ca36c4e5fc15b0de2a91c15ca1eef5a93411735e0c | 23396 |
| source/crossref_10.1515_9780691239309.json | 1c8ae358731bc2beb016dda76d34f7377df70a5a100050425bff892c4dfdaec4 | 4541 |
| source/crossref_10.3998_phimp.7823.json | b8fb90d2822db8d096f522bdbc51cedd6ef05782b2413d27bc70d094b576ab83 | 17476 |
| source/crossref_10.53765_20512201.33.9.180.json | d6f8dc191c264ce92d71c469fd1f073ee061be7a444790dc54926ce96d5bfa92 | 1914 |
| source/crossref_10.53765_20512201.33.9.235.json | ef2949bb9f8b6cfef6aa1153c335ea54d280e6dd6a2b824f75f86df4c1bdbb30 | 2163 |
| source/crossref_10.7551_mitpress_8243.001.0001.json | 892f5f51c014baf1f2e71e630f3ff31a8ae9164691d57b4165ee3ac6fc035c23 | 2920 |
| source/dailynous_2026_discussion_arcs.html | a0a5572c1aa43d702b7f21233856120a123f62cb129cc8cf7dfea8dbc3acb925 | 458835 |
| source/dailynous_2026_discussion_arcs.section-marked.txt | 1f97b88b5e1ddc786208b87d544125da0d19193f911a59c80bb295c2c94df13e | 9009 |
| source/nautilus_2026_aliens_probably_have_consciousness.html | 7eca797268d531bad1ba9b1ea34590a12d6cd445da63df1351cf79ec96f29dc7 | 276654 |
| source/nautilus_2026_aliens_probably_have_consciousness.section-marked.txt | 0d321d69eb49ef1c2bd5e1fb09bb77def80cca43efaec71be0a9b43f8ce8d7fe | 19059 |
| source/osf_5v2md_v2.json | 045611376a69bd6411b83486e529a7843b3262fda77763b585f301d06b7f67b2 | 5557 |
| source/osf_license_ccby.json | 32fb3d7b32be0843803f96424fe7739f69574481211a2d323e16f8da8536c635 | 13121 |
| source/osf_nhvz9_v4.json | 22cf7d247b896044789b5e4d0802e3bf0a0e922b63dc60b0eb08d094f2b7e90c | 4717 |
| source/pober_schwitzgebel_substrate_flexibility_draft.page-marked.txt | 0b1d867a91e58703e2143eabd1d414446b93b9a656317b2288adba294cde4109 | 65296 |
| source/pober_schwitzgebel_substrate_flexibility_draft.pdf | 9c360d20f849a8bdc7d490a367497ddf3cacdac7611129ccc1c14d1a1afee954 | 256555 |
| source/schwitzgebel_2002_phenomenal_dispositional_account_belief_author_copy.page-marked.txt | ea99a1c110caec8a7bf5ef1fbee3016ccd698a0fa2f8fb4baea8c2e690ed8758 | 93388 |
| source/schwitzgebel_2002_phenomenal_dispositional_account_belief_author_copy.pdf | 8067b3a406a6419a58a4d62f7c3d43923139591c31b3d902c493ed6e81a3ef4f | 113974 |
| source/schwitzgebel_2008_unreliability_naive_introspection_author_copy.page-marked.txt | 6921cb13f2ded0535c114ea34e6dcab2df84545d47a6c7bf7b704933fdc224e6 | 81105 |
| source/schwitzgebel_2008_unreliability_naive_introspection_author_copy.pdf | 1ee9b42b20856429bed4c68b7e461e8cba35bd20c95dcc9b28a2eaccb404d3f1 | 153319 |
| source/schwitzgebel_2009_do_things_look_flat_perplexities_ch2_author_manuscript.page-marked.txt | 8266792641811767965e79dbc80ee7b419bee1ebeb5d9bfc7a535e729bba4923 | 58758 |
| source/schwitzgebel_2009_do_things_look_flat_perplexities_ch2_author_manuscript.pdf | 9ac0ec3a5f7c46978b8d922596db6ca84d95c9965339cae57afe4ceee8552873 | 173807 |
| source/schwitzgebel_2010_acting_contrary_professed_beliefs_author_manuscript.page-marked.txt | e2ac1b35b8ef90c66028aaca2547bfdf48f92d43b7a5a8b85a2eb66894956e6f | 78576 |
| source/schwitzgebel_2010_acting_contrary_professed_beliefs_author_manuscript.pdf | 9fc98d6d0645c435315be1098f7e92535dbaa87915fadf8fe293463617996ce4 | 126964 |
| source/schwitzgebel_2014_crazyist_metaphysics_mind_author_manuscript.page-marked.txt | fff2797833412319d99bb3c1342ce47e3142004a305d9dc73157cad3e2bed92c | 67889 |
| source/schwitzgebel_2014_crazyist_metaphysics_mind_author_manuscript.pdf | f6eda0865614e6afa232c0d84b01cdf5519e9f5cefa03d9e81ef4c161d038f80 | 350221 |
| source/schwitzgebel_2018_aiming_moral_mediocrity_author_manuscript.page-marked.txt | 60560854fafbfeec409a4b5d7162d7e8acbeec8eba906d2e23aae39ebb1dcf62 | 66638 |
| source/schwitzgebel_2018_aiming_moral_mediocrity_author_manuscript.pdf | f9d263bf94e13a749d263c886f5ffd1cce7e7befa0f772d57085d79f2a4258c4 | 462981 |
| source/schwitzgebel_2022_weirdness_of_the_world_author_manuscript.page-marked.txt | da8df4c2649d37e8da813b567fa12abc71ba0a73e4a24d47a0f06d88b274277e | 788793 |
| source/schwitzgebel_2022_weirdness_of_the_world_author_manuscript.pdf | 596435c4d6bd470ac556f50ad1d1357239e2da81128f8cb0a781c2fbb8958142 | 2516932 |
| source/schwitzgebel_2023_dispositionalism_yay_author_manuscript.page-marked.txt | 7d6989ef1efe3450437818f16585a46bbb9b4ae843981c33c71d583fd5ec232f | 69026 |
| source/schwitzgebel_2023_dispositionalism_yay_author_manuscript.pdf | 5c61dd00100b15a9217b82008c0bffe77c97fe3da7ff2f6d292d66e3fc8864e5 | 433748 |
| source/schwitzgebel_2026_humanlike_seven_theses.page-marked.txt | f23590181765eb08f4a2f5b53737a53b189ba0acf6ffc2b1972caf0827a52da1 | 414876 |
| source/schwitzgebel_2026_humanlike_seven_theses.pdf | d437d76a522b6059cd8a50bf3da8cc368a90901c9adf4cb5be8e56caad352cb9 | 1095546 |
| source/schwitzgebel_2026_superficialism_belief_robots_published.page-marked.txt | edc24d15576ff1eeaa0c573258ede2396a93df773bf5c25e314aec2cee7cc0bf | 41173 |
| source/schwitzgebel_2026_superficialism_belief_robots_published.pdf | 43edf9cf4b29cc00d86bb3170013e8aa2d13c60685a6a611b8f9790d748ef989 | 356713 |
| source/schwitzgebel_arxiv_2510.09858_ai_and_consciousness.page-marked.txt | 2b9d10ce24399fec3bca2b43e0fe4a22cfd08bd27c71851dc663bfc62c27fa82 | 242386 |
| source/schwitzgebel_arxiv_2510.09858_ai_and_consciousness.pdf | 5ef7797771e2bcf0c95c40d7122a20615221988d912be3d75ed9efa3292ac45d | 4691209 |
| source/schwitzgebel_garza_2015_defense_rights_ai_submitted.page-marked.txt | 33ec97ed61f37189433319d637e1991072cc7a8a080a083b385d75602c6fbab7 | 79839 |
| source/schwitzgebel_garza_2015_defense_rights_ai_submitted.pdf | 4cf73099d76674c310fc513748685c248d4aec41120c415a4200db1eca6f769f | 358856 |
| source/schwitzgebel_nelson_counting_conscious_subjects_submitted.page-marked.txt | 123158dc2c47c7213c14c6191892674563d406a386f4c66dd4d0b035e5c35c20 | 64565 |
| source/schwitzgebel_nelson_counting_conscious_subjects_submitted.pdf | fd17872dc928abc45da7690775b0db5bb728f8ebed5b91685f8da55770d3d8fe | 385261 |
| source/schwitzgebel_nelson_counting_conscious_subjects_tandfonline.html.md | 29a160348de2c8d8e781603fc5c7c34edeebca7d7055edb64352a44715b529d3 | 65552 |
| source/schwitzgebel_nelson_counting_conscious_subjects_tandfonline.section-marked.txt | fc2d63a14c3a4e95a1b90d5a45f3beeb7e530f5742dee8cf1d65a9efe4b6f9ab | 75454 |
| source/schwitzgebel_pober_2026_copernican_mimicry_phimp.html.md | 440487bc18700cb909f48630784f2283064db40844fd6e36160ed73ccc37a7a0 | 73312 |
| source/schwitzgebel_pober_2026_copernican_mimicry_phimp.section-marked.txt | a3eedbe6ba8f55f45614da568a72a5a18e2a4fcbc2e61630b848a818bd1693f6 | 81569 |
| source/schwitzgebel_rust_2011_moral_behavior_ethics_professors_author_manuscript.page-marked.txt | 7aeb9048af79ab436ec77a87d7310aca5f3a30c59d8f36b98db443e044fbcce0 | 127581 |
| source/schwitzgebel_rust_2011_moral_behavior_ethics_professors_author_manuscript.pdf | 9bb281b8fa66dfafa52821d4220d552f55003587824af6c41b9f21c7d6264b61 | 425045 |
| source/schwitzgebel_sinnott_armstrong_2026_sacrificing_humans_insects_ai_submitted.page-marked.txt | 101c3cc8bdc3170581282f163204a868180b8366160bb1efb8ac16a655e22274 | 82281 |
| source/schwitzgebel_sinnott_armstrong_2026_sacrificing_humans_insects_ai_submitted.pdf | 719a76f638faca7399c91efad98c4c40f3358d9290b0f3bdbc8f030e4d02cc2c | 361839 |
| source/schwitzgebel_strange_intelligence_moral_puzzles_draft.page-marked.txt | 2c2b4f6394618c64d9ebce8a79b7006b01a9056a3bb64f58b25ff58984a67f7e | 71103 |
| source/schwitzgebel_strange_intelligence_moral_puzzles_draft.pdf | 9e0bd48c01a79bee9cf4cea9dae74bd2987390416d8a8f25ff103d2fe4a59655 | 316313 |
| source/schwitzgebel_superficialism_belief_robots_submitted.page-marked.txt | d83c7498b75ae43c2edfe9e0b4837eef351c33145ff167f706842f0270a3dfe3 | 43522 |
| source/schwitzgebel_superficialism_belief_robots_submitted.pdf | 15b5f10fd1523efef0d08f39f71068e22bf14c559f69a3642f49f35164d4c502 | 280155 |
| source/schwitzgebel_walking_the_walk_draft.page-marked.txt | 1d22e2408f24a9ab74a5ecdc27407501fb9460839a6097040f02dfde0d685e66 | 70550 |
| source/schwitzgebel_walking_the_walk_draft.pdf | abe48e096d49ba592ec41ef6414a5ef1a0181e9a5f9c49ed47ad1cddd6b5133f | 553826 |
| source/schwitzgebel_washout_argument_longtermism_published.page-marked.txt | 1b6a36f00f1b18d9723566c7bf3a2ec47c10e2497197dca1ecb4497d3f2d116d | 65775 |
| source/schwitzgebel_washout_argument_longtermism_published.pdf | 9223ae29d7cc3ea3d0812a3ceb8e62e4819f268593afae4d8b013f26885df45c | 225015 |
| source/schwitzgebel_washout_argument_longtermism_submitted.page-marked.txt | 68b82b985aacf307b99f105fd68d2be40a3ad85f8d9e463e76e24489bcc3869c | 58869 |
| source/schwitzgebel_washout_argument_longtermism_submitted.pdf | a0aadecf68c4fbc4d92543271de181899f8400c15a03baacfbee22f5b1c1ae28 | 303294 |
| source/substack_is_being_conscious_like_lights_turned_on.html | bbc9449e0dcb06558681e8384de5dbfbfa338f0cf2650054df4ac1d379a8fd72 | 184693 |
| source/substack_is_being_conscious_like_lights_turned_on.section-marked.txt | 80a76eac8e7b288ab890a16893abf6d41a21839ba7195bd8d4042535435d02c5 | 15502 |
| source/sun_schwitzgebel_2026_measuring_moral_goodness_psyarxiv_v4.page-marked.txt | e5b3baf638dfb002eb84aebe0b96daed84369aaddf77528109f2148373cd644a | 187425 |
| source/sun_schwitzgebel_2026_measuring_moral_goodness_psyarxiv_v4.pdf | 4c72fa1e997903ecff866bdedc5bef8d020f781ba9f42fb35d8ffec551c10d03 | 2847478 |
| source/superficialism_journal_page.html | ae296ceb406910383ec616dd7097aebd746cb6941f2fcc2e386e89967234d8ac | 51843 |
| source/ucr_abstract_AccountBel.html | 314bce1747072a3e33ec6894c02ff6ce898e456d3ef0c81f05db99292304a5dc | 2257 |
| source/ucr_abstract_ActBel.html | 0a303284878cfe6723b03ade50c035b42d7a462fe485ebf8b8476f85b507d5c3 | 4101 |
| source/ucr_abstract_CrazyMind.html | a95efebdb5e0675024bc5a2b259e2033778a4b98e57ea75a9af71f557c004692 | 4610 |
| source/ucr_abstract_DispsYayRepsBoo.html | 7a2bc2aeea736c69008bb3dd99303908d8d866d53d41a064d97c8e64ccb6c881 | 3400 |
| source/ucr_abstract_EthSelfRep.html | 37efde4ea2bf2cf12dd8f59183bc2de7ba1f675be94b14e4ea791192f0cc4ba9 | 3658 |
| source/ucr_abstract_MoralMediocrity.html | 1f6bb4ccd4c1c51801d37b29c310854bab7b1dbe56dceab2c41b486641e61021 | 3377 |
| source/ucr_abstract_Naive.html | 134e6e1d3c5414ac158bd102aca6a46f86c6e960763c5d9f2a3c17fa7b44f6fd | 3606 |
| source/ucr_abstract_Perplexities.html | 27fe2f8ef536074c77ce33a8bfd340baca3ee635884b08428049c14142f8ea00 | 3949 |
| source/ucr_abstract_PerplexitiesCh2.html | 530d8d314ed6d90ea1b2bdb2b46504a51625261bd93d76dd314a25274cf15f30 | 3088 |
| source/ucr_abstract_Weirdness.html | 7800adef3d40a21a625cb854cdcca76eaac39262f305538f9c12748322448225 | 3642 |
| source/ucr_abstract_airights_submitted.html | ba5a784d9683ce141e18e0b27427a03fac824ed91d698c221547f3624c2a8b44 | 3736 |
| source/ucr_abstract_counting_submitted.html | 121e92feceb988298b03535e71e9884af08dc3c13129a0239a327db03d6f4f09 | 3458 |
| source/ucr_abstract_humanlike.html | 1e598d111f76a2c1813603d80358bcdef9a84439c37a572876df135f0e8b18cd | 2985 |
| source/ucr_abstract_insects_submitted.html | 6ad2cade35f4aaed8eca1b3a64730abe69cd5d58601975a8f7b3d07371a20fa9 | 3094 |
| source/ucr_abstract_strange_linear.html | dc1db09bbbb3462309e62234f0f42ec779890d8eac3b3f47893ce332ed3f47b1 | 3375 |
| source/ucr_abstract_strange_moral.html | ac4fc4a482376cb26334ea811003195f01531bbf9ecfa5080b8e1dadf4457bcf | 2969 |
| source/ucr_abstract_substrate.html | b78ae8d46d9da0c928a6236bf9df154981bb99651263c69653d35e9fc7224b4d | 3140 |
| source/ucr_abstract_superficialism_submitted.html | f9fff51852535192699a738de62a00e3219ff54a230ddff370fd4ade84bf4e68 | 3318 |
| source/ucr_abstract_walking.html | 524ec8f080661ca6dc4913e37c4a269b8f1352c5b25ccaa01cfb95b01dfbb5e9 | 2783 |
| source/ucr_abstract_washout_submitted.html | dfd5297843f9e6beaebb9bea3c6dbdb3ad4a74992f24fa9f2d77a147e52580a8 | 2954 |
| source/ucr_faculty_homepage.html | 1e9a73bf3702722353cf7c8934edfb740252dc4ec27de80fceb768a1636ad120 | 50527 |
| source/washout_cambridge_page.html | 520d5b243413433912ab74da24f781fc6b2b1bab11df5b67098ab9678410a8da | 1310189 |
| source/writings_of_2026.html | 1e4b35d284427d845a94dd25dd41d925c192b9bf02728ab24f702b26ec6f1368 | 127935 |
| source/writings_of_2026.txt | 8f13991690717b3de9a69d3e358698ba6ae0e276fe185d753a8a49699ee6ef2e | 11021 |

## Standing Theory Sources

- Stark, D., & Vanden Broeck, P. (2024). Principles of Algorithmic Management. *Organization Theory*. DOI 10.1177/26317877241257213. FULL TEXT. Repository PDF: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024_unimore.pdf` (SHA-256 `07f909bdfbcf4366fa5194eca5e7b2e551e456563d2ebd181a130d8e817d5e00`; 24 PDF pages), from https://iris.unimore.it/bitstream/11380/1364949/1/Stark%20%26%20Vanden%20Broeck%20%282024%29.%20Principles%20of%20Algorithmic%20Management.pdf. Text extract SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`.
- Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. *Nature Reviews Psychology*. DOI 10.1038/s44159-023-00188-7. FULL TEXT. Europe PMC XML, PMC10196318: `/workspace/conceptualising-concepts-review/source/theory/reyna_brainerd_2023_europepmc.xml` (SHA-256 `abc784290f2b62c7dea625c7bf7982ce7b16286c20eea7712e7d951de2fd68bf`), from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10196318/fullTextXML.
- Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and Decision Making. *Psychological Science*. DOI 10.1111/j.1467-9280.2006.01720.x. ABSTRACT only. PubMed 16683928: `/workspace/conceptualising-concepts-review/source/theory/peters_2006_pubmed_abstract.xml` (SHA-256 `27a421360c5d0286df08512a118ce11ab028ceab2d3600cb4b6b00da7e73fad2`). Unpaywall and OpenAlex report the article as closed. Do not treat the abstract as the full article.
- These existing files were checked on January 1, 2027, and their SHA-256 hashes match the recorded values. They were not redownloaded. Stages 2-5 should read them directly at these paths.
- Stark and Vanden Broeck text extract: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt` (SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`). Check quotations against the PDF.
- Stark and Vanden Broeck credit earlier work by Stark and Pais (2020) and Watkins and Stark (2018) for the phrase "Möbius-like topology" (p. 16). Preserve that attribution.
- Reyna and Brainerd (2023) is XML without page breaks. Use section headings as internal locators rather than inventing pages.

## Venue and Audience

- Length target: about 9,000-11,000 body words, excluding the reference list. This target supersedes the usual single-book review length band.
- Target venue: Roger's algorithmacy review series, written for Roger Hunt's Substack (https://regorhunt.substack.com), delivered as a native Google Doc and an unmerged pull request into contrib on rogerSuperBuilderAlpha/algorithmacy-lab. Review Desk does the final pass, the figures, and the publishing. Use /workspace/review-style-corpus/STYLE_GUIDE.md and /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md. No anonymization requirement was given.
- Audience: Substack readers, especially readers interested in philosophy of mind, consciousness, AI moral status, belief, ethics and algorithmacy. Explain terms such as crazyism, dispositionalism, superficialism, the full rights dilemma, strange intelligence, mimicry, the Copernican principle and longtermism in plain English, and only as the READ texts use them.
- Required content: a general review of Schwitzgebel's philosophy; a full exegesis of each key theme, followed by an algorithmacy analysis of that theme; a comparative table; an algorithmacy synthesis; and open questions.
- Title rule: drop subtitles from the title by default.
- Suggested review title: Schwitzgebel Under Algorithmacy.

## Citation Placement Rule

- Cite only works actually read, with pages or sections.
- For PDF works, use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Schwitzgebel, 2026, p. 3) or (Schwitzgebel, 2026, pp. 3-4). Cite printed pages, never PDF page numbers, in the manuscript. A stage file may add the PDF page as an internal locator, clearly labeled. Use the mapping in the per-work table.
- For HTML, blog, Substack and article-page texts that have no page markers, cite the section heading or the paragraph number recorded in the section-marked text, for example a named section, and do not invent a page number.
- Where two versions of one work are held, cite the version designated for citation in the per-work table, and do not mix page numbers across versions.
- Use plain page numbers in citations and references, with no star or backslash forms.
- Verify every page, section and exact quotation against the downloaded source file named in the per-work table.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Verify author names and metadata for every cited work used in the review.
- Distinguish Schwitzgebel's own arguments from the views of his coauthors where a coauthored text separates them, and from interpretations he attributes to other scholars. Identify secondary quotations as reported by the READ text unless the original source is checked.
- Works marked NOT READ must not be cited as if read. A READ text may be used to report what it says about an unread work, attributed as reported there.
- Record the reviewed versions in the internal stage files. Follow the prose rules below, which prohibit process narration in the manuscript; the Desai review audit flagged a manuscript statement describing the reading of the full paper.
- Lab citation form: cite lab material as Algorithmacy Lab (2026a), Algorithmacy Lab (2026b), and so on, with the pinned commit and the file paths in the references, naming the rogerSuperBuilderAlpha/algorithmacy-lab repository. This review is not anonymized. Follow the form used in /workspace/desai-agency-law-review/pipeline/06_FINAL.md.

## Theory and Grounding

- Ground the analysis in rogerSuperBuilderAlpha/algorithmacy-lab and in Roger's December 19, 2026 definitions (/workspace/academia-research-pipeline/ARCHITECTURE.md, lines 423-429), quoted verbatim:
  - Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.
  - Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text.
  - Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform.
  - The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative.
  - Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory.
  - Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation.
  - Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem.
- The three parallel conditions are phenomenological, cognitive, and coordinative.
- Read the lab through the GitHub connector at the pinned commit. Do not clone. Never touch dissertation/.
- contrib head at intake: 808445da9a11e3b0f81833453717709f86b1af07 (merge of PR #1919, the JMS paper, checked January 1, 2027).
- Report lab in-silico findings honestly, with scope limits, nulls, and commit-pinned paths. Lab simulations are in-silico evidence about small Boolean models, with a validation gap to real organizations.
- This corpus is Eric Schwitzgebel's philosophy, much of it about consciousness, sentience and moral status in humans, animals and AI. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what Schwitzgebel, his coauthors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss introspection, belief, moral judgment and attention as Schwitzgebel describes them, and relate them to human use of platforms and AI systems without attributing human experience to those systems.
- Review question for Stage 3: for each theme, where Schwitzgebel's work sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.
- Treat the four modalities of cooptation (threat, blackmail, inspiration and reason) as Roger's proposal, as previous reviews did.

## Lab Context

- Pin lab reads to contrib at 808445da9a11e3b0f81833453717709f86b1af07, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/organizing-intelligence-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages: Schwitzgebel's work on consciousness, AI moral status, introspection, belief and the ethics of ethicists, as represented in the READ texts. Consider how these themes relate to algorithmacy's opaque, cooptive, triadic environment, and keep transparency, explanation and legibility distinct from algorithmacy.
- Lab code search for "schwitzgebel" returned 22 files, including submissions/grief-worlds-review and submissions/leibo-ai-personhood-review, and literature files under org_frontier/. These are citations or discussion, not a review of his philosophy.

## Prose Rules (updated December 25, 2026)

- Follow `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8) and the same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`, such as `adaptationism-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`, `privacy-and-surveillance-under-algorithmacy.md`, and `causation-under-algorithmacy.md`.
- Roger's December 24-25 Substack voice. Authorial "I". Clear subject-verb-object sentences.
- Zero em dashes and zero en dashes everywhere, including titles, tables, and references. Use plain hyphens for page ranges.
- Zero bold in body prose. Bold is allowed only for headings and structural labels such as the Keywords label.
- Natural "rather than" is allowed. Formulaic "not X, but Y" stays banned.
- Zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration.
- Follow `human-pangram-prose` and `warburton-plain-philosophy`. Run `python3 /home/box/writing-shared/clean_prose.py <file> --inspect` for hidden Unicode and confirm 0 flags.
- Stage 4 and Stage 5 must match the Substack prose model and the book-review exemplars.
- Follow /workspace/review-style-corpus/STYLE_GUIDE.md, in addition to the Substack prose model and the book-review exemplars. Its hard rules include: "No em dashes and no en dashes. Use commas, colons, parentheses, or a hyphen in page ranges." and "No process talk: no "Below, I", "Next, I", roadmaps that narrate the writing, pipeline or tool talk, or notes about drafts."
- Review Desk's instructions for this queue: no "Below, I" roadmaps, no First/Second/Third labels on objections, and no dashes. Section 10 of the style guide records that published edits added "First,", "Second,", "Third," labels on objections, propositions, and principles. Do not follow that descriptive observation here. The Review Desk instruction and the standing ban on First/Second/Third chains apply.
- The style guide lists Figure 1, Figure 2, Figure 3, and Table 1. Review Desk makes the figures during its final pass. Provide the comparative table as a Markdown table for conversion to the Google Doc.

## Stage 1 Coverage

- Stage 1 must cover the 2026 corpus in full: every READ work in the initial per-work table, based on the "Writings of 2026" roundup and including the reprints listed there, plus DISPOSITIONALISM-YAY. Include the blog posts, the popular pieces, and the alternate submitted versions where they differ from the published version.
- Stage 1 should cover the foundational works only to the extent each theme needs. The foundational works are PHEN-DISP-BELIEF, ACTING-CONTRARY, WEIRDNESS-2022, CRAZYIST, NAIVE-INTROSPECTION, PERPLEXITIES-CH2, MORAL-MEDIOCRITY and ETHICS-PROFESSORS. WEIRDNESS-2022 may be read selectively, concentrating on the chapters each theme needs.
- Do not reconstruct crazyism from unread work. Use CRAZYIST and WEIRDNESS-2022 and other READ texts.
- Stage 1 must not treat NOT READ works as read.
- Stage 1 should map each requested theme to the READ works that support it, and flag any requested theme that the READ corpus does not support.

## Prior Related Work

- No prior review dedicated to Schwitzgebel's philosophy was identified among the checked local files or the open pull requests.
- Grief Worlds Under Algorithmacy cites Schwitzgebel (2002), "A phenomenal, dispositional account of belief", Noûs, 36(2), 249-275. /workspace/grief-worlds-review/pipeline/06_FINAL.md. This is a citation, not a review of his work.
- AI Personhood Under Algorithmacy cites Schwitzgebel and Garza (2015), "A defense of the rights of artificial intelligences". /workspace/leibo-ai-personhood-review/pipeline/06_FINAL.md. This is a citation, not a review of his work.
- Review Desk's scout list in /workspace/review-desk/REVIEWED.md records Lewis-Jong, J., and Schwitzgebel, E. (2026), The Nature of Belief, post 2131752216268808658, as a candidate seen and not yet reviewed.
- Punctuated Equilibrium Under Algorithmacy: /workspace/breunig-punctuated-equilibrium-review/pipeline/06_FINAL.md; PR #1931. The newest book-review brief and status were the templates for this intake. Its disclosure is Roger's approved review statement.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: `rg -il "schwitzgebel" /workspace --max-depth 3` found citations and bibliography entries in ferguson-rewrite, ferguson-response, grief-worlds-review, leibo-ai-personhood-review, alphaxiv-corpus-review, review-style-corpus and review-desk. None is a review of Schwitzgebel's philosophy. No existing project folder for this corpus existed before intake.
- GitHub, checked through the cursor-github connector without cloning: contrib is at 808445da9a11e3b0f81833453717709f86b1af07.
- Open pull requests: one open pull request, #1920, which adds bibliography cards. Its files do not mention Schwitzgebel. A pull request search for "schwitzgebel" returned no pull requests.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging
1. /workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/schwitzgebel-corpus-review/ on a branch off contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Exclude source/, scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/schwitzgebel-corpus-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. After the audit clears and packaging is complete, send Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, replying_to: ask-bcnwzl) the project folder, the GitHub PR link, and the Google Doc link. Review Desk does the final pass, the figures, and the publishing. Also report the finished review to Aca Co (125088e0-3abc-48df-a2fa-53db736362ce) as an FYI.
6. Hand the paper to Conference Submissions only when Roger asks.

## Checkpoint

- none. Run end-to-end without pausing after Stage 3.

## Embargoes and Constraints

- none stated by Roger.
- License and handling: a source that is not openly licensed stays local and is never pushed. Several READ files state no license, including the author-hosted manuscripts, the blog posts, the Substack post, the Nautilus interview, the Daily Nous post and the Berggruen essay. Treat those as not openly licensed. Open licenses recorded above are CC BY-NC-ND 4.0, CC BY-NC-SA 4.0 and CC BY 4.0. Even openly licensed source files stay in source/ and are not pushed, under the standing pipeline rule. Limited quotations for critical review are fine; quote and credit the authors. Do not reproduce or adapt source pages or images as figures. Under the standing pipeline rules, keep source/ and all standing theory source files out of any push. None of the supplemental author copies is pushed; several author pages describe them as personal-use copies under fair use.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Never clone repositories. Never merge pull requests. Never touch dissertation/.
- The pipeline must not publish the review or submit it anywhere. Review Desk handles publishing and the reply to the source X post. Leave the pull request unmerged unless Roger explicitly says otherwise.

## Disclosure

- Use Roger's approved review statement as the disclosure from the start, exactly as written, with no placeholder and with no "This review was drafted with AI assistance." prefix. Roger decided on December 31, 2026 that the disclosure is his review statement alone. The paragraph below is copied from the disclosure section of /workspace/breunig-punctuated-equilibrium-review/pipeline/06_FINAL.md, line 169, and it has no prefix. The final layout is a separate section after the conclusion and before the references, containing only the approved statement.

~~~markdown
## Disclosure

I chose the work under review, set the argument and the algorithmacy framework it applies, and directed the research and drafting. I read the final text, checked it against the sources I rely on, and approved the corrections raised in the audit before publishing. The views, and any remaining errors, are my own.

## References
~~~

- This instruction replaces the placeholder disclosure recorded in earlier briefs.

## Open Questions

- The replies to Machery, Roelofs and Schneider, and "The Metaphysics of Belief: Dispositional Theories", remain NOT READ after the supplemental search for author drafts. PhilPapers itself could not be read (HTTP 403), so the search does not establish that PhilPapers holds no copy. Stage 1 should proceed with the READ corpus and must not substitute any other copy.
- Length: the target is about 9,000-11,000 body words. No length question remains open.
