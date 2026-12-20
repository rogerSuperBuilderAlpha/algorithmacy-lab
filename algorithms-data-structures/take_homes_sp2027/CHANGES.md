# Spring 2027 take-homes: changes from source/take_homes.md

Source: `source/take_homes_sp2027.md`. Build: `sh build/build_sp2027_take_homes.sh`.
Roger's `source/take_homes.md` (30 classes) is unchanged. The new file fits his text to the 24 Canvas
board classes. It reuses his paragraphs word for word where it can. Every passage Claude wrote is
listed under "New prose" below, for Roger to approve or cut.

Uploaded 20 Dec 2026 to Canvas course 3647951, folder Take-Homes: 24 take-homes plus a final-exam
review sheet. Each one is a module item placed directly under its class's subheader, titled
"Take-Home N (due on paper at the start of Class N)". The footer reads "Spring 2027" instead of the
draft label.

## Mapping (new number ← old take-home)

| New | Class, date | From old | Practice problems (changes in bold) |
|---|---|---|---|
| 1 | 1, Jan 20 | 1 | 1672, 1929, 1295 |
| 2 | 2, Jan 25 | 2 + 3 merged | 26, **28**, **724** (from old 3); 27, 66, 58 dropped |
| 3 | 3, Jan 27 | 4 | 383, 387, 219 |
| 4 | 4, Feb 1 | 5, first paragraph | **344, 88**, 167 |
| 5 | 5, Feb 3 | 5, second paragraph | **1984, 1456**, 3 |
| 6 | 6, Feb 8 | 6, first paragraph + 7 | 682, **933**, 622 |
| 7 | 7, Feb 10 | 6, second paragraph | **503, 901, 239** |
| 8 | 8, Feb 15 | 8 | 21, 141, 876 |
| 9 | 9, Feb 17 | 9 | 231, 22, 24 |
| 10 | 10, Feb 22 | 10 + 11 merged | 506, 274, 148 |
| 11 | 11, Feb 24 | 12 | 35, 69, 33 |
| 12 | 12, Mar 1 | 13 + 14 merged | 226, 199, 230 |
| 14 | 14, Mar 15 | 16 | 1046, 1337, 973 |
| 15 to 19 | Mar 17 to 31 | 17, 18, 19, 20, 22 | unchanged |
| 20 | 20, Apr 5 | 25 | unchanged |
| 21 | 21, Apr 7 | 24 | unchanged |
| 22 | 22, Apr 12 | 26, first paragraph | 455, **122**, 134 |
| 23 | 23, Apr 14 | 26, second paragraph | **57, 452**, 435 |
| 24 | 24, Apr 21 | 27 | unchanged |
| 25 | 25, Apr 26 | 28 + 29 merged | 53, 139, 64 |
| Review | Final, Apr 28 | 30 | unchanged; nothing due |

Cut, because Canvas has no class for them: old 15 (balanced trees), 21 (Bellman-Ford and
Floyd-Warshall) and 23 (MSTs). Old 22's sentence "Class 23 uses it to build minimum spanning trees."
is cut. Old 26's MST sentence and its Prim reading are cut.

Practice problems replaced because they are Canvas in-class problems: 977 (Class 4 B), 496 and 739
(Class 7 A and B). To keep three problems per merged sheet, these were dropped: 27, 66, 58 (old 2 and
3); 147, 215, 164 (old 10 and 11); 111, 235, 450 (old 13 and 14); 152, 62, 221 (old 28 and 29). Old 7's
225 and 1700 were dropped for 933, so that the merged stacks-and-queues sheet ends on a queue problem.

Checks: all 75 problems match LeetCode on number, title, slug and level, and none is paid-only.
71 were checked against `research_notes/.../leetcode/lc.json`, and 4 (274, 1337, 1976, 435) through a
live GraphQL query today. None repeats, and none is a Canvas in-class problem. Every weekday in the
headers matches the 2027 calendar. Each take-home prints on 2 pages, and the review sheet on 1.

## New prose (Claude's, not Roger's)

Status: Roger approved all of it as written on 20 Dec 2026. The live Canvas sheets match this source.

- **Header lines:** each header names the class date. Take-Home 12 adds the midterm and mock-midterm
  line. Take-Home 14 says "I post this take-home after the midterm in Class 13 … after reading week."
  Take-Home 24 adds the Patriots' Day line. The review sheet's header says "It is a review sheet:
  nothing is due."
- **Take-Home 7:** the whole second paragraph, on the monotonic deque, plus question 8. The "How this
  builds" paragraph is rewritten.
- **"How this builds" sentences** re-pointed to the new class numbers. These are new sentences in
  Take-Homes 2 (the merged sentence), 4 (the second sentence), 5 (the first sentence), 6 (the last two
  sentences), 10 (the last sentence), 20 (the last sentence), 21 (the last sentence), 23 (all) and 25
  (the middle sentence).
- **Questions:** Take-Home 4 Q8, Take-Home 5 Q8, Take-Home 22 Q8, Take-Home 23 Q8. Merged sheets
  carry both old question sets as Q7 to Q10 under the heading "More questions about this pattern".
- **Reading notes:** Take-Home 4 (two pointers only), Take-Home 5 (windows only), Take-Home 23
  ("Runestone has no chapter on intervals…") and the new `collections.deque` link in Take-Home 7.
- **Review sheet:** the opening sentence and the pattern list are adapted to the 24 classes. The
  questions are renumbered 1 and 2.
