# or_best_group_size_n6 — hypotheses (fixed before any code or computation)

**Question.** `or_best_group_size` (#1439) found that, for symmetric OR hubs (hub S plus n parties,
quota 1, independent input noise η), the group size with the most whole Φ is n* = floor(1/η) across
n = 2..5 (η = 0.18, 0.23, 0.29, 0.40). Two gaps were left open in its BACKLOG:

1. At η = 0.18 the predicted best size (5) was the largest size scored. Six parties were never
   scored, so the law could not lose there.
2. Every hub was an OR hub (k = 1). We do not know whether the floor(1/η) law is about OR or about
   group size in general.

**Setup (same as #1439).** n counts parties; the network has n + 1 nodes (S, P1..Pn). S commits the
k-of-n threshold table over what it observes of the parties; each observation is flipped
independently with probability η (Probe 464 `input_tpm`); every party copies S. Whole Φ = max over
reachable states of `new_big_phi.sia`. PyPhi pin `b78d0e342`, default `SYSTEM_PARTITION_TYPE`.
Ties and strict comparisons use a 1e-6 margin.

**Cases (fixed).**

- Part 1 (OR, k = 1): n = 2..6 at η = 0.18 and η = 0.15. floor(1/0.18) = 5, floor(1/0.15) = 6.
- Part 2 (k = 2 threshold hubs): n = 2..5 at η = 0.18, 0.23, 0.29, 0.40 (the #1439 grid). For n = 2
  the k = 2 hub is AND.

None of the n = 6 points, the η = 0.15 points, or the k = 2 points has been computed before.

## Controls

- **C1.** OR3 and OR4 at η = 0.25 both give 0.740343 (±5e-7), as in #1379, `or_size_fraction` and
  #1439.
- **C2.** OR2..OR5 at η = 0.18 reproduce #1439: 0.959778, 1.180527, 1.290710, 1.322977 (±5e-7).

If a control fails, the run stops and no hypothesis is scored.

## Part 1 — six parties

### H1 — at η = 0.18, five beats six

OR5 has more whole Φ than OR6 at η = 0.18 (by more than 1e-6), so n = 5 stays the best size of
n = 2..6, as floor(1/0.18) = 5 predicts.

### H2 — at η = 0.15, six beats five

OR6 has more whole Φ than OR5 at η = 0.15 (by more than 1e-6), and OR6 is the best of n = 2..6 there,
as floor(1/0.15) = 6 predicts.

### H3 — one peak at η = 0.15

At η = 0.15, whole Φ rises strictly from n = 2 to n = 6.

## Part 2 — k = 2 threshold hubs

### H4 — the floor(1/η) law carries over to k = 2

At each η in {0.18, 0.23, 0.29, 0.40}, the k = 2 size with the most whole Φ is floor(1/η)
(5, 4, 3, 2), beating every other size by more than 1e-6.

### H5 — hubs that need two votes favor larger groups

At each η, the best k = 2 size is at least the best OR size from #1439 (5, 4, 3, 2), and it is
strictly larger at one η or more. Reason: a k = 2 hub needs two wrong observations to fire falsely,
so it should tolerate more parties before noise wins.

### H6 — the best k = 2 group loses Φ as noise rises

The best k = 2 score falls as η rises: max Φ at 0.18 > at 0.23 > at 0.29 > at 0.40.

## Prediction

H1, H2, H3 hold: the law extends to six parties. H4 fails and H5 holds: the floor(1/η) law is
specific to OR hubs, and k = 2 hubs peak at larger sizes (likely capped at n = 5 at low noise, so H4
could still pass at η = 0.18 by the size cap alone; the test is decided at 0.23, 0.29 and 0.40).
H6 holds.
