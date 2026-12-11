# chang1993animation: Animation: From Cartoons to the User Interface
- Citation: Bay-Wei Chang (Stanford) and David Ungar (Sun Microsystems Laboratories). Footers: UIST'93, November 3-5, 1993, Atlanta, Georgia. pp. 45–55. | DOI: not printed
- Read: whole text, from chang1993animation_flow.txt; OCR text layer of a scan. Pp. 49 and 52 also viewed as images.
- Length: 7,314 words in the file; about 5,900 of running text, abstract to conclusion, table included; 11 PDF pages (printed pp. 45–55)
- Kind of piece, as the paper describes itself: "The Self user interface has served as a testbed for the application of cartoon animation techniques" (p. 45)
- What its claims rest on: Thomas and Johnston [24] and Lasseter [11] for the craft; the authors' viewing of cartoons (p. 48) and building of the Self interface; user observation without numbers: "Some user testing of the animation in the Self user interface has been carried out." (p. 53)

## Section headings, in order
OCR errors kept.
- ABSTRACT (p. 45)
- 1 INTRODUCTION (p. 45)
- 2 APPLYING PRINCtPLES OF CARTOON ANIMATtON TO THE USER INTERFACE (p. 46)
  - 2.1 Solidity (p. 46)
    - 2.1.1 Solidity: Motion blur (p. 47)
    - 2.1.2 Solldl~ Arrlvafa and departures (p. 49; image: Solidity: Arrivals and departures)
  - 2.2 Exaggeration (p. 49)
    - 2.2.1 Exaggeration: Anticipation (p. 50)
  - 2.3 Reinforcement (p. 50)
    - 2.3.1 Reinforcement: Slow in and slow out (p. 50)
    - 2.3.2 Relnforeement: Area (p. 51; arcs in the table image)
    - 2.3.3 Reinforcement: Follow through (p. 51)
  - Summary Animation principles in cartoons and Self (table, p. 52)
- 3 WHY CARTOON-STYLE ANIMATION? (p. 52)
- 4 USER INTERFACES ARE NOT CARTOONS (p. 53)
- 5 lMPLEMENTATION NOTES (p. 53)
- 6 CONCLUSION (p. 54)
- ACKNOWLEDGMENTS (p. 54)
- REFERENCES (p. 54)

## What each section does
My reading.
- 1 (~1,000 words): sudden screen changes leave users to deduce what happened; cartoons do not.
- 2 (~3,100 words with the table): principles in three groups, each first in cartoons, then in the Self interface.
- 3 (~410 words): three reasons for this source over strictly realistic animation.
- 4 (~450 words): where the transfer stops.
- 5 (~500 words): colormap techniques; observations of users.
- 6 (~280 words): benefits restated; collaborative applications next.

## Move map
| Move | Made? | Where (section, page) | In the paper's words |
|---|---|---|---|
| M1 Reframe | yes | 1, p. 45 | Interfaces are built as static displays (sentence OCR-damaged), and "less thought is given to the transitions between them" (p. 45) |
| M2 Conditions | partly: the user's situation (p. 45); a shared need and medium | 3, pp. 52–53 | "User interfaces have the same need to communicate clearly and concisely" (p. 52) |
| M3 Source craft | yes; set against strictly realistic animation; theatre and stage magic cited as related [12, 13, 25] | 3, pp. 52–53 | "Three characteristics of cartoon animation explain why it can so effectively inform user interface design" (p. 52) |
| M4 Strategies | yes; from Thomas and Johnston [24] | 2, p. 46 | "The principles of animation mentioned in this section are drawn from the excellent treatise on cartoon animation" (p. 46) |
| M5 Transfer | yes | 2.1–2.3.3, pp. 46–51; table, p. 52 | "Just as in cartoons, the Self interface uses motion blur to connect the gaps that occur between fast moving objects." (p. 48) |
| M6 Status | yes | 4 and 5, p. 53 | "user interfaces are not cartoons" (p. 53); "Further study is needed to more fully determine what are the useful boundaries of animation in the user interface" (p. 53) |

## The named principles
Three groups are announced, not a count: solidity, exaggeration, reinforcement (p. 46). Their six subsections are listed above. The summary table (p. 52, read from the page image) has eight rows. Solidity: solid drawing, motion blur, dissolves. Exaggeration: anticipation, follow through. Reinforcement: slow in and slow out, arcs, follow through.

## How the transfer is done
One principle at a time within the three groups. Each subsection says what the technique does for a cartoon audience, then what the authors built in the Self interface; the table (p. 52) sets the two side by side. Roles are mapped in passing: audience to user (p. 50), cartoon objects to interface objects (p. 46); animator to interface designer is my inference from p. 53. The output is techniques implemented in one system, not propositions. Section 4 restricts them (p. 53).

## Share of the paper
Words, by hand-assigned line ranges of the reading-order file (7,290); approximate. (a) Cartoon craft account inside section 2: about 1,300 (18%). (b) Transfer inside section 2: about 1,500 plus the 280-word table (24%). (c) Everything else: about 4,200 (58%), sections 3 and 4 included.

## Prose samples
- Introduction, sentences three and four (one is OCR-damaged; two is split across the column break): "Visual changes in the user interface are sudden and often unexpected, surprising users and forcing them to mentally step away from their task in order to grapple with understanding what is happening in the interface itself." "When the user cannot visually track the changes occurring in the interface, the causal connection between the old state of the screen and the new state of the screen is not immediately clear." (p. 45)
- Transfer (2.1), two consecutive sentences: "Moving an object solidly is not enough, however." "In order to maintain the illusion, the movement must be at a high enough frame rate to keep up with the user’s cursor." (p. 46)
- Last sentence of the conclusion (acknowledgments follow): "The animation doesn’t have to be slow, or distracting, or silly; on the contrary, with careful tuning, cartoon animation can turn the user interface into an understandable, engaging, and pleasurable experience." (p. 54)

## Could not determine
- How many users were observed, and how (p. 53).

## Full read by the lead
Read by hand on 6 Dec 2026 by Claude (Fable 5.2): the whole paper, pp. 45–54, from the reading-order text; not the reference list. The text is OCR of a scan with many small errors. My quotations come from lines that read cleanly; I did not check them against the page images.

- **Peer review.** A full paper in the proceedings of an ACM symposium (UIST '93); Crossref records it as a proceedings article. The paper prints no acknowledgment of reviewers.
- **Evidence.** No study. The craft side rests on one practitioners' book, Thomas and Johnston [24], with Lasseter [11] and the authors' own viewing of cartoons. Animators speak once, in the epigraph (Chuck Jones). The interface side is what the authors built in one system, with two paragraphs of informal observation of users (p. 53).
- **How its sections carry our five steps.**

| Our step | Its section | Pages |
|---|---|---|
| 1 Observation; 2 Conditions | 1 Introduction: interfaces are built as still displays and change suddenly; the user is left to deduce what happened; cartoons never leave their audience there | 45–46 |
| 4 and 5 together | 2 Applying Principles of Cartoon Animation to the User Interface: three groups (solidity, exaggeration, reinforcement); each subsection gives the cartoon practice first and the interface second; a summary table pairs the two | 46–52 |
| 3 Craft | 3 Why Cartoon-Style Animation?: three reasons for this craft over strictly realistic animation; theatre and stage magic named as neighbours | 52–53 |
| Status | 4 User Interfaces Are Not Cartoons: two differences and what is not carried; the last paragraph of section 5 says what needs study | 53 |
| (left over) | 5 Implementation Notes | 53 |
| Status, again | 6 Conclusion: benefits restated; the claim scoped to one interface | 54 |

  One section is left over. The conditions have no section; they sit in the introduction. The reason for the craft comes after the strategies, not before them.
- **Frames it offers.**
  - The source of the strategies: "Over the years animators have developed a canon of principles which capture much of the essence of the craft of animation." (p. 46)
  - The grouping: "We discuss the principles of animation in three groups: solidity, exaggeration, and reinforcement." (p. 46)
  - A transfer sentence: "Just as in cartoons, the Self interface uses motion blur to connect the gaps that occur between fast moving objects." (p. 48)
  - The limit, as a heading and a sentence: "Making user interface objects behave more like cartoon objects can be beneficial, but user interfaces are not cartoons." (p. 53)
  - What is untested: "Further study is needed to more fully determine what are the useful boundaries of animation in the user interface" (p. 53)
- **Prose.** Plain. The terms hold (solidity, illusion, engaged). Each subsection runs the same way: what the technique does for a cartoon audience, then what the interface does. Two sentences sell (the book is called excellent; the last sentence lists three benefits).
- **What it cannot supply.**
  - Distance. It is a source in our library and a precedent for R34 in our own field. R34 has to cite it and scope its novelty against it. Sentences rebuilt on it would sit close to its sentences on the same subject.
  - Practitioners' words. Apart from the epigraph, the craft is reported, not quoted.
  - Design questions. Each principle becomes a technique built into one system.
  - A conditions section, and a statement of what rests on sources and what is new.
  - A journal's form. It is a conference paper with numbered sections and implementation notes.
- **Length.** About 5,900 words of running text by the reader's count. Section 2 is about 3,100 of them (3,595 by my count, which includes figure captions and table text).
- **Scores after the full read:** M1 2, M2 1, M3 2, M4 2, M5 2, M6 2; share 2; prose 2; skeleton 2; distance 0 (carded in the DXD library). Total 17.
