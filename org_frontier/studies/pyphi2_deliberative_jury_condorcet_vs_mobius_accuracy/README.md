# Independent jurors, groupthink, and reciprocal deliberation

When a jury votes, the members may each have looked at the evidence separately, or they may have been listening to one another. Listening lets a juror correct a mistake. It can also spread the same mistake through the room. This study compares five ways of organizing a jury, asking both whether the majority reaches the correct verdict and whether the jurors and the evidence form one integrated system.

The Condorcet jury theorem describes the advantage of separate judgments. If each voter is more likely to be right than wrong, and voters make independent errors, the probability that a majority is right increases toward certainty as the jury grows. Five jurors who are each right with probability 0.70, for example, give a correct majority with probability 0.8369. With 15 such jurors the probability rises to 0.9500.

## How the juries are built

The system has n = 6, 12, or 16 binary units. Unit 0 is the signal S, whose initial value is the correct answer, 0. Units 1 through n − 1 are jurors, so there are 5, 11, or 15 votes. All units update at the same time, and S does not vote.

1. In `condorcet_independent_jurors`, each juror copies S with accuracy p = 0.70 or p = 0.85. Jurors have no connections to one another.
2. In `conformist_groupthink_jury`, each juror takes the majority among its previous neighbor, its next neighbor, and S.
3. In `oneway_foreperson_jury`, juror 1 is the foreperson and copies S. Every other juror copies the foreperson. Neither the foreperson nor S receives a return signal. The main comparison sets both copying probabilities to 0.85; a supplementary run sets them to 0.70.
4. In `mobius_deliberative_jury`, the jurors form a ring following the Möbius design used in the other campaign studies. With m jurors, each juror reads itself, the next juror, and the juror floor(m / 2) positions ahead. Each juror also reads S.
5. In `hybrid_signal_plus_mobius`, every unit blends its independent Condorcet transition at p = 0.85 with its Möbius transition. The probability is (1 − α) times the Condorcet probability plus α times the Möbius probability, for α = 0, 0.25, 0.50, 0.75, and 1. Each unit independently selects which of the two rules to follow.

The Möbius jurors use parity: their next vote is 1 when an odd number of their inputs are 1. A single dissenter therefore changes the next vote of every Möbius juror who reads that dissenter. In this regime S receives feedback as well. It takes the parity of itself and two representative jurors, juror 1 and juror 1 + floor(m / 2). When those two representatives have the same vote, S retains its value with probability 0.95. When they have different votes, S reverses with probability 0.95. Thus, in the Möbius regime, S behaves like an evidence record that the jury can revise, and its initial value remains the standard against which the verdict is scored.

Groupthink and Möbius outputs flip with probability 0.05. In the first three regimes, S simply retains its previous value with probability 0.95.

A supplementary control, `mobius_persistent_signal`, keeps the same Möbius jurors but makes S less responsive to them. Its persistence is 0.95 when both representatives agree with S, 0.90 when one disagrees, and 0.85 when both disagree.

The parity rule depends on choosing 0 as the initial correct answer because each Möbius juror reads four inputs. If S and every juror started at 1, pure parity would reverse every Möbius juror's intended vote. All reported states start with S = 0.

## What is measured

Consensus (d = 0) starts with every juror at 0. Single dissent (d = 1) starts with juror 1 at 1 and everyone else at 0. Juror 1 is the foreperson in the foreperson regime and one of the two representatives read by the Möbius signal. Two supplementary states help interpret that choice: one flips only juror 2, and the other starts every juror at the wrong answer, 1. Each calculation follows one update from one of these four selected states.

Accuracy is the exact probability that, after the update, more than half of the jurors match the initial value of S. The calculation uses rational arithmetic to build the distribution of the number of correct votes. Given the current state, each juror updates independently, so this distribution covers every combination of votes. The script checks it against exhaustive enumeration at n = 6 and against the binomial formula for independent jurors. The JSON also records agreement with the signal after the update.

Integrated information theory asks how much a set of units constrains its own past and future states. The value phi_s measures this integration for the whole system. PyPhi considers ways to divide the system into parts, and partition_score is the normalized score of the division it selects. IIT 4.0 (2026) also limits phi_s by the information the system specifies about its states. A complex is a set of units that is more integrated than overlapping competitors; complex_size counts the units in the complex with the highest value.

At n = 6, PyPhi uses EXACT partition search and examines every subset to find the maximal complex. At n = 12 and 16, it uses UPPER_BOUND partition search. For these larger systems, the reported complex is the highest scoring candidate among the whole system, all jurors, the signal with its representatives, the three juror inputs of juror 1 (with and without the signal), the strongly connected components, and the individual units. Within a strongly connected component, every unit can influence every other unit through some chain of connections. If a large candidate has tied possible states, its value before resolving the tie serves as an upper bound; the candidate can be dismissed when that bound is below the best candidate. Some unexamined subset could still form a different complex.

A null partition_score means that PyPhi returned no partition. The main tables use IIT 4.0 (2026). IIT 4.0 (2023) repeats both primary states for every main condition at every size.

## Consensus and a single dissenter

Each cell gives accuracy / whole system phi_s / partition_score / complex_size.

### n = 6

| Jury | Consensus (d = 0) | Juror 1 dissents (d = 1) |
|---|---|---|
| Condorcet, p = 0.70 | 0.836920 / 0.000000 / null / 1 | 0.836920 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.973388 / 0.000000 / null / 1 | 0.973388 / 0.000000 / null / 1 |
| Groupthink | 0.998842 / 0.000000 / null / 1 | 0.998842 / 0.000000 / null / 1 |
| Foreperson, p = 0.85 | 0.973388 / 0.000000 / null / 1 | 0.094888 / 0.000000 / null / 1 |
| Möbius | 0.998842 / 0.444003 / 0.113449 / 6 | 0.129408 / 0.444003 / 0.113449 / 6 |
| Hybrid, α = 0 | 0.973388 / 0.000000 / null / 1 | 0.973388 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.983948 / 0.012783 / 0.002557 / 1 | 0.894207 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.991440 / 0.064672 / 0.012934 / 4 | 0.752692 / 0.000000 / 0.000000 / 5 |
| Hybrid, α = 0.75 | 0.996242 / 0.242045 / 0.048409 / 5 | 0.516426 / 0.538437 / 0.029913 / 6 |
| Hybrid, α = 1 | 0.998842 / 0.444003 / 0.113449 / 6 | 0.129408 / 0.444003 / 0.113449 / 6 |
| Foreperson, p = 0.70 (control) | 0.836920 / 0.000000 / null / 1 | 0.268920 / 0.000000 / null / 1 |
| Möbius, persistent signal (control) | 0.998842 / 0.057339 / 0.011468 / 5 | 0.129408 / 0.000000 / 0.000000 / 5 |

### n = 12

| Jury | Consensus (d = 0) | Juror 1 dissents (d = 1) |
|---|---|---|
| Condorcet, p = 0.70 | 0.921775 / 0.000000 / null / 1 | 0.921775 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.997343 / 0.000000 / null / 1 | 0.997343 / 0.000000 / null / 1 |
| Groupthink | 0.999994 / 0.000000 / null / 1 | 0.999994 / 0.000000 / null / 1 |
| Foreperson, p = 0.85 | 0.997343 / 0.000000 / null / 1 | 0.008600 / 0.000000 / null / 1 |
| Möbius | 0.999994 / 0.888007 / 0.026335 / 12 | 0.994987 / 0.888007 / 0.026335 / 12 |
| Hybrid, α = 0 | 0.997343 / 0.000000 / null / 1 | 0.997343 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.998997 / 0.001999 / 0.000031 / 1 | 0.993857 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.999704 / 0.025136 / 0.000393 / 4 | 0.991464 / 0.002641 / 0.000240 / 4 |
| Hybrid, α = 0.75 | 0.999941 / 0.238272 / 0.004332 / 12 | 0.991775 / 0.272553 / 0.004956 / 1 |
| Hybrid, α = 1 | 0.999994 / 0.888007 / 0.026335 / 12 | 0.994987 / 0.888007 / 0.026335 / 12 |
| Foreperson, p = 0.70 (control) | 0.921775 / 0.000000 / null / 1 | 0.119393 / 0.000000 / null / 1 |
| Möbius, persistent signal (control) | 0.999994 / 0.042149 / 0.003832 / 11 | 0.994987 / 0.000000 / 0.000000 / 11 |

### n = 16

| Jury | Consensus (d = 0) | Juror 1 dissents (d = 1) |
|---|---|---|
| Condorcet, p = 0.70 | 0.949987 / 0.000000 / null / 1 | 0.949987 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.999390 / 0.000000 / null / 1 | 0.999390 / 0.000000 / null / 1 |
| Groupthink | 1.000000 / 0.000000 / null / 1 | 1.000000 / 0.000000 / null / 1 |
| Foreperson, p = 0.85 | 0.999390 / 0.000000 / null / 1 | 0.001925 / 0.000000 / null / 1 |
| Möbius | 1.000000 / 1.184009 / 0.013585 / 16 | 0.999841 / 1.184009 / 0.013585 / 16 |
| Hybrid, α = 0 | 0.999390 / 0.000000 / null / 1 | 0.999390 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.999831 / 0.000217 / 0.000002 / 1 | 0.998988 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.999966 / 0.004968 / 0.000041 / 4 | 0.999042 / 0.000522 / 0.000035 / 4 |
| Hybrid, α = 0.75 | 0.999996 / 0.111286 / 0.000927 / 16 | 0.999446 / 0.128173 / 0.001115 / 1 |
| Hybrid, α = 1 | 1.000000 / 1.184009 / 0.013585 / 16 | 0.999841 / 1.184009 / 0.013585 / 16 |
| Foreperson, p = 0.70 (control) | 0.949987 / 0.000000 / null / 1 | 0.074738 / 0.000000 / null / 1 |
| Möbius, persistent signal (control) | 1.000000 / 0.034331 / 0.002289 / 15 | 0.999841 / 0.000000 / 0.000000 / 15 |

At consensus, the Möbius jury and the groupthink jury have the same accuracy at every size. With five jurors, both are correct with probability 0.998842, since each juror outputs the correct answer with probability 0.95. Independent jurors at p = 0.85 reach 0.973388. The foreperson jury matches the independent jury with the same p at consensus, because every juror starts by receiving the correct value from its input and copies that value with probability p. Whole system phi_s distinguishes these juries. It is zero for independent jurors, groupthink, and the foreperson, while the Möbius jury reaches 0.444003, 0.888007, and 1.184009 at n = 6, 12, and 16.

A single dissenter has a large effect on the five juror Möbius system. Three of the five jurors read juror 1, and each of them changes its most likely vote. The Möbius majority is then correct with probability 0.129408, while all six units remain in one complex with phi_s = 0.444003. With 11 or 15 jurors, the same three affected readers are a minority. Möbius accuracy under dissent is consequently 0.994984 and 0.999773 at those sizes.

Groupthink recovers after one juror dissents, because for each affected neighbor, the other neighbor and S still agree on the correct answer. The foreperson jury transmits the foreperson's error to everyone else. At n = 6 its accuracy falls to 0.094888, since the four followers copy the foreperson's previous vote.

At consensus, increasing α improves both accuracy and integration in the hybrid jury. Under dissent at n = 6, each increase in α lowers accuracy, from 0.973388 to 0.129408. In that dissent state, phi_s remains zero at α = 0.25 and 0.50. At α = 0.75 it reaches 0.538437, exceeding the pure Möbius value of 0.444003, with an accuracy of 0.516426. The hybrid's partition_score is 0.029913, however, compared with 0.113449 for pure Möbius.

## Which juries are on the Pareto frontier?

One jury dominates another when it has at least as much accuracy and at least as much whole system phi_s, and exceeds the other on at least one measure. The Pareto frontier contains every tested jury that no other jury dominates. Identical results are retained, which puts the hybrid endpoints beside the pure regimes they reproduce. Each frontier compares conditions at one size and one starting state. The two supplementary control regimes are excluded.

| n | Starting state | Juries on the frontier (accuracy, phi_s) |
|---|---|---|
| 6 | Consensus | Hybrid, α = 1 and Möbius (0.998842, 0.444003) |
| 6 | Juror 1 dissents | Hybrid, α = 0.75 (0.516426, 0.538437); Groupthink (0.998842, 0.000000) |
| 6 | Juror 2 dissents | Hybrid, α = 0.75 (0.516426, 0.601783); Hybrid, α = 0.50 (0.752692, 0.052812); Groupthink (0.998842, 0.000000) |
| 6 | All jurors initially wrong | Hybrid, α = 0.75 (0.103516, 0.527495); Condorcet, p = 0.85 and Hybrid, α = 0 (0.973388, 0.000000) |
| 12 | Consensus | Hybrid, α = 1 and Möbius (0.999994, 0.888007) |
| 12 | Juror 1 dissents | Hybrid, α = 1 and Möbius (0.994987, 0.888007); Groupthink (0.999994, 0.000000) |
| 12 | Juror 2 dissents | Hybrid, α = 1 and Möbius (0.994987, 0.888007); Groupthink (0.999994, 0.000000) |
| 12 | All jurors initially wrong | Hybrid, α = 1 and Möbius (0.000006, 0.888007); Condorcet, p = 0.85 and Hybrid, α = 0 (0.997343, 0.000000) |
| 16 | Consensus | Hybrid, α = 1 and Möbius (1.000000, 1.184009) |
| 16 | Juror 1 dissents | Hybrid, α = 1 and Möbius (0.999841, 1.184009); Groupthink (1.000000, 0.000000) |
| 16 | Juror 2 dissents | Hybrid, α = 1 and Möbius (0.999841, 1.184009); Groupthink (1.000000, 0.000000) |
| 16 | All jurors initially wrong | Hybrid, α = 1 and Möbius (0.000000, 1.184009); Condorcet, p = 0.85 and Hybrid, α = 0 (0.999390, 0.000000) |

At consensus, pure Möbius deliberation and its identical hybrid endpoint are the only frontier entries at all three sizes. Under dissent at n = 6, the frontier leaves a choice between groupthink, with accuracy 0.998842 and phi_s 0, and the hybrid at α = 0.75, with accuracy 0.516426 and phi_s 0.538437. Under dissent at n = 12 and 16, groupthink is slightly more accurate and has zero whole system integration, while pure Möbius is highly integrated. Comparing only the five hybrid weights under dissent at n = 6 puts α = 0 and α = 0.75 on the frontier.

## Supplementary checks

The supplementary states below use the same four quantities in each cell.

### Supplementary states at n = 6

| Jury | Juror 2 dissents | All jurors initially wrong |
|---|---|---|
| Condorcet, p = 0.70 | 0.836920 / 0.000000 / null / 1 | 0.836920 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.973388 / 0.000000 / null / 1 | 0.973388 / 0.000000 / null / 1 |
| Groupthink | 0.998842 / 0.000000 / null / 1 | 0.001158 / 0.000000 / null / 5 |
| Foreperson, p = 0.85 | 0.973388 / 0.000000 / null / 1 | 0.094888 / 0.000000 / null / 1 |
| Möbius | 0.129408 / 0.444003 / 0.113449 / 6 | 0.001158 / 0.444003 / 0.113449 / 6 |
| Hybrid, α = 0 | 0.973388 / 0.000000 / null / 1 | 0.973388 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.894207 / 0.000000 / 0.000000 / 1 | 0.764831 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.752692 / 0.052812 / 0.002934 / 5 | 0.406873 / 0.000000 / 0.000000 / 5 |
| Hybrid, α = 0.75 | 0.516426 / 0.601783 / 0.033432 / 6 | 0.103516 / 0.527495 / 0.021979 / 6 |
| Hybrid, α = 1 | 0.129408 / 0.444003 / 0.113449 / 6 | 0.001158 / 0.444003 / 0.113449 / 6 |

### Supplementary states at n = 12

| Jury | Juror 2 dissents | All jurors initially wrong |
|---|---|---|
| Condorcet, p = 0.70 | 0.921775 / 0.000000 / null / 1 | 0.921775 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.997343 / 0.000000 / null / 1 | 0.997343 / 0.000000 / null / 1 |
| Groupthink | 0.999994 / 0.000000 / null / 1 | 0.000006 / 0.000000 / null / 1 |
| Foreperson, p = 0.85 | 0.997343 / 0.000000 / null / 1 | 0.008600 / 0.000000 / null / 1 |
| Möbius | 0.994987 / 0.888007 / 0.026335 / 12 | 0.000006 / 0.888007 / 0.026335 / 12 |
| Hybrid, α = 0 | 0.997343 / 0.000000 / null / 1 | 0.997343 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.993857 / 0.000000 / 0.000000 / 1 | 0.851316 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.991464 / 0.000000 / 0.000000 / 1 | 0.366877 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.75 | 0.991775 / 0.000000 / 0.000000 / 11 | 0.034328 / 0.000000 / 0.000000 / 11 |
| Hybrid, α = 1 | 0.994987 / 0.888007 / 0.026335 / 12 | 0.000006 / 0.888007 / 0.026335 / 12 |

### Supplementary states at n = 16

| Jury | Juror 2 dissents | All jurors initially wrong |
|---|---|---|
| Condorcet, p = 0.70 | 0.949987 / 0.000000 / null / 1 | 0.949987 / 0.000000 / null / 1 |
| Condorcet, p = 0.85 | 0.999390 / 0.000000 / null / 1 | 0.999390 / 0.000000 / null / 1 |
| Groupthink | 1.000000 / 0.000000 / null / 1 | 0.000000 / 0.000000 / null / 1 |
| Foreperson, p = 0.85 | 0.999390 / 0.000000 / null / 1 | 0.001925 / 0.000000 / null / 1 |
| Möbius | 0.999841 / 1.184009 / 0.013585 / 16 | 0.000000 / 1.184009 / 0.013585 / 16 |
| Hybrid, α = 0 | 0.999390 / 0.000000 / null / 1 | 0.999390 / 0.000000 / null / 1 |
| Hybrid, α = 0.25 | 0.998988 / 0.000000 / 0.000000 / 1 | 0.886769 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.50 | 0.999042 / 0.000000 / 0.000000 / 1 | 0.346496 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 0.75 | 0.999446 / 0.000000 / 0.000000 / 1 | 0.017300 / 0.000000 / 0.000000 / 1 |
| Hybrid, α = 1 | 0.999841 / 1.184009 / 0.013585 / 16 | 0.000000 / 1.184009 / 0.013585 / 16 |

When juror 2 dissents, the foreperson jury returns to the accuracy of independent jurors because nobody copies juror 2. When every juror starts with the wrong answer, groupthink and Möbius juries are both likely to retain the error. At n = 6, each has accuracy 0.001158, compared with 0.973388 for independent jurors at p = 0.85, who read S afresh. The Möbius jury remains fully integrated during this collective error, with phi_s = 0.444003 at n = 6.

Reducing the jury's influence on S also reduces integration. In the persistent signal control at n = 6, consensus phi_s falls from 0.444003 to 0.057339, and the remaining complex contains only the five jurors. Under dissent, whole system phi_s is zero. The high integration of the main Möbius model thus depends on allowing the evidence record to change when the jurors disagree.

## Comparing the two versions of IIT 4.0

Across 64 paired comparisons, IIT 4.0 (2023) and IIT 4.0 (2026) agree on whether whole system phi_s is positive. The numerical values differ in some cases. At n = 6, pure Möbius phi_s is 2.722779 under 2023 and 0.444003 under 2026, in both primary states.

The maximal complex differs in 6 of the paired comparisons. All 6 occur at consensus with hybrid weights 0.50 or 0.75, where 2023 selects the single signal unit. Changing the formalism changes only one of the six primary Pareto frontiers: at n = 6 under dissent, pure Möbius joins groupthink and the hybrid at α = 0.75 under 2023.

## Limits of the comparison

These results cover one update from selected states with 5, 11, or 15 jurors. A jury deliberating over several rounds could behave differently. The hybrid also blends probabilities separately for each unit. If the entire jury instead chose one of the two systems for a given step, the jurors' choices would be dependent, generally changing the accuracy. The JSON stores that alternative accuracy as `global_mixture_accuracy_comparison`; its integrated information was not calculated.

## Reproducing the results

The calculations use PyPhi PR #187 at commit `404a74b810f2932712740ac0c82c6d6b4fb93b7a` (version `2.0.0rc5.dev1374+g404a74b81`). All 196 evaluations resolved whole system integration and the reported complex. Each hybrid endpoint reuses the calculation from the pure regime with identical transition probabilities. Run the following commands from the repository root:

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_deliberative_jury_condorcet_vs_mobius_accuracy/study.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_deliberative_jury_condorcet_vs_mobius_accuracy
```
