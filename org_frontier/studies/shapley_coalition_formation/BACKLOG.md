# shapley_coalition_formation — backlog

1. Re-run the full O02 Shapley game with exact singleton values $v(\{i\}) = \varphi_s(\{i\})$ (instead of
   hardcoding $v(\{i\}) = 0$) across all 240 forms and check how much the singleton correction changes
   Shapley AUC and negative-Shapley core rates.
2. Compare PyPhi's tie-breaking in `maximal_complex` against minimal-inclusion (smallest tied argmax)
   coalition selection to quantify how often tied-complex passengers (Mechanism B2) disappear under
   parsimonious tie-breaking.
3. File upstream PyPhi issue/PR for the `partitions == "GENERAL"` dead-code bug at
   `pyphi/new_big_phi/__init__.py:350-352` and tie-reporting in `maximal_complex`.

