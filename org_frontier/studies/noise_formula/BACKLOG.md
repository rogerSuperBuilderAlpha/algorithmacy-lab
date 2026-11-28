# Backlog: noise_formula

1. Derive the repertoire values p = (1 − r)^n and q = 2^(−n) from PyPhi's definitions instead of matching
   them to output, so the formula is a proof, not a fit.
2. Find the rate at which the coordinator-side minimum partition changes from the complete cut to the
   two-part cut (n = 2: 0.40/0.41; 3: 0.35/0.36; 4: 0.32/0.33; 5: 0.29/0.30). The quantity (1 − r)^n is not constant there.
3. The formula peaks, for a fixed r, at a party count near −1/ln(1 − r) (from n · (1 − r)^n). This is an
   algebra statement and is untested for n above 6.
4. The same formula for other extreme rules (for example "all but one") and for a state other than the unanimous one.
5. The two-party model differs from three to five people at r = 0 and r = 0.4 (cuts with two or three parts). Check why.

Status: items 1–5 open as of 2026-11-28.

PR note: CI nudge after the atlas snapshot pin and second resync.
