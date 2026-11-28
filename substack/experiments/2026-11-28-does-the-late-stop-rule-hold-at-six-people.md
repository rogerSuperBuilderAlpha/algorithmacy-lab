# Does the "late quit" rule hold with six people?

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/late_stop_prospective/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a fixed list of ways to cut a system and quits at the first cut that scores zero or less. Two earlier studies gave a rule for where it quits (usually within the first nine cuts, sometimes around the 22nd to 173rd, and never when the hub and everyone agree in the tightest way). Both were fitted and tested on up to five people. This time I froze the rules, picked cases nobody had fitted on, and checked ahead of time which cases should quit late. The test included the first runs with six people, where the list has 61,888 cuts.

## What I predicted, before running anything

- Two new noise levels with five people and one new noise level with six people, every starting state and every "how many yeses does the hub need" setting: 1,408 cases, of which I ran 1,406. The two tightest six-person cases would read every one of 61,888 cuts, and I left them out for time.
- 26 cases would quit after the ninth cut, at known places. The six-person ones were: the 23rd cut (5 cases), the 26th, the 173rd, the 1,063rd (2 cases) and the 1,212th. The last three are far past anything the rule had been fitted on.
- Control: when the hub ignores its people (noise exactly one half), the tightest cases must quit at the second cut. If they did not, I would stop and say the argument behind "never quits" was wrong.

I did look at the predicted late cases (from the formula, not PyPhi) before writing this down, and I did not change the rules after looking.

## What happened

Everything held and the control passed.

- **Where it quits:** PyPhi quit at exactly the predicted cut in 1,406 of 1,406 cases.
- **Late quits:** 26 cases quit after the ninth cut, and they were exactly the 26 predicted ones at the predicted places: 16 with five people (22nd, 23rd, 24th, 26th, 152nd, 173rd) and 10 with six people (23rd, 26th, 173rd, 1,063rd twice, 1,212th).
- **Never quits:** the four tightest five-person cases read all 7,896 cuts and finished with a score of 0.2651 or 0.1760. Every other run case quit.
- **Control:** the four tightest cases at noise one half (two sizes) quit at the second cut, 4 of 4.

The kind of case that quits late (hub on, and either two yeses needed with one person on, or all but one needed with all but one on) holds 32 cases in this grid; 26 quit late and 6 quit at the 7th or 8th cut. So the description is necessary and not sufficient, as before.

PyPhi looked at 43,064 of the 52,459,648 cuts on its lists, under a tenth of a percent.

## Limits

One kind of hub (a yes-count threshold), three noise levels, five and six people. The two six-person "never quits" cases were not run, so that half of the rule is untested at six. The positions come from a formula that fits; I have no derivation of why they land at the 152nd, 173rd, 1,063rd or 1,212nd cut. Before the full run I ran four of the cases as a quick check, and all four matched.
