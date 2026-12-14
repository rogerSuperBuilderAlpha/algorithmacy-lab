# tie_rule_rescore

Re-scores minimum-over-cuts results of the onset studies with PyPhi's own comparison (normalized φ within 1e-13 is a tie, the larger φ is preferred) and reports the true minimum over all cuts next to sia.
The tie issue of #1510 changes no scored result in the dummy tables of #1500 (set E), the other states of #1495 or the noisy-voter states of #1506; 4 of 4 hypotheses supported. See FINDINGS.md.

