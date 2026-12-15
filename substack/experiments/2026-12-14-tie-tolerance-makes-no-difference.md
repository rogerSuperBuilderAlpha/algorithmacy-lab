# Whether a tie is called at 1e-13, 1e-12 or 1e-9 makes no difference here

*Experiment tie_tolerance, algorithmacy-lab, 2026-12-14.*

PyPhi calls two cut scores tied when they agree within 1e-13. Some of our earlier studies counted near-ties with a looser 1e-12 or 1e-9. This study asks whether that choice ever changed anything. It scanned every cut of 154 systems from #1510 (2 to 5 voters, state 0…0).

**It never did.** In all 154 systems no cut lies between 1e-13 and 1e-9 above the minimum, so the tie sets at the three tolerances are identical, the chosen Φ is identical, and PyPhi's reported Φ equals the true minimum in 154 of 154. Cuts that are tied agree to within 1.1e-16. 60 of the 154 systems have more than one tied cut, all of them below the onset.

**One prediction failed.** I expected the nearest cut outside the tie set to be more than 1e-6 away everywhere. In 12 five-voter systems just below the onset it is 9e-8 to 9e-7 away. At that point the nearest distinct cut gets closer as voters are added: 4.2e-2 with two voters, 9.3e-5 with three, 3.1e-6 with four, 8.7e-8 with five. A tolerance of 1e-6 or more would start merging cuts there. I did not look into why.

4 of 5 pre-registered hypotheses held. The scan covers #1510's systems only; five-voter systems above the onset were not scanned.

Study: [`org_frontier/studies/tie_tolerance/`](../../org_frontier/studies/tie_tolerance/)

