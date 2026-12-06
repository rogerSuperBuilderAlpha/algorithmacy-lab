# R7: Copyedit and citation audit of COURSE_v2 and PAPER_v2

Reviewer R7 (Claude, Opus 5.5), 2026-12-04. Lens: copyeditor and citation auditor. I read both drafts,
SKELETON_v2.md, CHANGES_v2.md and venue/TIES.md in full. I checked every quotation and every number
against the card's loci, and where a card left a doubt I also checked the text layer in
`~/iit-playground/dxd_animation_local/pdfs/<key>/`. I checked Roger's own sources (the Substack post, the
algorithmacy manuscript and the Spaces proposal PDF) against their files. I checked reference metadata
live against Crossref for 23 DOIs. The rest rests on each card's S6 comparison with its stored
crossref.json, which I did not fetch again. Inferences of mine are marked "(my reading)". I edited
nothing except this file.

---

## 1. Verdict

**Minor revision on mechanics, but four citation errors must be fixed first, because a referee who
opens the sources will find them.**

The single most important fix: correct the four places where a cited source does not say what the
sentence says it says. (a) May, Dean and Barnard (2003) restate an argument they attribute to May and
Barnard (1995). (b) Gomez et al. and Krämer et al. did not find that their manipulations "raised
ratings". (c) Lasseter's pose-to-pose animator draws his own in-betweens. (d) Hunt (2026b) names "issuing
change alerts" as one of the moves DXD must abandon, while PAPER_v2 says every move passes Hunt's test.
After these, withdraw the PAPER §1.1 claim that every quotation and number was checked "by me", until
Roger has done so.

## 2. Step 0: register and bar

COURSE_v2 is an APA 7 student paper. The bar is APA 7 in-text and reference form, the course's six
required headings in order, 10–15 pages of body text, and American spelling throughout. PAPER_v2 is a
TIES original article. The bar is the TIES fact sheet (venue/TIES.md): no more than 10,000 words
including references, tables and captions; a "Relevance to human factors / ergonomics theory" statement
after the abstract; a double-anonymous file; and a generative-AI declaration that meets T&F's P1 wording
(tool and version, how used, reason for use). The TIES reference style is still [NOT FOUND], so I hold
PAPER_v2 to APA 7 as the draft does, and I mark style-only items as conditional.

On both I hold the citation bar from the brief. A quotation must match its source word for word, on the
stated page of the version that the reference list names. A number must match the source's table or
sentence. A paraphrase must not carry more than the source says. Roger's unmarked sentences are not open
to prose criticism. Where one of them carries a form error (APA et al., initials) or a wrong fact, I
flag it and give the correct form. I do not reword it.

## 3. Part 1: audit, section by section, both versions

The full row-by-row audit is in §8. This part reports what the rows add up to, section by section.

### Title page and front matter

**COURSE_v2 (lines 12–22).** All the APA 7 student title-page elements are present: title, author,
affiliation, course, instructor and due date. Five problems remain.
- The affiliation is "Bentley University" alone. APA 7 student form gives the department or program
  and the university ("Ph.D. Program, Bentley University", as in Roger's own proposal of 6 Oct).
- "Professor Ericson" needs the instructor's name in full (Note 1 already says so).
- There is no page number.
- The bold, centered title is not repeated on the first page of text. APA 7 puts the paper title at the
  top of page 2, before the introduction.
- APA 7 says not to label the introduction "Introduction". The course requires a section called
  Introduction, so keep it, and the instructor's rule governs (APA conflict noted, not a fix).

**PAPER_v2 (lines 14–26).** The relevance statement is in the right place and has the right title
(TIES: "between the abstract and the beginning of the text"). There are six keywords, within T&F's 5–6.
The abstract's "twelve propositions" matches the count in §6 (P1, P2a, P2b, P3a, P3b, P4a, P4b, P4c,
P5a, P5b, P6, P7 = 12).

The abstract breaks the Banana Rule on the paper's central term. It calls algorithmacy "a proposed
competency for coordinating through an interested algorithmic third party" (line 20). Section 2 (line
54), COURSE_v2 (line 52) and the source manuscript all call algorithmacy a **sensibility** that operates
through three **competencies**. The manuscript (`ASSEMBLED_2026-10-10.md`, line 17) reads: "Algorithmacy
is the sensibility to navigate irreducible triads … it operates through the competencies to". If
algorithmacy is itself "a competency", the reader meets a competency made of three competencies.
Replacement for the drafted text: "From algorithmacy, a proposed sensibility for coordinating through
an interested algorithmic third party, the paper takes three competencies".

The relevance statement carries finding R7-1, the May attribution (§6).

### Introduction (COURSE ¶1–7; PAPER §1 ¶1–7)

- **Weinmann (C30, P32; Roger's sentence).** "(Weinmann, Schneider, & vom Brocke, 2016)" is APA 6
  form. APA 7 uses "et al." for three or more authors from the first citation: "(Weinmann et al.,
  2016)". This is a form flag on Roger's text, not a rewording. Metadata verified against Crossref
  (58(6), 433–436).
- **Lee and Ariely (C32, P34).** The quotation "consumers largely adhere to the goals they have set"
  (p. 61) is verbatim (locus 4). The paraphrase "enter a store with abstract goals and make them
  concrete during the trip" is carried by loci 1, 9 and 17. Verified.
- **Farmer and Harding (P34, PAPER only).** "A visible profit motive lowered what customers would pay
  on an AI sales agent's advice" drops the comparison the source makes. Customers paid less when the
  advice came from an AI agent than when it came from a human agent, and only when the profit signals
  were strong (locus 1, p. 383; locus 8, p. 388). The opening clause, "People notice such interests when
  they show", is an inference: the authors measure willingness to pay, not noticing (card, "the authors
  take this belief from earlier work and do not measure it"). Replacement: "In Farmer and Harding's
  (2026) studies, customers would pay less on an AI sales agent's advice than on a human agent's when
  the agent's profit motive was plain."
- **Johnson et al. (C34, P36).** The marked edit "shows" is fine. Verified.
- **D. Stark and Vanden Broeck; Burrell; Ananny and Crawford (C40, P42; Roger's sentence).** All three
  entries now match Crossref: Burrell, *Big Data & Society* 3(1), article 2053951715622512; Stark and
  Vanden Broeck, *Organization Theory* 5(2), article 26317877241257213; Ananny and Crawford, *New Media &
  Society* 20(3), 973–989. The in-text form is wrong. Two first authors named Stark are cited, so APA 7
  (8.20) requires initials in every in-text citation: "(D. Stark & Vanden Broeck, 2024)". The drafted
  PAPER §2 sentence (P56) repeats the error. COURSE Note 4 and PAPER Note 3 name the problem but leave
  the citations uncorrected.
- **Silvio (C42, P44; Roger's sentence).** Silvio is unread (D5, C4). APA 7 (8.6) requires a
  secondary citation for a work one has not read: "Teri Silvio's (2019) theory, as cited in L. Stark
  (2024)" or the parenthetical equivalent. The reference entry for Silvio is then dropped. As it stands,
  the reference list presents an unread book as consulted. The metadata is right (Crossref: University
  of Hawaii Press, 2019, 10.1515/9780824880989).
- **Saenger (C58, P66).** The same rule applies: Saenger is not held. The citation echoes the
  proposal's citation, so either cite Saenger as cited in the proposal, or keep the entry and say in a
  note that the book was not consulted. The metadata matches the stored Crossref record (*Space Between
  Words*, Stanford University Press, 1997-12-01, 10.1515/9781503619081).
- **Parasuraman and Manzey in the roadmap (C46).** The sentence "people attend to what the display
  makes salient, accept advice they should have checked, and grow confident without growing accurate
  (Parasuraman & Manzey, 2010)" asks the review to carry its third clause. It does not. The card's P5
  bullet says no study in the review manipulates manner, and the review's confidence evidence is about
  trust, not confidence against accuracy. The third clause belongs to Bo et al. (2025) or to Kahneman
  and Klein (2009). Replacement: "… and grow confident without growing accurate (Bo et al., 2025;
  Parasuraman & Manzey, 2010)".
- **PAPER roadmap (P46).** The section numbers match the headings (2–8), and Section 7.4 exists.

### Foundations: algorithmacy (C52–54; PAPER §2, P54–60)

- **Hunt (2026c) quotations.** Both are verbatim in
  `submissions/algorithmacy_ot/manuscript/sbs_schoeneborn2026/ASSEMBLED_2026-10-10.md`, line 17. That is
  the third paragraph of the Introduction, which the file's header marks as the author's own text. The
  quoted words lie outside the file's ⟦Claude⟧ brackets. This resolves COURSE Note 6 and PAPER Note 6
  as far as a locator can: cite "(Hunt, 2026c, Introduction, para. 3)" until the manuscript has page
  numbers.
- **"Hunt (2026c) separates it from prompting: a prompt addresses the system alone, while a
  specification is read by two audiences at once" (P58).** The first half is in the authored
  Introduction ("which is distinct from prompting", line 17). The "two audiences" half comes from line
  83, in a section the file's header calls "Claude's wording, not yet read or ruled on by the author". v1
  (COURSE_PAPER.md line 94) gave the dual-audience idea to Hunt (2026a), "dual-audience encoding".
  Roger should confirm which of his works says it.
- **Hunt (2026b) (C54, P60, P121).** "centers instead on structural interventions that reshape the
  coordination environment" is verbatim
  (`decision_experience_design/published/2026-09-30_decision-experience-design.md`, line 142). The
  sentence before it in the post reads: "Disclosing model weights, visualizing post-hoc feature
  saliency, drafting explanatory text, and issuing change alerts address legibility without shifting
  structural dynamics." PAPER P121 claims that "each move passes the test Hunt (2026b) set" and that
  the cognition move "changes when and how the rule changes rather than asking the person to read change
  logs". The cognition move as drafted is "cue the rule change and show what changed" (Table 1; P4a, "an
  explicit cue before a rule change"). That is a change alert. The landing half ("land it between
  decisions") is close to the post's "backward-compatible behavioral updates"; the cue half is the very
  move the post rejects. (my reading) The perception move's label is also near "drafting explanatory
  text". Either narrow the P121 sentence to the landing half, or have Roger say why a cue tied to a
  landing differs from a change alert. This is finding R7-4.
- **Self-citation letters.** The reference lists hold Hunt 2026b, 2026c and 2026d but no 2026a. APA
  letters are assigned within the reference list, so three same-year works must be 2026a, 2026b and
  2026c. APA 7 (9.47) orders them alphabetically by title: "Decision experience design" (a), "Spaces in
  the stream" (b), "Toward an account of algorithmacy" (c). Check the manual's rule for works with exact
  dates before relabelling. The letters look like a holdover from v1, which cited a Hunt 2026a.
- **Manzini et al. (P56).** "The triads in the literature I reviewed are user, assistant and developer
  (Manzini et al., 2024)". The card supports this; the hand-check reads "argument only".
- **Leveson, Vaithilingam, DeVito (P58).** All three glosses stay inside what the cards allow (Leveson:
  "a kind of software specification", as the hand-check requires; Vaithilingam: abstract only; DeVito:
  the hand-check gloss). The Vaithilingam entry has no DOI or URL. Add the arXiv DOI or URL (I did not
  fetch it; check).

### Foundations: the stream as text (C58; PAPER §3.1, P66)

- **Schotter et al.** The quotation (p. 1218) is verbatim, from the abstract (locus 2). It sits in the
  same sentence as "readers almost stopped looking back", which is a fair paraphrase. In COURSE C58 the
  first citation is "Schotter, Tran and Rayner (2014)". Under APA 7 it must be "Schotter et al. (2014)"
  (three authors). The same full-name pattern recurs; see Part 3.
- **Park and Lee.** N = 36 and "four ways" are verified (loci 2, 16). The bottom-origin claim from
  Tables 11–13 is as the card allows.
- **Cho and Lim.** 0.96 s and 15.65 s are verified (Table 5, card line 39). PAPER adds "trust ratings
  did not differ between layouts", which is verified: F(2.67, 58.8) = 0.79, p = .493. COURSE C109 words
  the same result more strongly: "source layout moved attention without moving trust". The card also
  records that equivalence tests bounded only two of six pairs within ±1 scale point. So the result is a
  non-significant difference, not shown equivalence, and the layouts are confounded with subtopic
  (locus 3). The PAPER wording is the accurate one. Use it in COURSE too: "source layout changed when
  people looked at sources, while trust ratings did not differ between layouts".
- **Proposal (Hunt, 2026d) (C58, P66).** The scriptura continua comparison and the "what word spacing
  did" question are fair paraphrases of the Spaces proposal PDF (`~/Downloads/PHD1750 Paper Proposal
  v2.pdf`, Topic and Rationale).

### Foundations: the stream as animation (C62; PAPER §3.2, P70)

- **L. Stark p. 1663; Wu and Masson pp. 1–2; Tan pp. 1, 2; Bhat p. 846.** All are verbatim.
- **Bhat.** "A reply typed out in real time" is inaccurate. The card (line 30) says the dynamic mode
  used "a simulated typing delay, which typically ranged from 2–3 seconds per sentence" (§3.1, p. 849),
  and line 35 adds "not token pacing". Replacement: "a reply shown with a simulated typing display".
- **Maeda and L. Stark (P70).** The quotation "animation disguises—or at least distracts from—this
  fact" (p. 1663) is verbatim. The gloss "of the labor behind the character" is not what "this fact"
  refers to. In the source the fact is "an actual network of agentic relationships underwriting any
  technical system's apparently independent agency". Replacement: "… (p. 1663): the network of human and
  technical relationships behind the character's apparent agency." APA form: the "L." is not needed for
  a second author (8.20 applies to first authors only). Write "Maeda and Stark (2025)".
- **García García et al.** "Rated the animated system's performance higher … no persona" is verified
  (hand-check: "a performance rating and a best-system choice rose with process animation on identical
  output"). The year is 2021, matching Crossref (*Human–Computer Interaction* 36(1), 1–51, issued
  2021-01-02).

### Foundations: the craft (C64; PAPER §4, P82–88)

- **Lasseter, attribution.** The card's Caution (lines 87–89) and the verifier's note (2) say that the
  staging and anticipation passages, and "The change must come before, or after, the move" (loci 8–11
  and 16–17), end on reference [26], Thomas and Johnston. They also say that "depend entirely on the
  spacing of the poses" ends on [30], Whitaker and Halas. The card's instruction is to cite these as
  Thomas and Johnston (1981), as cited in Lasseter (1987). Both drafts give them to Lasseter alone. PAPER
  §1.1 says the book "was not read, and I cite it only as others quote it", which is the right policy,
  but the citations do not follow it. APA form: "(Thomas & Johnston, 1981, as cited in Lasseter, 1987, p.
  38)". The P82 mention of "Thomas and Johnston's demonstration" also needs the year and the "as cited
  in" form.
- **Lasseter, "left the in-betweens to others" (C88).** The sentence reads: "as Lasseter's (1987)
  animator drew the poses and left the in-betweens to others (p. 40)". Locus 12 (p. 40) contradicts it:
  in pose-to-pose the animator "makes the drawings concentrating on the poses … and then draws the
  inbetweens". Locus 13 (p. 40) says the timing chart tells "himself, or his assistant". Replacement: "as
  Lasseter's (1987) animator fixed the poses and marked where the in-betweens should fall, for himself or
  an assistant to draw (p. 40)". This is finding R7-3.
- **Lasseter, the other quotations** (pp. 37, 38, 40, 41, 42). All are verbatim. The P82 list "a blow, a
  twitch, a crisp order or an appraisal" matches the in-between table on pp. 37–38 ("a crisp order",
  "appraises"; text layer lines 291–339).
- **McLaren (C64, P82).** "the art of movements-that-are drawn" is verbatim (locus 11, p. 96, n. 12). The
  form "McLaren, 1957, as transcribed in Joubert-Laurencin, 2014, pp. 95–96" follows the card. APA's
  standard wording is "as cited in". Either is clear, but use one form throughout (Charlot below uses a
  third).
- **Joubert-Laurencin entry.** It lacks the volume editor. APA 7 requires "In K. ___ (Ed.), *Animating
  film theory*". The card (line 71) records that Crossref's record for the book (10.1515/9781478091950)
  gives editor Karen Redrobe, and that the run-3 triage gave "K. Beckman". Neither held file has the
  title page. Check the printed title page. The page range 85–97 is right: Crossref gives 83–97, but p.
  83 is the part title and p. 84 is blank (card line 71).
- **Frank (P82).** "extremes" (p. 3) and the Charlot quotation (p. 85) are verbatim. The ellipses are
  "…" and APA uses three spaced periods (". . ."). "the in-betweens drawn by assistants" is not quite
  the source. Frank's head animator had "assistant animators to aid him" with the extremes, and the
  in-betweens were drawn by "in-betweeners", a separate job (locus 4, p. 3). Replacement: "the
  in-betweens drawn by in-betweeners". "Jean Charlot, quoted in Frank, 2019" is a third secondary-cite
  form. APA: "(Charlot, as cited in Frank, 2019, p. 85)".
- **Chang and Ungar** (pp. 45, 46, 53, 54). All are verbatim. COURSE C64 drops "offloading" from the
  start of the quotation, which is fine.
- **Gonzalez** (pp. 29, 32). The quotation and F(1, 78) = 5.84, p < .05 are verified. "Her tasks had
  one correct answer and one user" is verified (locus 7, p. 28; m6 bullet).
- **Thomas and Calder** (pp. 209, 210, 215, 219). All are verbatim. "Fun to use" is quoted from
  participants' ratings (mean 6.3).
- **Dragicevic et al. (p. 2017).** Verified by computation. The held copy is the HAL author copy (PDF
  p. 1 is a cover sheet), and the quotation is on PDF p. 10, which is article page 9 of 10, printed p.
  2017 (my computation). Because the page is computed, not read off a printed page, look at the ACM
  version before submission.
- **May and Gamble (P86).** "helped on intermediate steps" is verified (card line 50).
- **Schulz et al. (p. 12:2), Szafir et al., Dragan et al.** All are verbatim. For Szafir, the quotation
  is on p. 362. The 33% lengthening is on p. 361, so "pp. 361–362" covers both. Dragan's "p. 1" and "p.
  4" are PDF pages of an unpaginated RSS paper; APA prefers a section locator ("Section III") when there
  are no printed pages.
- **Takayama et al.** The keyword-match null and "5.69 against 5.20 on a 1–7 scale" are verified (locus
  10, locus 11; the 1–7 scale is in the text layer, readorder lines 585 and 591). "p. 74" is computed
  from PDF p. 6, since the paper prints no page numbers (69 + 5; my computation). COURSE C111 renders
  "keyword match in the participant's descriptions" as "correct readings", which is a little stronger
  than the measure. PAPER P88 says it right.

### Perception, attention and cognition (C68–70; PAPER §3.3 and §5.2)

- **Zacks et al.** "as texts and as films" (p. 282) is verbatim (text layer line 953, PDF p. 10 = p.
  282). The source attributes that result to Brewer and Dupree (1983) and Lichtenstein and Brewer (1980),
  in script and schema research. "Zacks et al. … report similar results" is accurate as reporting, but
  the result is not Zacks et al.'s own. "Zacks & Tversky, 2003, as cited in Zacks et al., 2007" is
  correct APA secondary form and correct in substance (text layer lines 674–690, p. 279). PAPER P140
  (P4b support), "information just before an event boundary can be recalled less well afterwards", uses
  locus 21. That locus concerns a time shift in narrative text and is Speer and Zacks (2005) as reported
  (p. 283). Narrow it: "in narrative text, information just before a time shift was recalled less well
  (Speer & Zacks, 2005, as cited in Zacks et al., 2007)".
- **Wolfe** (pp. 1069, 1074). Both are verbatim (loci 7, 21). COURSE drops "In any case," from the start
  of the second quotation, which is fine.
- **Zindulka et al.** "37.7%" is the Table 3 cell for an AI idea written up by the participant. It is
  model-based and below the 50% guessing baseline (locus 21). "A week after" is verified (card line 30).
  "systematically overestimated their performance" (p. 3) is verbatim. Version: the held copy is arXiv
  v2 in CHI format. The reference names the CHI '26 proceedings (Crossref pp. 1–22). Page 3 is very
  likely the same in both, but no one has seen the version of record.
- **Kahneman and Klein** (pp. 520, 522, 524). All three are verbatim. The case of "Two conditions"
  changes at the start of the quotation, which APA allows.

### Human factors (C74; PAPER P26, P138, P175)

- **Parasuraman and Manzey (C74).** Most of the paraphrase is verified against the card: experience of
  failures against information alone (loci 26–27); instructions and prompts to verify (loci 23–24);
  sampling every parameter and still erring (card line 43: Bahner, Elepfandt and Manzey; Manzey,
  Reichenbach and Onnasch; Reichenbach et al.). One part is stretched. "Both arise when attention shifts
  away … under multiple-task load (p. 381)": locus 1 on p. 381 states the multiple-task condition for
  complacency only. The integration of the two is the authors' later model (pp. 402–404). Replacement:
  "argue that both reflect a shift of attention away from what an aid handles; complacency appears under
  multiple-task load (p. 381)".
- **Bo et al. (C74).** N = 397 is the card writer's sum (99 + 100 + 98 + 100). The authors recruited
  400 and excluded 3 (§4.1, p. 7). The figure is right, but it is derived. The held copy is arXiv v3 in
  the CHI template, and the reference is the CHI '25 proceedings. "None raised accuracy on either task"
  and the LSAT confidence result are verified (card line 75).

### Analysis and Synthesis (COURSE C80–113; PAPER §3.3, §5, §7.1–7.3)

- **Cavez et al.** 49.6% against 20% chance, p. 15, is verbatim (locus 11).
- **Gomez et al., Konopka and Wiesche, Krämer et al. (C107, P159).** The sentence reads "Other studies
  found [that] persona[,] apology [and anthropomorphic cues] raised ratings but not reliance or accuracy,
  and several manipulations were not perceived". The cards say:
  - Gomez: the persona "changed none of liking, trust, satisfaction, confidence, WoA or accuracy"
    (hand-check);
  - Krämer: the cues "neither influenced the intention to use the chatbot nor the trust in it", and use
    intention fell (β = −.12) (hand-check);
  - Konopka: only here did a scripted apology raise rated trust without a detectable rise in continued
    use (hand-check).

  So "raised ratings" holds for one study of three. This is finding R7-2. Replacement: "Other
  manipulations of manner moved little: a prompted persona changed neither ratings nor accuracy (Gomez et
  al., 2024), anthropomorphic cues left trust unchanged and lowered intention to use (Krämer et al.,
  2025), and a scripted apology raised rated trust without raising continued use (Konopka & Wiesche,
  2026); in two of the three the manipulation was only partly perceived."
- **Pak et al.** The quotation is verbatim, but it is **wrongly paged** for the version cited. "p. 2" is
  page 2 of the authors' in-press manuscript (card object_read and Loci note: "they are not the pages of
  the version of record (Ergonomics 68(10), 1735–1745), which I have not seen"). The reference lists the
  version of record. Give the version-of-record page (the abstract, so p. 1735, once seen), or cite the
  accepted manuscript. SKELETON 3.6 is also inconsistent with the drafts. It describes Pak as
  "politeness left discrimination flat … (A′ .79 vs .80)", while both drafts, correctly following the
  abstract (locus 2), say the polite arm showed "modestly higher sensitivity". The card prints A′ .79
  against .80 with t = 3.37. The drafts follow the source, so only SKELETON needs fixing.
- **Zhang and Abdullah (C107, P159).** "r = .18 to .24" is verified (.24, .18, .19; Tables 4, 7 and
  10). "Expert-benchmarked" is as corrected at check.
- **Knor et al. (C109).** N = 1,417 is verified. The six points are "6 percentage points" (locus 11, p.
  7). The source cited "two trusted public broadcasters" (ZDF and Tagesschau), not "a trusted
  broadcaster". Replacement: "and citing two trusted public broadcasters lowered it by 6 percentage
  points". Italicize *N*.
- **Rauchfleisch and Jungherr.** "Roughly halved" (locus 1), "practically equivalent" (locus 1) and
  "98% to 99%" (locus 8) are all verified.
- **Manzini et al.** "The labeller is often the interested party" is the hand-check's own gloss
  ("argument only"). It is supported as argument, not as a finding.
- **Frank (C113, P171).** "Many hands" is fair against the Charlot locus and the card. COURSE puts
  "animator" in quotation marks as a scare quote, not a quotation, which is fine.
- **Tan et al. §5.5.** The quotation is verbatim, minus its opening "deliberately". The card gives PDF p.
  13 of the arXiv v1 text. APA asks for a page or section; "§5.5" works, but write "Section 5.5" in APA.
- **Lewis et al. (P102, P171), Wallat et al. (P102).** Verified (Lewis p. 8, locus 7; Wallat, card
  hand-check: post hoc citation). Wallat was read as arXiv v1, whose title differs ("… in RAG
  Attributions"). The reference names the ICTIR version of record (Crossref pp. 22–32). The claim is
  general enough to survive, but the version read is not the version cited.
- **Hoerl (P171), "p. 690".** The held copy is the 2012 Early View layout, and the quotation is on EV p.
  15. Pages 676–702 run 27 pages, the same as EV pp. 1–27, so EV p. 15 maps to p. 690 (my computation).
  The card's hand-check asks for the mapping to be checked against the 2015 issue before submission.
  It has not been checked.
- **Pinhanez (p. 31).** Computed from copy p. 5 (27 + 4). It is consistent with Crossref's 27–38.
- **Zhang and Davis (p. 1).** Verbatim (abstract). Read from arXiv v1. The reference is UIST '26, and
  Crossref confirms pp. 1–19.
- **Kurian (P121).** The gloss "chose Disney techniques through what children can perceive at each stage
  of development" fits the card (Piaget's stages, the six scaffolds). Read from the arXiv submitted
  version, not the Elsevier version of record. No quotation is used, so this is acceptable.
- **May, Dean and Barnard (P26, P94).** This is finding R7-1. The card's locus 7 (p. 332) reads: "May and
  Barnard (1995) argued that to transfer the craft knowledge from cinematography to interface design
  economically, an intermediate psychological account was needed". The drafts write "May, Dean and
  Barnard (2003) argued …" in both places. Replacement for P94: "May and Barnard (1995, as cited in May
  et al., 2003) argued that a craft reaches interface design 'economically' only through 'an
  intermediate psychological account' of what it does to the receiver (p. 332)." Replacement for P26:
  "… as May et al. (2003) argue such transfer requires". The 2003 paper restates and applies the
  argument, so citing it for the requirement is fine.

### Implications, Table 2, propositions (C117–141; PAPER §6)

- **Poornikoo and Øvergård.** "First two levels" is verified: existence and direction, Table 1, p. 428
  (card lines 38, 56). The year is 2024, matching the published issue 25(4).
- **Schilke and Reimann.** "people who disclosed using AI were trusted less" is verified (locus 1).
- **COURSE Table 2 against PAPER §6.** The same propositions are stated with different fail conditions
  and terms:
  - P6: COURSE says it fails if "no difference"; PAPER says "the gains are equal or smaller". Under
    COURSE's wording a reversed effect does not refute P6. Use PAPER's wording in both.
  - P2a: COURSE says "beats a bare label and an explanation"; PAPER says "a bare seat label or an
    explanation of the model; a false label is believed". The false-label clause is a proposition in
    PAPER and only a measure in COURSE.
  - P2b, P4b, P4c: the support columns differ (COURSE "untested"; PAPER adds Zindulka, Zacks and Bo).
    That is defensible, since PAPER is fuller, but SKELETON's P3a support ("one null, one untested
    preference") appears in neither draft, which both say "untested".
- **Table 1 differs between versions.** In the action column's design-move row, COURSE (line 98) says
  "commitments may follow a first provisional output", and PAPER (line 116) says "the key's note travels
  to the counterpart". One model should have one Table 1. PAPER's three-part move (P104) contains both,
  so include both in both tables.

### Connection to Research Agenda / First test (C146–152; PAPER §7.4)

- **Proposal quotations.** All five are verbatim in `~/Downloads/PHD1750 Paper Proposal v2.pdf`
  (Preliminary Position; Methods). Three notes.
  1. The proposal's fail condition reads "the benefit may be attributed to something rather than
     segmentation". "Something rather than" looks like a slip for "something other than". It is quoted
     exactly, so APA asks for "[sic]" or a paraphrase. It is Roger's own sentence, so the choice is his.
  2. Both drafts italicize *decision spaces* inside the quotation. The text layer cannot show whether
     the proposal italicizes it. If it does not, add "[emphasis added]".
  3. The quoted proposal is the Spaces proposal v2. COURSE Note 13 flags that the course's proposal of
     record (6 Oct, on the Desktop as `Hunt_PHD1750_Paper_Proposal.md`) is the DIAL re-coding, a
     different document. I confirm that file is the DIAL proposal ("Algorithmacy as a Human Factors
     Problem: Re-coding Digitally Induced Altered States", dated October 6, 2026). The citation "my
     course proposal (Hunt, 2026d)" (C148, P175) is therefore inaccurate until Roger settles which
     proposal the instructor approved.
- **PAPER cross-reference error (P175).** "Three checks follow from Sections 3 and 7.1". The
  Parasuraman and Manzey check ("participants who sampled every source still followed wrong advice") is
  in neither Section 3 nor Section 7.1. In PAPER, Parasuraman appears only in the relevance statement,
  P4a and §7.4. COURSE has the source paragraph (C74); PAPER does not. Either change it to "Three checks
  follow: …" or move the HF paragraph into PAPER §3.
- **H1–H4 ↔ P labels.** These are consistent across versions (H2 = P5b, H3 = P5a, H4 = P4c). The terms
  are "manner arm" in COURSE and "manner condition" in PAPER. That is consistent within each document,
  so it is acceptable.

### Conclusion and AI statements

- The novelty sentences in both drafts are identical and carry the owed-Lachman note. The Lachman
  folder holds only openalex.json (no text). That confirms the item is still owed.
- **PAPER declaration (P187).** T&F P1 requires "the full name of the tool used (with version number),
  how it was used and the reason for use". The statement has the tool, the versions and the uses, but
  no reason for use. T&F P2 also asks that the declaration take "full responsibility for the integrity
  of the whole content, including accuracy of references". Add both.
- **PAPER §1.1 (P50).** "every quotation and number checked against the source text by a second reader
  and by me". As of today the second-reader checks are the card verifiers'. The "by me" check, Roger's,
  has not happened, and this audit found misattributions the card checks did not catch at the draft
  stage. The sentence is false as written. Replacement until Roger has checked: "with every quotation
  and number checked against the source text by a second reader". The "238 sources" figure equals the
  card count (238 files in `library/cards`). "Each read in full where a copy could be obtained" is not
  true of every card: Ananny and Crawford and Vaithilingam et al. are abstract only, and Kurian was read
  from a preprint.

### Notes numbering

- **COURSE:** anchors run 1–11 and 13 in order. Note 12 has no anchor, which is fine for a general note.
- **PAPER:** Note 12 is anchored in §2 (P56), between Notes 6 and 7, so the notes are out of order.
  Note 11 has no anchor. Renumber, or anchor Note 11 at §1.1. All the notes are removed before
  submission in any case.

## 4. Part 2: research gaps (my lens: sources needed to make the citations honest)

None of these is a new literature. Each is a source the drafts already lean on at second hand, so
reading it would change a citation's form or a claim's strength.

| Work | Why it is needed | What it would change | Status |
|---|---|---|---|
| Thomas, F., & Johnston, O. (1981). *Disney animation: The illusion of life*. Abbeville. | Staging, anticipation, "the change must come before, or after", and the in-between table are Lasseter quoting [26] | Lets the drafts cite the craft directly instead of "as cited in Lasseter" | Named in Lasseter's reference list (card Caution). *Unverified — check*; a `thomas1981illusion` card exists but I did not read it this task |
| May, J., & Barnard, P. J. (1995) | The "intermediate psychological account" argument is theirs (May et al., 2003, p. 332) | Fixes the attribution in the relevance statement and §5.1 | Named in May et al. (2003), locus 7. *Unverified — check* |
| Whitaker, H., & Halas, J. (1981). *Timing for animation*. Focal | "depend entirely on the spacing of the poses" is Lasseter citing [30] | Citation form only | Named in Lasseter's reference list (card verifier). *Unverified — check* |
| Brewer & Dupree (1983); Lichtenstein & Brewer (1980) | The "as texts and as films" comparison is theirs, as Zacks et al. report (p. 282) | Whether the text/film equivalence argument in §3.3 rests on script research rather than on EST | Named in Zacks et al., p. 282 (text layer line 953). *Unverified — check* |
| Silvio (2019); Saenger (1997) | Cited as read; not read | Either read them or use the "as cited in" form | Metadata verified (Crossref) |
| Rayner, Fischer & Pollatsek (1998) | Owed; the proposal's first citation | Already known | Metadata verified against stored crossref.json (*Vision Research* 38(8), 1129–1144); no text held |
| Pak et al. (2025), version of record | The quotation page | Page locator | Crossref verified 68(10), 1735–1745 |

## 5. Part 3: prose, only where it hides a citation or consistency problem

1. **"manner" against "character" in COURSE.** COURSE C105 says "The placement rule therefore has to be
   stated over manner, not over character". The rule as COURSE itself states it (C86) reads "not on the
   character's manner". PAPER P98 has the corrected form. Replacement for COURSE C86: "and not on the
   system's manner: its pace, warmth or apparent thought."
2. **Label terms (Banana Rule).** The two drafts use six names for two or three things: "seat label"
   (C109, never defined in COURSE), "bare label" (C130), "bare seat label" (P130), "AI-identity label"
   (C109, P130), "disclosing label" (P130) and "generic disclaimers" (C109, P130, for Knor's stimulus).
   Fix two names and use only those: **identity label** (says an AI produced it) and **disclosing
   label** (says whose instruction or interest placed the item). Keep "disclaimer" for Knor's stimulus
   only.
3. **"source".** The word names the party that produced a determination (Table 1, "the source of a
   determination"; abstract, "staging with labelled sources") and also the citations a chatbot shows (Cho
   and Lim, Knor, Wallat). In the abstract, "staging with labelled sources" reads as citation layout.
   Replacement: "staging with a label of whose instruction or interest produced each determination".
4. **Spelling.** COURSE must be American throughout. It has "behaviour" (C80), "labeller" (C109) and
   "labelled" (C131, Table 2). Replace them with "behavior", "labeler" and "labeled". PAPER mixes
   "behavior" (P74) and "modeled" (P88) with "labelled" (P20, P132), "labeller" (P161), "anonymised"
   (P16) and "anonymize" (P196). It will be converted to British at copyedit anyway, but convert it in
   one pass.

## 6. Findings, most damaging first

**R7-1. Misattribution: May and Barnard (1995) argued what the drafts give to May, Dean and Barnard
(2003).** PAPER, relevance statement (line 26), "as May, Dean and Barnard (2003) argued such transfer
requires"; §5.1 (line 94), "May, Dean and Barnard (2003) argued that a craft reaches interface design
'economically' only through 'an intermediate psychological account'". The source's own sentence on p.
332 (card `may2003using`, locus 7) says: "May and Barnard (1995) argued …". This sentence carries the
paper's transfer warrant in the TIES relevance statement, so a referee reads it first.

**R7-2. A grouped citation says three studies found something only one found.** COURSE line 107, PAPER
line 159: "Other studies found persona[,] apology [and anthropomorphic cues] raised ratings but not
reliance or accuracy … (Gomez et al., 2024; Konopka & Wiesche, 2026; Krämer et al., 2025)". In Gomez the
persona changed no rating. In Krämer the cues changed no trust, and use intention fell. Only Konopka's
apology raised rated trust. Replacement in §3.

**R7-3. Lasseter is cited for the opposite of what p. 40 says.** COURSE line 88: "as Lasseter's (1987)
animator drew the poses and left the in-betweens to others (p. 40)". Lasseter, p. 40: the animator
"makes the drawings concentrating on the poses … and then draws the inbetweens", and the timing chart
is for "himself, or his assistant". The action move's analogy (a person who fixes keys and leaves the
rest to an agent) survives on Frank, p. 3, and on Lasseter's computer in-betweener (pp. 40–41), not on
this sentence.

**R7-4. The model's cognition move is a move Roger's cited post rejects, while PAPER says every move
passes that post's test.** PAPER line 121: "Each move passes the test Hunt (2026b) set … the cognition
move changes when and how the rule changes rather than asking the person to read change logs". Hunt
(2026b), line 142 of the published post, lists "issuing change alerts" among the moves that "address
legibility without shifting structural dynamics". The cue half of the move is a change alert. COURSE
avoids the explicit claim but cites the same post (line 54) for the same principle.

**R7-5. PAPER §1.1 claims a check that has not happened.** Line 50: "every quotation and number checked
against the source text by a second reader and by me". The author's check is still to come (CHANGES F:
"Not yet run: the `auditing-citations` skill on the whole draft; Roger's read-aloud"). R7-1 to R7-3 show
the claim is not yet true.

**R7-6. Quotation pages taken from versions other than the one cited.** Pak et al. "p. 2" (COURSE 107,
PAPER 159) is a manuscript page; the version of record is pp. 1735–1745. Hoerl "p. 690" (PAPER 171) is
computed from Early View p. 15 and not yet checked. Tan (arXiv v1), Zindulka (arXiv v2), Bo (arXiv v3),
Zhang and Davis (arXiv v1) and Wallat (arXiv v1, different title) were all read as preprints while the
references name the proceedings. Pak is the only certain mismatch. The others need a look at the version
of record, or a reference that names the preprint read.

**R7-7. Unread works cited as read: Silvio (2019), Saenger (1997), and the Thomas and Johnston passages
given to Lasseter.** COURSE 42, 58, 64; PAPER 44, 66, 82, 84. APA 7 (8.6) requires "as cited in". The
cards' own Cautions ask for this (`lasseter1987principles`, Caution 3; D5).

**R7-8. A cross-reference points to sections that do not hold the source.** PAPER line 175: "Three
checks follow from Sections 3 and 7.1". The Parasuraman and Manzey check comes from neither section.

**R7-9. The two drafts state the same proposition and the same table differently.** P6's fail
condition (COURSE 139, "no difference"; PAPER 148, "equal or smaller"); P2a's wording (COURSE 130,
PAPER 130); the Table 1 action-column design move (COURSE 98, PAPER 116); the Cho and Lim trust result
(COURSE 109, "moved attention without moving trust"; PAPER 66, "trust ratings did not differ").

**R7-10. Narrower misstatements of single sources.** These are, in order:
- Bhat's "typed out in real time" (C62, P70): it was a simulated 2–3 s-per-sentence delay.
- Maeda and Stark's "this fact" glossed as labor (P70).
- Frank's in-betweens drawn by "assistants" (P82).
- Knor's "a trusted broadcaster … about six points" (C109): it was two broadcasters and 6 percentage
  points.
- Farmer and Harding without the AI/human comparison (P34).
- Parasuraman's p. 381 multiple-task clause applied to bias as well as complacency (C74).
- Parasuraman cited for "confident without growing accurate" (C46).
- Zacks's locus 21 generalized from a time shift in text to any boundary (P140).
- Takayama's "keyword match" rendered as "correct readings" (C111).

**R7-11. APA 7 in-text form.**
- First citations of three-author works are written out in full: Weinmann et al. (C30, P32; Roger's
  sentence); Schotter et al. (C58, P66); Bo et al. (C74); Pak et al. (C107, P159); May et al. (P26,
  P94); Schulz et al., Takayama et al., Szafir et al., Dragan et al. (P88); Dragan et al. again (P167).
  COURSE itself uses "Takayama et al." at line 111, so it is inconsistent as well as non-APA.
- The two first-author Starks need initials (D. Stark, C40, P42, P56). Maeda and Stark need none (P70,
  P98).
- Statistical symbols must be italic: *F*, *p*, *r*, *N*, *M* (C64, C107, C109; P86).
- The serial comma is required throughout COURSE, including the heading "Attention, Reliance and
  Calibration" (C72).
- Same-year self-citation letters must start at a.
- Use one secondary-citation wording ("as cited in"), not three ("as cited in", "as transcribed in",
  "quoted in").

**R7-12. APA 7 reference form.**
- Zhang and Abdullah: "*16*(8), Article 1269".
- Schulz et al.: drop "1–22" after "Article 12".
- Bhat: "In *Proceedings of the 30th International Conference on Intelligent User Interfaces*" (Crossref
  container title).
- Tan et al.: add "(pp. 1–17)" (Crossref).
- Joubert-Laurencin: add the volume editor (check the title page: Crossref gives Karen Redrobe).
- Vaithilingam et al.: add the DOI or URL.
- Hunt (2026d): add a date (COURSE Note 13).

**R7-13. APA student-paper and table form (COURSE).**
- Table captions are on one line with a period ("**Table 1.** The animator's model …"). APA 7 puts
  "**Table 1**" in bold on one line and the title in italic title case on the next: *The Animator's
  Model of DXD, by Course Heading*.
- Neither table has a table note. Table 1 uses abbreviations and terms the reader needs explained
  ("keys", "in-betweens").
- The title page and first-page items are as listed in §3.

**R7-14. TIES anonymity and declaration (PAPER).**
- "An earlier proposal of mine" (P66) and "my course proposal" (P175) self-identify. T&F P5 asks for
  third-person self-citation or "[author(s)]" placeholders.
- The Hunt 2026b reference carries the author's Substack URL and name.
- The Hunt 2026d reference names "PHD1750" and Bentley University.
- "available from the author" (P50) needs anonymizing.
- The AI declaration lacks the "reason for use" that T&F P1 requires.
- T&F wants tables on individual pages with captions at submission.

PAPER Note 6 already covers part of this. The first-person self-references are not in that note.

**R7-15. Spelling and note numbering.** COURSE has British forms (§5, item 4), and PAPER's notes are out
of order (§3).

## 7. Closing

**The biggest genuine strength.** The quotation base is unusually clean. I checked 92 quotations and
numbers. Every quoted string I could find was verbatim on the page the card gives. The card system's
locators, version notes and computed-page warnings let me find each one in minutes and catch the
version problems. The errors I found are attribution and paraphrase errors, not altered words.

**The one thing only the author can supply.** Roger has to decide which course proposal Professor
Ericson approved for this paper (COURSE Note 13), and correct the cognition move or the Hunt (2026b)
claim (R7-4). Both concern his own documents, and no source card can settle them.

### Word counts (item 6)

I counted with a short script: whitespace tokens, after removing Markdown symbols, the HTML comment,
struck text (`~~…~~`), `[DRAFTED]` markers, `[Note n]` anchors and `[NEEDS: …]` text; marked edits are
kept as their new words. The script lives at
`/private/tmp/claude-501/s/308960743813/scratchpad/wc/wc.py`.

COURSE_v2: body text with tables, table captions, notes, references, title page, the AI statement and
subheadings excluded.

| Section | Words (clean) | Words with markers |
|---|---|---|
| Introduction | 759 | 788 |
| Relevant Theoretical Foundations | 1,228 | 1,248 |
| Analysis and Synthesis | 1,025 | 1,048 |
| Implications | 194 | 197 |
| Connection to Research Agenda | 402 | 417 |
| Conclusion | 129 | 132 |
| **Total** | **3,737** | **3,830** |

CHANGES_v2 F reports 3,820 (Introduction 774, Foundations 1,248, Analysis 1,061, Agenda 414). That count
appears to include markers and some subheadings. My clean count is 83 words lower. At 250–300 words per
double-spaced page, 3,737 words is 12.5–15.0 pages, and at the 275 CHANGES uses it is 13.6. That is
inside the 10–15-page requirement either way, but near the top at 250 words a page. The Notes (464
words) and the AI statement (52) are outside the body.

PAPER_v2, counted as TIES counts it (everything from the title to the end of the declaration,
including headings, abstract, keywords, Table 1 and its caption, plus references; Notes for the Author
excluded):

| Part | Words |
|---|---|
| Title, abstract, keywords, relevance statement, §1–§8, declaration (clean) | 6,163 |
| of which Table 1 cells / caption / headings | 109 / 7 / 97 |
| References | 1,701 |
| **Total** | **7,864** |

CHANGES_v2 G reports 7,898 (main text 6,260 + references 1,638). Both are well under 10,000, with
about 2,100 words of room.

### TIES and course checklist (item 7)

| Requirement | Status |
|---|---|
| COURSE: six headings, in order | Pass |
| COURSE: 10–15 body pages | Pass (12.5–15.0 at 250–300 words per page) |
| COURSE: APA title page | Partial: affiliation lacks the program; instructor's name; page number; title not repeated on p. 2 |
| COURSE: APA headings | Level 1/2 correct; "Introduction" heading kept by course rule; serial comma missing |
| COURSE: APA tables | Caption form wrong; no table notes |
| COURSE: American spelling | Fails at 3 places |
| TIES: ≤ 10,000 words incl. references, tables, captions | Pass (7,864) |
| TIES: relevance statement after abstract | Pass (but R7-1 sits in it) |
| TIES: double-anonymous file | Not yet (R7-14) |
| TIES: British spelling, single quotes | Deferred to copyedit by design; current spelling mixed |
| TIES: generative-AI declaration | Partial (no reason for use) |
| TIES: reference style | [NOT FOUND] on the journal page; APA 7 assumed |

## 8. Full audit table

Abbreviations: C = COURSE_v2 line, P = PAPER_v2 line. "Card" = verified against the card's locus;
"TL" = also found in the text layer; "Own" = checked against Roger's own file. Status: **OK**
(verbatim or accurate, right page), **OK*** (right, but the page is computed or taken from another
version, see note), **Fix** (wrong or stretched; see the finding), **Form** (content right, citation form
wrong).

### 8a. Quotations

| # | Where | Quotation (opening words) | Key | Locus / page | Status | Note |
|---|---|---|---|---|---|---|
| 1 | C32, P34 | "consumers largely adhere to the goals…" | lee2006shopping | locus 4, p. 61 | OK | |
| 2 | C52, P54 | "an in-principle opaque, dynamic, mediated triad" | Hunt 2026c | ASSEMBLED l. 17, Intro ¶3 | OK (Own) | Add locator |
| 3 | C52, P54 | "I can tell you everything about the algorithm…" | Hunt 2026c | same | OK (Own) | Add locator |
| 4 | C54, P60 | "centers instead on structural interventions…" | Hunt 2026b | post l. 142 | OK (Own) | Context: R7-4 |
| 5 | C58, P66 | "the inability to regress affected comprehension negatively" | schotter2014dont | locus 2, p. 1218 | OK | |
| 6 | C62, P70 | "can be best understood as animated characters" | stark2024animation | p. 1663 | OK | |
| 7 | P70 | "animation disguises—or at least distracts from—this fact" | maeda2025anthropomorphism | p. 1663 | Fix (gloss) | R7-10; "L." not needed |
| 8 | C62, P70 | "a happy accident resulting from the underlying technology" | wu2026ainimation | PDF p. 1 | OK | |
| 9 | C62, P70 | "glorified progress bars" | wu2026ainimation | PDF p. 2 | OK | |
| 10 | C62, P70 | "no significant differences were found in perceived effectiveness" | bhat2025dynamic | p. 846 | OK | Truncated before ", bias, and learning support"; the surrounding paraphrase is R7-10 |
| 11 | C62, P70 | "log-based interaction behaviors were robust to latency" | tan2026impact | p. 2 (arXiv v1) | OK* | Version (R7-6) |
| 12 | C62, P70 | "a tunable design variable with ethical implications" | tan2026impact | p. 1 (arXiv v1) | OK* | Version |
| 13 | C64, P82 | "entirely on the spacing of the poses…" | lasseter1987principles | locus 5, p. 37 | Form | Lasseter citing Whitaker & Halas [30] |
| 14 | C64, P84 | "the presentation of an idea so it is completely and unmistakably clear" | lasseter1987principles | locus 10, p. 38 | Form | Thomas & Johnston via Lasseter (R7-7) |
| 15 | C64, P82 | "the art of movements-that-are drawn" | joubertlaurencin2014andre | locus 11, p. 96 n. 12 | OK | Secondary-cite wording |
| 16 | C64, P86 | "some of the cognitive burden of interpreting the change to the perceptual system" | chang1993animation | locus 4, p. 46 | OK | |
| 17 | C64, P86 | "only one element in each display frame" | gonzalez1996does | locus 8, p. 29 | OK | |
| 18 | C68, P78 | "a very powerful but short-lived form of guidance" | wolfe2021guided | locus 7, p. 1069 | OK | |
| 19 | C68, P78 | "it is obvious we can search effectively… pop-up ad on the webpage" | wolfe2021guided | locus 21, p. 1074 | OK | |
| 20 | C70 | "systematically overestimated their performance" | zindulka2026ai | locus 5, p. 3 (arXiv v2) | OK* | Version |
| 21 | C70, P106 | "two conditions must be satisfied for skilled intuition…" | kahneman2009conditions | locus 8, p. 520; TL ro l. 584 | OK | |
| 22 | C70, P106 | "high subjective confidence is not a good indication of validity" | kahneman2009conditions | locus 12, p. 522 | OK | |
| 23 | P106 | "rapid and unequivocal" | kahneman2009conditions | locus 24, p. 524 | OK | |
| 24 | C82, P76 | "as texts and as films" | zacks2007event | p. 282; TL ro l. 953 (PDF p. 10) | OK | Result is Brewer & Dupree's, reported |
| 25 | C88, P84 | "the change must come before, or after, the move" | lasseter1987principles | locus 17, p. 42 | Form | Thomas & Johnston via Lasseter |
| 26 | C107, P159 | "modestly higher sensitivity in detecting hallucinations…" | pak2024polite | locus 2, MS p. 2 | Fix (page) | R7-6: VoR 1735–1745 |
| 27 | C113, P167 | "sits uneasily between positive friction and potential deception" | tan2026impact | §5.5, PDF p. 13 | OK* | "deliberately manipulating" trimmed; version |
| 28 | C148 | "observing AI in operation today is analogous to reading scriptura continua" | Hunt 2026d | proposal PDF, Preliminary Position | OK (Own) | |
| 29 | C148, P175 | "perceptual boundaries within AI-generated streams… *decision spaces*" | Hunt 2026d | same | OK (Own) | Italics: check, or "[emphasis added]" |
| 30 | C148 | "would serve three functions: 1) providing a visual target…" | Hunt 2026d | same | OK (Own) | |
| 31 | C150, P175 | "breaks at decision units will cause fixations and regressions to those points" | Hunt 2026d | proposal PDF, Methods | OK (Own) | |
| 32 | C150, P175 | "If arbitrary breaks yield similar improvements… something rather than segmentation." | Hunt 2026d | same | OK (Own) | Likely slip in source; [sic] is Roger's call |
| 33 | P58 | "intent specifications" | leveson2000intent | title | OK | |
| 34 | P82 | "extremes," | frank2019frame | locus 4, p. 3 | OK | In-betweeners, not assistants (R7-10) |
| 35 | P82 | "manipulated by so many hands … than by any single human being" | frank2019frame | locus 15, p. 85 | OK | Ellipsis form; "as cited in" form |
| 36 | P84 | "plans his actions, figures out just what drawings…" | lasseter1987principles | locus 12, p. 40 | OK | |
| 37 | P84 | "shoot in the wrong direction just before (or just after)…" | lasseter1987principles | locus 15, p. 41 | OK | |
| 38 | P84 | "exactly as one would pose-to-pose hand drawn animation" | lasseter1987principles | locus 14, p. 40 | OK | |
| 39 | P84 | "to expect it before it actually occurs" | lasseter1987principles | locus 8, p. 38 | Form | Ends on [26] |
| 40 | P86 | "is not immediately clear" | chang1993animation | locus 1, p. 45 | OK | |
| 41 | P86 | "it may not be obvious just what has changed…" | thomas2001applying | locus 6, p. 209 | OK | |
| 42 | P86 | "no significant difference in execution time between the four feedback conditions" | thomas2001applying | locus 11, p. 215 | OK | |
| 43 | P86 | "fun to use" | thomas2001applying | locus 14, p. 219 | OK | |
| 44 | P86 | "that may not necessarily transfer to interaction design" | dragicevic2011temporal | locus 10; PDF p. 10 → p. 2017 | OK* | Page computed (HAL cover page) |
| 45 | P88 | "were not verified scientifically" | schulz2019animation | locus 2, p. 12:2 | OK | |
| 46 | P88 | "was not found to be a significant predictor of keyword match" | takayama2011expressing | locus 10, PDF p. 6 → p. 74 | OK* | Page computed |
| 47 | P88 | "significantly lowered composite scores for several primitives" | szafir2014communication | locus 11, p. 362 | OK | Cited pp. 361–362 to include the 33% |
| 48 | P88 | "will not only be wrong, but will be confidently wrong" | dragan2014analysis | locus 8, PDF p. 4 | OK | Unpaginated; use "Section III" |
| 49 | P94 | "economically" / "an intermediate psychological account" | may2003using | locus 7, p. 332 | Fix | R7-1: May & Barnard (1995) |
| 50 | P98 | "The appeal and charisma of the animated character…" | stark2024animation | p. 1666 | OK | |
| 51 | P98 | "technical guardrails are needed to prevent excessive animation…" | maeda2025anthropomorphism | p. 1670 | OK | |
| 52 | P102 | "might interpret its motion as a shrug of apathy" | lewis2026invisible | locus 7, p. 8 | OK | |
| 53 | P104 | "the individual human user interacting with the system" | stark2024animation | p. 1667 | OK | |
| 54 | P104 | "if the change is committed, but with a telltale corner…" | thomas2001applying | locus 9, p. 210 | OK | |
| 55 | P104 | "specify different types of narrative constraints… intervening prose" | zhang2026narrative | locus 1, p. 1 (arXiv v1) | OK* | Version |
| 56 | P104 | "an important action such as charging a credit card" | pinhanez2017design | locus 11, p. 31 (copy p. 5) | OK* | Page computed |
| 57 | P104 | "one more chance for the user to change her mind" | pinhanez2017design | same | OK* | |
| 58 | P106 | "remote users often will initiate actions" | chang1993animation | locus 16, p. 54 | OK | |
| 59 | P167 | "tricks the observer into believing that the robot is not moving towards its actual goal" | dragan2014analysis | locus 2, PDF p. 1 | OK | |
| 60 | P171 | "does nothing to show that the appearance of it at normal speed must be illusory" | hoerl2015seeing | locus 10, EV p. 15 → p. 690 | OK* | Mapping unchecked (R7-6) |

### 8b. Numbers and statistics

| # | Where | Number | Key | Source | Status | Note |
|---|---|---|---|---|---|---|
| 61 | C58, P66 | 36 adults; four ways | park2024effect | loci 2, 16 | OK | |
| 62 | C58, P66 | Tables 11–13 (bottom origin) | park2024effect | card lines 42, 53 | OK | Stats errors flagged in Note 8 |
| 63 | C58, P66 | 0.96 s; 15.65 s | cho2026how | Table 5 (card l. 39) | OK | |
| 64 | P66 | trust did not differ | cho2026how | F(2.67, 58.8) = 0.79, p = .493 | OK | Not equivalence |
| 65 | C64, P86 | F(1, 78) = 5.84, p < .05 (pp. 29, 32) | gonzalez1996does | locus 9, p. 32 | OK | Italicize |
| 66 | C70 | 37.7%, model-based, below chance; a week | zindulka2026ai | Table 3; locus 9, 21; l. 30 | OK | |
| 67 | C74 | 397 people | bo2025to | 400 − 3 (card computation) | OK* | Derived |
| 68 | C74 | no intervention raised accuracy; confidence after wrong reliance | bo2025to | card l. 75 | OK | |
| 69 | C74 | p. 381, multiple-task load | parasuraman2010complacency | locus 1 | Fix | Complacency only (R7-10) |
| 70 | C86, P96 | 49.6% vs 20% chance, p. 15 | cavez2026tellimation | locus 11 | OK | |
| 71 | C107, P159 | r = .18 to .24 | zhang2026ai | Tables 4, 7, 10 | OK | Italicize r |
| 72 | C109 | N = 1,417 | knor2026determinants | card l. 54 | OK | Italicize N |
| 73 | C109 | "about six points"; "a trusted broadcaster" | knor2026determinants | locus 11, p. 7 | Fix | 6 percentage points; two broadcasters |
| 74 | C109, P130 | roughly halved | rauchfleisch2026toward | locus 1 | OK | |
| 75 | C109 | 98% to 99% | rauchfleisch2026toward | locus 8, p. 6 | OK | |
| 76 | C111, P88 | 5.69 vs 5.20, 1–7 scale, p. 74 | takayama2011expressing | locus 11; TL ro l. 585, 591 | OK* | Page computed |
| 77 | P88 | lengthened each flight (33%) | szafir2014communication | locus 6, p. 361 | OK | |
| 78 | P88 | preferred, p. 363 | szafir2014communication | locus 13 | OK | |
| 79 | C117, P26, P125 | first two levels of predictive power | poornikoo2023model | p. 422, Table 1 p. 428 | OK | |
| 80 | P20, P125 | twelve propositions | — | §6 count | OK | |
| 81 | P50 | 238 sources | library/cards | 238 files | OK | "each read in full" not true of all (R7-5) |
| 82 | P86 | helped on intermediate steps | may2014collocating | card l. 50 | OK | |
| 83 | P104 | "before nine"; C88 "under thirty dollars, before nine" | — | Roger's case (COURSE_PAPER l. 94) | OK | Not a source quotation |

### 8c. Paraphrased claims carrying a specific finding

| # | Where | Claim | Key | Status | Note |
|---|---|---|---|---|---|
| 84 | C62, P70 | typed out "in real time" | bhat2025dynamic | Fix | Simulated typing delay |
| 85 | C62, P70 | slower replies rated more thoughtful | tan2026impact | OK | Card l. 43, 48 |
| 86 | C62, P70 | process animation raised rated performance, no persona | garciagarcia2018seeing | OK | |
| 87 | C88 | animator "left the in-betweens to others (p. 40)" | lasseter1987principles | Fix | R7-3 |
| 88 | C107, P159 | persona/apology/cues "raised ratings" (3 studies) | gomez2024how; kramer2025my; konopka2026explainability | Fix | R7-2 |
| 89 | P34 | profit motive lowered willingness to pay | farmer2026artificial | Fix | Comparison with human agent omitted |
| 90 | P82 | in-betweens drawn by assistants | frank2019frame | Fix | In-betweeners |
| 91 | P121 | each move passes Hunt (2026b)'s test | Hunt 2026b | Fix | R7-4 |
| 92 | P140 | recall before an event boundary | zacks2007event | Fix | Time shift in text; Speer & Zacks (2005) |

### 8d. Reference entries (metadata)

| Entry | Checked against | Status |
|---|---|---|
| Ananny & Crawford 2018; Burrell 2016; D. Stark & Vanden Broeck 2024; Johnson et al. 2012; Weinmann et al. 2016; Silvio 2019; Frank 2019; Joubert-Laurencin 2014 | Crossref, live, this session | Verified. Joubert-Laurencin lacks editor; Crossref pages 83–97 against cited 85–97, explained by the card |
| García García et al. 2021; Farmer & Harding 2026; Pak et al. 2025; Hoerl 2015; Tan et al. 2026; Maeda & Stark 2025; Zhang & Abdullah 2026 | Crossref, live | Verified. Tan lacks pp. 1–17; Zhang & Abdullah needs "Article" |
| Zhang & Davis 2026; Wallat et al. 2025; Bhat 2025; Pinhanez 2017; Krämer et al. 2025; Zindulka et al. 2026; Kurian 2025; Konopka & Wiesche 2026; Bo et al. 2025 | Crossref, live | Verified. Bhat container lacks "Proceedings of the" |
| Saenger 1997; Rayner et al. 1998 (owed, not cited) | Stored crossref.json | Verified |
| All other entries | Card frontmatter, S6 against stored crossref.json (not re-fetched) | Match card APA lines exactly |
| Cavez 2026; Rauchfleisch & Jungherr 2026; Wu & Masson 2026; Lewis et al. 2026 | Card (DataCite/arXiv record) | Verified on card; Lewis has no version |
| Vaithilingam et al. 2025 | Card (abstract only) | No DOI/URL in entry |
| Hunt 2026b, 2026c, 2026d | Own files | Exist; letters must be a–c; 2026d undated; anonymize for TIES |

### 8e. Both-direction citation resolution

Every in-text author-year citation in both drafts has a reference entry, and every reference entry is
cited in the body (Notes for the Author excluded). I read every citation, and a crude surname search
found no orphan entries. The only works named without an entry are secondary citations by design
(McLaren 1957; Zacks & Tversky 2003; Charlot) and Thomas and Johnston (named without a year, which is
R7-7). The Notes for the Author cite works with no entry (Rayner et al. 1998; Lachman 1997;
`bartosiak2026toward`), and the notes come out before submission.
