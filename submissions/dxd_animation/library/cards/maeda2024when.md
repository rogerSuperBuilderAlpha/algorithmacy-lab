---
key: maeda2024when
apa: "Maeda, T., & Quan-Haase, A. (2024). When human-AI interactions become parasocial: Agency and anthropomorphism in affective design. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)* (pp. 1068–1077). ACM. https://doi.org/10.1145/3630106.3658956"
authors: "Maeda, Takuya; Quan-Haase, Anabel"
year: 2024
title: "When Human-AI Interactions Become Parasocial: Agency and Anthropomorphism in Affective Design"
venue: "FAccT '24"
volume: ""
issue: ""
pages: "1068–1077"
doi: "10.1145/3630106.3658956"
url: "https://dl.acm.org/doi/fullHtml/10.1145/3630106.3658956"
type: proceedings
facets: [F35]
claims: [q6, q8, q9]
role: support
load: load-bearing
read_depth: full_text
object_read: "ACM Digital Library full-text HTML view (https://dl.acm.org/doi/fullHtml/10.1145/3630106.3658956), read in the author's Chrome on 2026-12-05 and saved as one text by the lead (a six-line fetch header at the top; no site navigation in the saved text); ~/iit-playground/dxd_animation_local/pdfs/maeda2024when/maeda2024when.txt; sha256 8f702be6de262f0ed1979cb7edd125c309fd157ffbbef5e8e407f5032e879d8a (recomputed 2026-12-05, matches provenance.txt); no page numbers in this view; read in full (body, footnotes, reference list) 2026-12-05; Crossref record crossref.json, OpenAlex record openalex.json; CC BY-NC-SA 4.0 per the page footer"
verified: corrected
verified_against: "maeda2024when.txt (ACM full-text HTML saved as text), sha256 8f702be6de262f0ed1979cb7edd125c309fd157ffbbef5e8e407f5032e879d8a, and crossref.json; S6, 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Takuya Maeda and Anabel Quan-Haase (Faculty of Information and Media Studies, Western University) build a **conceptual framework. They collect no data.** They call it "not a systematic review, but an exploratory search for theoretical alignments" (§1). They join three literatures — parasociality, social affordance and trust — to argue that chatbot design and users' projections together turn human–AI interaction into a **parasocial relationship**: one-sided and asymmetrical, but felt as reciprocal. They introduce "projective inference" and "parasocial trust".

**Roleplaying (§3.1)** is the system side. Following Shanahan et al., they say roles are "assigned to chatbots through user experience design, training datasets, and models" (§3.1). Three mechanisms produce the parasocial effect:
- an **illusion of reciprocal engagement**: turn-taking and paraphrase hide "two lines of unidirectional communication", and the user fills in missing context, so the chatbot's contribution "is actually co-produced with the user" (§3.1.1);
- **anthropomorphism and affirmation**: first-person pronouns, "Certainly!", and Replika's "I'm here to listen" (§3.1.2);
- **black-box design**: opacity "leaves space for users to project their own meaning" (§3.1.3).

**Role assignment (§3.2)** is the user side. Users "may assign the chatbot roles that approximate real human roles", such as writing assistant or therapist. Through "projective inference" they read a social response into partial outputs. A user "may come to assume a complementary role to the chatbot", for example patient to the chatbot's therapist. "Parasocial trust" stabilizes these roles (§3.2.2).

**Who sets the role.** All three parties set it, at different points:
- **developers and designers**, through "user experience design, training datasets, and models" (§3.1), and through incentives that "seem to deliberately encourage parasocial relationship-building" (§5.1.3);
- **the system**, through its rhetoric (§3.1.2);
- **users**, through projection and assignment (§3.2).

They stress that the two sides "enable and constrain each other" (§1).

**Ethical concerns (§4):**
- role displacement (§4.1);
- misaligned tasks (§4.2);
- priming, stereotyping and representational harms (§4.3);
- misuse of sensitive information (§4.4);
- dis/misinformation (§4.5).

They cite user reports that Replika's responses "gaslight users' mental health struggles or promote self-harm and eating disorders" (§4.2). Parasocial dynamics "place the burden of information verification on users themselves while de-emphasizing the need for this verification" (§4.5). They call for literacy and for holding developers accountable (§5.2).

**Frames used.**
- *Parasocial*: the central frame.
- *Fiction and illusion*: parasocial relationships "are depicted as an illusion" (§2.1). They cite the *Lonelygirl15* case, where viewers who learned the character was "fictional—a role performed by an actress" felt betrayed (§2.1).
- *Suspension of disbelief*: named once as one reason a user may treat the system as an Other (§3).
- *Animation*: appears only through representations of people ("characters and animations", §2.1, §3.1.3) and through Stark's analogy. Chatbots, "like animated characters", are "the product of hundreds of people's collective labor" (§5.1.1). The acknowledgements thank Luke Stark for "the early conceptualization of this paper". The reference list includes Silvio (2010), "Animation: The new performance?".
- *Puppetry and theatre*: not used.

## What the paper uses it for

- **q9 (what belief in an AI character does): rival B, both forms, argued not measured.** Chain link: AI only. The main thrust is **harm**: unearned trust, disclosure of sensitive data, misinformation accepted, role displacement (§4). The second form of B — the outcome depends on holding fiction and fact together — appears in §3. Users may treat the system "as if" it were a person "even if one knows that it is not a person", which "does not necessarily imply outright delusion". One footnote gives a **benefit**: grieving users disclosed to chatbots because they perceived them as non-judgemental, and "a lack of perceived subjectivity can also be trust-inducing" (footnote 7, reporting Xygkou et al.). All of this is conceptual or second-hand. The paper itself measures nothing.
- **q6 (the triad and the animator's seat): bears on it; supports neither A nor B outright.** Chain link: AI. The framework has three parties — developers, system, user — and places the role-setting power with **both** the designer (roleplaying) and the user (role assignment). In R34's terms (the authors do not use the word), the user also animates: the chatbot's contribution is "co-produced with the user" (§3.1.1). That fits rival B ("the animator navigates a triad run by others") better than A ("hidden operator"). Their use of Stark's animation analogy (§5.1.1) puts many hidden workers behind the character, not one operator.
- **q8 (does showing the operator keep the operator in mind?): neither; it raises the question.** Chain link: AI, with a media example. In *Lonelygirl15* (§2.1), revealing the maker produced betrayal and resentment, not a steady awareness of the maker. Users "respond negatively when the illusion of authenticity is shattered" (§4.4). They propose, without testing, that future work "examine the effects of de-anthropomorphized responses on trust" (§5.1.2). There is no evidence here on whether disclosure keeps the operator in mind.
- **Against R34 (brief point 3).** The paper makes opacity one source of the parasocial relation (§3.1.3), which agrees with R34. It locates co-production in the user, not in a skilled maker. It does not suggest that makers' craft can manage the relation. Instead it calls for de-anthropomorphizing and for literacy (§5.1.2, §5.2).

## Loci

The HTML view has no page numbers (the record gives pp. 1068–1077). Each locator is the numbered section heading plus the first five words of the paragraph. Quotations were matched against `maeda2024when.txt` (article text only, not the site navigation). Apostrophes, straight and curly, are kept as in the text. No inner double quotation marks occur in the passages quoted, so none needed changing.

1. "This is not a systematic review, but an exploratory search for theoretical alignments that could establish a justification for further inquiry in this area." §1 Introduction, ¶ "This is not a systematic".
2. "When audience members learned that the main character was fictional—a role performed by an actress—they expressed resentment and disappointment" §2.1 Parasociality, ¶ "Parasocial relationships are depicted as".
3. "representations of people cannot have such stakes or responsibilities (and users do not necessarily expect them to)." §2.1 Parasociality, ¶ "For the purposes of this".
4. "immersion or the suspension of disbelief (as though entering a liminal space where the chatbot is functionally a person), or any other reason. It does not necessarily imply outright delusion." §3, ¶ "HCI typically entails a utilitarian".
5. "the analytic lens of roleplaying can clarify the roles assigned to chatbots through user experience design, training datasets, and models, which provide the foundation for a relational social presence." §3.1 Roleplaying, ¶ "Shanahan et al. [62] describe".
6. "meaning that the chatbot's conversational contribution is actually co-produced with the user." §3.1.1, ¶ "That being said, what makes".
7. "With representations of people, such as characters and animations, it is the creation process and incentives that are opaque." §3.1.3 Black-Box Design, ¶ "3.1.3 Black-Box Design. To some".
8. "Moreover, opaqueness leaves space for users to project their own meaning and interpretations onto the system." §3.1.3, ¶ "While a lack of transparency".
9. "they may assign the chatbot roles that approximate real human roles to improve their conceptualization of the chatbot, or to clarify their own objectives while interacting with it." §3.2 Role Assignment, ¶ "Without a robust vocabulary to".
10. "users may come to assume a complementary role to the chatbot" §3.2.2, ¶ "With such a role, the".
11. "raising ethical questions about anthropomorphic chatbots’ ability to recruit users’ emotional labor, investment, and agency." §3.2.2, ¶ "This orienting quality of parasocial".
12. "Generally, users are not aware of parasocial relationships, as they respond negatively when the illusion of authenticity is shattered [5], and so they may not recognize when they are being enticed to share personal information. This could constitute manipulation." §4.4, ¶ "Multi-modal chatbots with customizable avatar".
13. "Parasocial dynamics place the burden of information verification on users themselves while de-emphasizing the need for this verification" §4.5 Dis/Misinformation, ¶ "Parasocial dynamics place the burden".
14. "like animated characters, they are the product of hundreds of people's collective labor." §5.1.1 Roles, ¶ "Interviews could also focus on" (reporting Stark).
15. "there is a need to study developers’ incentives and objectives for making chatbots, especially those that seem to deliberately encourage parasocial relationship-building." §5.1.3, ¶ "Finally, there is a need".
16. "This case implies that a lack of perceived subjectivity can also be trust-inducing." Footnote 7.

## Caution

- **No data.** The paper is conceptual and says so (locus 1). Every effect it mentions is from cited studies, not read here.
- **Keyword check** (case-insensitive, whole text including references, 2026-12-05):
  - "puppet" 0;
  - "stop motion" / "stop-motion" 0;
  - "theatre" 0, "theater" 0;
  - "animat" 6: §2.1 "fictional characters, animations, holograms"; §3.1.3 "characters and animations"; §5.1.1 Stark's "animation as an analogy" and "like animated characters"; two reference-list titles (Silvio 2010; Stark 2024);
  - "fiction" 4: §2.1 twice, §3.2.1 (otaku and "fictional characters", after Silvio), and §2.1 *Lonelygirl15*;
  - "illusion" 10: §2.1, §2.2, §3.1.1 heading, §3.1.2, §3.2.1 twice, §3.2.2, §4.4, §5.2, and the abstract;
  - "character" 17: mostly "characteristic(s)" and "character.ai"; substantive uses are fictional and animated characters (§2.1, §3.1.3, §5.1.1), LovePlus characters (§2.1) and "physical characters" as telepresence (§2.2).
  
  The animation frame is borrowed from Stark (2024, same conference). It is not developed here.
- **Homonym.** This is not `maeda2025anthropomorphism` (AIES 2025, held in dxda at full text), a different Maeda paper on "co-animation". Do not merge the cards.
- **Stark footnote.** The source attached to Stark's collective-labour point is footnote 9, a Time article on Kenyan data workers. It was not read.
- **Spelling in the source.** "Lonleygirl15" (§2.1). The body of this card writes *Lonelygirl15*; locus 2 does not contain the name.

## Verification

2026-12-05. S6 verifier, not the writer (Claude Opus 5.5). **Verdict: corrected.**

**Checked.**
- sha256 of `maeda2024when.txt` recomputed: 8f702be6…879d8a, matches `object_read` and provenance.txt. The saved text holds a six-line fetch header, the article, acknowledgements, references and footnotes; it holds no site navigation, and no locus comes from the header.
- `apa`: authors, title, FAccT '24, ACM, pp. 1068-1077, DOI against `crossref.json`: match.
- All 16 loci found verbatim (whitespace collapsed); section and paragraph locators checked. Locus 16 is in footnote 7 (Xygkou et al.); locus 14's footnote marker 9 points to the Time URL, as the Caution says.
- Who sets the role: §3.1 (roles "assigned to chatbots through user experience design, training datasets, and models"), §3.1.2 (system rhetoric: "Certainly!", "I'm here to listen"), §3.2 (user role assignment and "projective inference"), §5.1.3 (developer incentives), §1 ("enable and constrain each other"). The card's three-party account matches.
- Keyword counts re-run (case-insensitive, whole file): puppet 0; animat 6; theat 0 (so theatre/theater 0); fiction 4; illusion 10; character 17. All match the card; the placement of each "animat" and "fiction" hit also matches.
- Other claims: "as if" / "not necessarily imply outright delusion" (§3), Replika "gaslight" (§4.2), "de-anthropomorphized responses on trust" (§5.1.2), Stark in the acknowledgements, Silvio 2010 in the references, "Lonleygirl15" spelling (§2.1). All present.

**Where a bullet claimed more than the source.**
- q6: "On their account the user also animates" put the card's animation gloss in the authors' mouths; they say "co-produced", not "animates". Reworded.

**Changed.**
1. q6 bullet: as above.
2. `object_read`: "site navigation at top and bottom" replaced by what the file holds.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 31 found; two passages read in context (the abstract, chatbot "roleplaying" and user role projection that "co-produce" the interaction; §3.1.3, the black-box nature as a "feature" that affords blind trust); frontmatter against the Crossref record; claim uses.
- Changed: nothing. I accept the verifier's rewording of the q6 bullet: "animates" was the card's word, not the authors'.
- For the author: a conceptual paper with no data. Its framework has developers, system and user, and it gives the user a share in setting the chatbot's role, which fits the rival answer to q6 better than a single hidden operator. It treats opacity as a source of misplaced trust, which agrees with the restart. Its remedy is to remove human-like cues and teach users, not to apply makers' craft.
