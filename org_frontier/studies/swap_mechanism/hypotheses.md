# Hypotheses: swap_mechanism (written before any analysis in run.py)

Question from even_renamings' backlog: each of the 26 numbering-sensitive four-party classes has a swap g (of two parties,
or of two pairs) with B∘g = B, where B is the set of renamings under which the class binds by default. Why?

A sufficient mechanism. The default verdict under renaming p is: "some reachable state s has its lowest-index tied cause
state (after moving bits by p) inside its binding subset B_s". Moving bits by g first and then by p changes each tied set
T_s to g·T_s and B_s to g·B_s. So B∘g = B whenever the family of pairs {(T_s, B_s)} is mapped to itself by g:
  M2 ("family invariance"): {(g·T_s, g·B_s)} = {(T_s, B_s)} as sets of pairs.
A special case:
  M1 ("g fixes every tied state"): g·c = c for every tied cause state c of every reachable state.
M1 implies M2 implies B∘g = B. Analysis only: reuses the stored real PyPhi results of `numbering_anatomy`; no new PyPhi run.
B_s = tied cause states whose tie choice has Φ above threshold. States are the reachable states of the class.

Disclosure of earlier peeks: I know the stabiliser elements of the 26 classes from even_renamings (38 non-identity pairs
(class, g); (1 3) and (0 2) in 11 classes each, (0 2)(1 3) in 5, others rarer). I have not looked at whether M1 or M2 hold.

H1. M1 holds for at least 50% of the 38 (class, g) pairs.
H2. M2 holds for at least 80% of the 38 pairs.
H3. At least 20 of the 26 sensitive classes have at least one stabiliser element g satisfying M2.
H4. At least 10 of the 26 have at least one element satisfying M1.
H5. Among the other 102 classes (B empty or full), at least 50% have a non-identity g satisfying M2.
H6. For the 4 classes with a right stabiliser but no left one, M2 explains the right-stabiliser elements in at least 3 of 4.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
