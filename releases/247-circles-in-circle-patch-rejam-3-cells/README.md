# Equal circles in a circle: 3 table cells improved by local re-arrangement around a vacant site (n = 2476, 2578, 2580)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25195912.svg)](https://doi.org/10.5281/zenodo.25195912)

Author: VerifyHash (https://verifyhash.com, hello@verifyhash.com)

For each of 3 values of n we give a packing of n equal non-overlapping circles in the unit circle whose common radius strictly exceeds the best value listed on Packomania (https://www.packomania.com/cci/, last update 30-Nov-2026, retrieved 2026-12-14). The new values also exceed those of the companion bundles `circles-in-circle-monotone-closure-133-cells` and `circles-in-circle-vacancy-insertion-20-cells` (column "prior").

Construction: start from the listed packing for n' = n - 1, which has a vacant site that is slightly too small for one extra circle. The 70 circles nearest that site are displaced (all other circles stay at their listed positions), one circle is added in the enlarged site, and all circles are given a common radius rho. The result is a packing of n circles with radius rho above the listed value for n.

| n | live table radius | prior | new radius | from n' | gain |
|---|---|---|---|---|---|
| 2476 | 0.018860007634 | 0.018860007634 | 0.018860967376 | 2475 | +9.597e-07 |
| 2578 | 0.018466978965 | 0.018467936050 | 0.018468384245 | 2577 | +4.482e-07 |
| 2580 | 0.018467661905 | 0.018467661905 | 0.018467934856 | 2579 | +2.730e-07 |

Gains are measured against "prior" (the larger of the live value and the companion bundles).

## Verification
`python3 verify_circles_in_circle.py` checks every file with exact integer arithmetic on 12-decimal coordinates (container containment, pairwise distances >= 2r via a grid of cell width 2r, strict improvement over the prior value) and runs mutation tests that must be rejected. It prints `[VERIFY PASS]` and exits 0 only on success.

Coordinates: `sets/cci_<n>.txt`, one centre per line. Index: `sets/index.json`.

Caveat: the Packomania pending-requests queue for this category was not itemised per n at retrieval time.

License: MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T13:56:19Z`
- **Strongest Prior Published Record Checked:** Packomania CCI table (E. Specht, update 30-Nov-2026). For n=2476 the best prior value is 0.018860007634 (ref [26], V. Patankar). For n=2578 the listed value is 0.018466978965, but monotonicity gives a stronger prior: dropping one circle from the n=2579 record (0.018467936050, ref [31]) yields 0.018467936050. For n=2580 the best prior value is 0.018467661905 (ref [31]). No packings or n-specific radii better than these were found in arXiv, GitHub or the 2026 Packomania news entries.
- **Live External Sources Checked:**
  - https://www.packomania.com/cci/cci.html (live table, last update 30-Nov-2026; r(2475)=0.018861289021, r(2476)=0.018860007634, r(2477)=0.018859962616, r(2577)=0.018468481763, r(2578)=0.018466978965, r(2579)=0.018467936050, r(2580)=0.018467661905, r(2581)=0.018467606516)
  - https://packomania.com/cci/txt/cci2476.txt, cci2578.txt, cci2580.txt (and n-1 / n+1 neighbours 2475, 2477, 2577, 2579, 2581)
  - https://arxiv.org/abs/2303.02650 (Geometric Batch Optimization for Packing Equal Circles in a Circle on Large Scale, 2023)
  - https://arxiv.org/abs/math/0406098 (Lubachevsky & Graham, curved hexagonal packings)
  - https://arxiv.org/abs/2212.12287 (large congruent-circle packings in regular polygons/circle)
  - https://www.github.com/radevgit/packing
  - eprint.iacr.org (site-restricted search; no relevant results, as expected for a geometry dataset)
<!-- VERIFYHASH_PRIOR_ART_END -->
