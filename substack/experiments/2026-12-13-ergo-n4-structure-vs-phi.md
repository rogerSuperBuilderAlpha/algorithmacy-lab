# Is tightness the best clue to how many ways a setup can settle? Not really, but it still helps

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_structure_vs_phi/`*

Our last study showed that, among four-person setups that cannot be split, being more tightly bound goes with
more settling patterns, but only weakly (a correlation of about 0.10 to 0.15). A fair question is whether
that is just a stand-in for something simpler about the rules each person follows. So we tried the simple
candidates: how many people follow a fixed rule, how many have a rule where one input decides everything, how
lopsided each rule is, how touchy the rules are to a small change, and how many inputs each rule really uses.
We wrote down our guesses first. We guessed one of them would clearly beat tightness.

## What we found

- **None beat it.** The best simple clue, how touchy the rules are, tracks the number of settling patterns at
  0.14 and the evenness of the spread at 0.13. Tightness gets 0.15 and 0.10. The differences are within noise.
  We had guessed 0.20 to 0.25 for the best clue, so we were wrong.
- **Tightness still adds something.** Once we hold touchiness fixed, tightness keeps a small correlation:
  0.09 for the number of patterns and 0.04 for the spread. For the number of patterns it also survives when
  all the simple clues are held fixed. For the spread it does not.
- **Two of our five clues told us nothing here.** No unsplittable setup has a person following a fixed rule
  (a fixed person would make the setup splittable), and nearly all of them use almost every input.
- **The strong link is the obvious one.** The number of "fixed points" in a setup, meaning states that stay put, tracks
  the number of settling patterns at 0.72. That is because a fixed point is a settling pattern, so it is not
  an explanation.

## Why it matters

Tightness is not just a disguised version of any one simple rule property. It carries its own small signal.
The next step is to ask what predicts the number of fixed points, since that is where most of the link lives.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_structure_vs_phi/FINDINGS.md).
