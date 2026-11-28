# Hypotheses: five_count_profiles (written before score.py was run)

Question. At four parties (lockstep_four_parties) 24 of the 30 count-only commits bind under some tie choice, and the 6 that do not are the
ones that factor: at-least-two, at-least-three, exactly-two and their complements. Does the same pattern hold at five parties?
"Count-only" means the mediator's rule h(P1..P5) depends only on how many of the five parties say 1, so a rule is a profile of six
outputs h(0)..h(5); 62 of the 64 profiles are not constant. No new PyPhi runs: the 62 symmetric rules were scored in
`org_frontier/studies/five_party_ties` (rows with group "symmetric": `phi` default, `phi_tie_min` every tie choice, `phi_tie_max` some
tie choice; threshold 1e-9). This study only scores predictions against those stored numbers.

Disclosure of earlier peeks: from the five_party_ties README I know the headline: 14 of the 62 symmetric rules are tie-dependent
(binds under some but not every choice) and AND5 has Φ = 5.0. I have not looked at the per-profile rows.

Definitions. `binds` means phi_tie_max > 1e-9. Profile strings list h(0)..h(5). The "middle" set M is the profiles
at-least-k for k = 2, 3, 4 (h(c) = 1 iff c >= k), exactly-k for k = 2, 3 (h(c) = 1 iff c = k), and the complement (1 - h) of each of
these five: 10 profiles in all. The "flip" of a profile is its reverse-complement: h'(c) = 1 - h(5 - c) (relabel every node's value
0 <-> 1; the network is the same network seen through that relabelling).

H1. Between 44 and 56 (inclusive) of the 62 profiles bind (the four-party share is 24 of 30 = 80%, i.e. about 50 of 62).
H2. All 10 profiles of M fail to bind (phi_tie_max <= 1e-9).
H3. Exactly the profiles of M fail to bind: no profile outside M fails (so exactly 10 fail and 52 bind).
H4. AND5, OR5, NOR5 and NAND5 (profiles 000001, 011111, 100000, 111110) all bind.
H5. A profile and its flip have the same phi_tie_max within 1e-6, for 62 of 62 profiles.
H6. A profile and its flip have the same default phi within 1e-6, for 62 of 62 profiles.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
