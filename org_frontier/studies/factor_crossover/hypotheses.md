# Where does the party-noise factor stop holding? A crossover test

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`party_noise_factor` and `majority_factor_split` found that

Φ(η, ε) = Φ(η, 0) / (1 + (ε / (1 − ε))^n)

("the factor"; n parties, η the input-noise rate, ε the party-side flip rate) holds exactly for some rules
at ε = 0.3 and 0.4 and misses for others, and that two simple properties (a singleton-winning party; a unique
odd-weight majority) do not separate them. `majority_factor_split/BACKLOG.md` item 2 notes that for 2-of-4 and
3-of-4 at ε = 0.4 the measured / Φ(η, 0) ratio was 0.648 at both η, "noticed after the run".

Why a *crossover*: the factor is the posterior probability that the mediator S is faithful given that all n
parties agree, 1/(1 + r^n) with r = ε/(1 − ε). Φ is a minimum over partitions. A natural reading is that the
factor is the cost of one partition, and a different partition becomes cheaper at larger ε, so each rule has a
critical ε* above which the factor stops holding. Also, at ε = 0.5 the parties ignore S completely, S has no
edge to any party, and the whole system is reducible, so the factor (which tends to 0.5 Φ(η, 0)) must fail there
for every rule. This study tests that reading with an ε grid.

## Values already seen (disclosed)

- 2-of-4 (and its mirror 3-of-4): measured / Φ(η, 0) = 0.648 at ε = 0.4, at η = 0.05 and 0.2
  (0.6479999999999998 and 0.6479999999999982 from the committed values). 0.648 = 81/125 = 5 × 0.6^4 = 3 × 0.6^3.
  These two closed forms are candidates A and B below; they were found by arithmetic on that one disclosed number.
- Factor matches at ε = 0.3 and 0.4 (both η tested): MAJ3, (1,1,1,2) q3, (1,1,1,3) q3, 3-of-5. At ε = 0.3 only:
  2-of-4, 3-of-4, (1,1,2,2) q3, 2-of-5, 4-of-5. Misses at both: (1,1,1,2) q2 and q4. 2-of-5 and 4-of-5 at
  ε = 0.4, η = 0.2: whole Φ rose to 0.0754 from Φ(0.2, 0) = 0.032322.
- Nothing has been computed at ε between 0.3 and 0.4, or above 0.4.

## Model

Same as `majority_factor_split`: probe 464 `input_tpm` (parties copy S), then party-side flips via `noisy_tpm`;
whole Φ = maximum over reachable states of the full group's raw φ (IIT 4.0, PyPhi pin `b78d0e342`). A case
*matches* the factor if |Φ(η, ε) − Φ(η, 0) / (1 + r^n)| / Φ(η, 0) ≤ 1e-10, else *misses*. Φ(η, 0) is
measured in this study for every rule and η.

Rules (η = 0.2 unless noted): MAJ3 (1,1,1) q2; 2-of-4 (1,1,1,1) q2; (1,1,1,2) q3; (1,1,2,2) q3;
(1,1,1,3) q3; (1,1,1,2) q2; and at n = 5, 3-of-5 and 2-of-5. 2-of-4 is also run at η = 0.05.
ε grid for n ≤ 4: 0.1, 0.2, 0.3, 0.34, 0.36, 0.38, 0.4, 0.44, 0.48, 0.5. ε grid for n = 5: 0.3, 0.35, 0.4, 0.45, 0.5.

Candidates for the second branch of 2-of-4: A: ratio = 5 (1 − ε)^4; B: ratio = 3 (1 − ε)^3. Both give 0.648 at
ε = 0.4. They differ elsewhere (table below).

| ε | factor 1/(1+r^4) | A: 5(1−ε)^4 | B: 3(1−ε)^3 |
|---:|---:|---:|---:|
| 0.30 | 0.967365 | 1.200500 | 1.029000 |
| 0.34 | 0.934207 | 0.948737 | 0.862488 |
| 0.36 | 0.908998 | 0.838861 | 0.786432 |
| 0.38 | 0.876337 | 0.738817 | 0.714984 |
| 0.44 | 0.724051 | 0.491725 | 0.526848 |
| 0.48 | 0.579366 | 0.365581 | 0.421824 |

If the measured ratio is the minimum of the factor and the second branch, then under A the crossover is at the
root of (1−ε)^4 + ε^4 = 0.2, ε* = 0.34317 (factor holds at 0.34, misses at 0.36); under B it is below 0.34
(factor already misses at 0.34).

## Outcomes (all at the stated η; ratios are Φ(η, ε) / Φ(η, 0))

- H1: at ε = 0.5 whole Φ ≤ 1e-9 for every rule and η, so every case misses the factor there.
- H2 (single crossover): for every rule and η, restricted to ε ≤ 0.48, the set of grid ε at which the factor
  matches is an initial run of the grid (no match after the first miss).
- H3 (2-of-4 branch, candidate A): for 2-of-4 at η = 0.2 and at η = 0.05, the factor matches at ε = 0.1, 0.2, 0.3
  and 0.34 and misses at ε = 0.36, 0.38, 0.4, 0.44, 0.48; and at ε = 0.36, 0.38, 0.4, 0.44, 0.48 the measured
  ratio equals 5 (1 − ε)^4 to relative error ≤ 1e-9 (0.838861, 0.738817, 0.648000, 0.491725, 0.365581).
  (Candidate B would instead miss at 0.34 and give 0.786432 at 0.36.)
- H4 (rules that matched at 0.4): MAJ3, (1,1,1,2) q3 and (1,1,1,3) q3 at η = 0.2 match the factor at every grid ε
  ≤ 0.48; 3-of-5 matches at every grid ε ≤ 0.45.
- H5 (n = 5 middle rule): 2-of-5 matches at ε = 0.3, misses at ε = 0.4 with ratio > 1 (disclosed), and has its
  first miss at ε ≤ 0.35 or at 0.4 (i.e. matches 0.3; no claim whether 0.35 matches). Concretely scored:
  ratio at ε = 0.45 is greater than 1.
- H6: (1,1,2,2) q3 at η = 0.2 matches at ε = 0.3, misses at ε = 0.4, and its miss ratio at ε = 0.4 is not 0.648
  (differs by more than 1e-6).
