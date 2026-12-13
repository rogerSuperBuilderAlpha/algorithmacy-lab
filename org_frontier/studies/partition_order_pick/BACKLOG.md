# partition_order_pick — backlog

1. Repeat with `PARALLEL = True` (`PARALLEL_CUT_EVALUATION`), where the first non-positive result may depend on timing.
2. Re-check every reported Φ ≤ 0 in #1366–#1369 with a full scan and a few shuffled orders.
3. Add a full-scan fallback to the shared classifier whenever `sia` returns φ ≤ 0.
4. List which of case C's 16 zero-φ cuts give 0, and why.

