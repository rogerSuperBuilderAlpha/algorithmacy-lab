# Hypotheses: rule_r_beyond_five (written before any run of run.py)

Question. In `five_count_profiles` the 14 five-party count profiles that never bind were four more than the "middle set" I predicted from the four-party factoring pattern. The
older rule R of `five_party_ties` ("every party is pivotal at some consensus state") already marks exactly those 14 as non-binding. For a count profile h(0)..h(n) (n parties
copy a mediator S, S' = h(count of ones among the parties)), rule R says: the profile binds under some tie choice iff h(0) != h(1) or h(n-1) != h(n), that is, a party is pivotal at the
all-0 or at the all-1 party state. Here I test rule R on sizes it was not derived from, with real PyPhi runs (pin b78d0e342, threshold 1e-9, `phi_tie_max` = best tie choice).
The four extra non-binders (001011, 001100, 110011, 110100) are explained by R, which is what this study checks for new data: it does not claim R is a mechanism.

Networks. n parties plus the mediator S; each party copies S; S' = h(count of ones among the n parties).
- Three parties (4 nodes): all 14 non-constant profiles h(0)..h(3).
- Six parties (7 nodes): a sample of 48 of the 126 non-constant profiles h(0)..h(6), closed under the flip (reverse-complement, h'(c) = 1 - h(6-c)): the two corner orbits
  {AND6 0000001, OR6 0111111} and {NOR6 1000000, NAND6 1111110}, 10 further flip-orbits chosen with seed 5101 from the rule-R-pass profiles and 12 flip-orbits chosen with seed 5101
  from the rule-R-fail profiles (the exact list is `common.sample_six()`: 24 R-fail and 24 R-pass profiles).

Disclosure of earlier peeks. (1) I had the stored n = 5 results of `five_party_ties` and noticed after the fact that the 14 five-party non-binders are exactly the profiles with
h(0) = h(1) and h(4) = h(5); (2) at four parties I knew from `lockstep_four_parties` that 6 of 30 count profiles fail to bind, and the rule predicts exactly 6; (3) I ran one
timing run of AND6 (profile 0000001) on seven nodes: phi_tie_max 6.0 in 102 s. Nothing else at n = 3 or n = 6 has been run by me.

H1. Six parties: all 24 sampled rule-R-fail profiles have phi_tie_max <= 1e-9 (24 of 24).
H2. Six parties: all 24 sampled rule-R-pass profiles have phi_tie_max > 1e-9 (24 of 24).
H3. Three parties: R matches binding for all 14 profiles (non-binders exactly 0011 and 1100; the other 12 bind).
H4. Flip pairs have equal phi_tie_max within 1e-6 for every complete pair in the six-party sample (all 24 sampled orbits' pairs, counting self-flipping profiles as trivially equal).
H5. The corner profiles AND6, OR6, NOR6, NAND6 all have phi_tie_max = 6.0 within 1e-6 (AND6 already peeked: 6.0).
H6. No profile in the study has an effect-side tie.
H7. The 62 tie tables take under 40 minutes with 6 workers on this shared machine.

Scoring rule: a prediction either holds or is reported refuted; anything beyond these is post hoc. If H1 or H2 fails, rule R is reported as refuted for six parties, with the failing profiles listed.
