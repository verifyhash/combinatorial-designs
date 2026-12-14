# Equal circles in a circle: 20 table cells improved by vacancy insertion (n = 1242 to 2575)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25195807.svg)](https://doi.org/10.5281/zenodo.25195807)

Author: VerifyHash (https://verifyhash.com, hello@verifyhash.com)

For each of 20 values of n we give a packing of n equal non-overlapping circles in the unit circle whose common radius strictly exceeds the best value listed on Packomania (https://www.packomania.com/cci/, last update 30-Nov-2026, retrieved 2026-12-14). Where an improvement from the companion bundle `circles-in-circle-monotone-closure-133-cells` exists for the same n, the new value exceeds that as well (column "prior").

Construction: start from the listed packing for a smaller n' = n - k. A vacant site exists where a point p satisfies |p - c_i| >= 2 rho for every centre and |p| <= 1 - rho. Shrinking all circles to the common radius rho and placing k new circles in such sites gives a valid packing of n circles with radius rho. When rho exceeds the listed value for n, the cell improves.

Largest gain: n=2279, 0.019635614725 -> 0.019656118282 (+2.050e-05).

| n | live table radius | prior | new radius | from n' | added |
|---|---|---|---|---|---|
| 1242 | 0.026487503642 | 0.026487503642 | 0.026491215994 | 1241 | 1 |
| 1243 | 0.026478972830 | 0.026479007573 | 0.026487503640 | 1242 | 1 |
| 1260 | 0.026329677189 | 0.026329677189 | 0.026330143311 | 1259 | 1 |
| 1366 | 0.025298595025 | 0.025298595025 | 0.025302437930 | 1364 | 2 |
| 1441 | 0.024629101395 | 0.024629101395 | 0.024629994130 | 1440 | 1 |
| 1442 | 0.024619308659 | 0.024619308659 | 0.024629101394 | 1441 | 1 |
| 1447 | 0.024565718627 | 0.024565718627 | 0.024577753337 | 1446 | 1 |
| 1711 | 0.022622785573 | 0.022622785573 | 0.022623305131 | 1710 | 1 |
| 1862 | 0.021703116941 | 0.021703116941 | 0.021704926664 | 1861 | 1 |
| 1865 | 0.021702914004 | 0.021702914004 | 0.021703116939 | 1862 | 3 |
| 2279 | 0.019635603881 | 0.019635614725 | 0.019656118282 | 2278 | 1 |
| 2420 | 0.019068796533 | 0.019068796533 | 0.019071465769 | 2419 | 1 |
| 2429 | 0.019022132182 | 0.019026002499 | 0.019027448763 | 2428 | 1 |
| 2447 | 0.018952911432 | 0.018952911432 | 0.018956689590 | 2446 | 1 |
| 2448 | 0.018950652145 | 0.018950652145 | 0.018956679051 | 2446 | 2 |
| 2478 | 0.018859959762 | 0.018859959762 | 0.018859961528 | 2477 | 1 |
| 2490 | 0.018816411317 | 0.018816411317 | 0.018819339149 | 2489 | 1 |
| 2573 | 0.018499758984 | 0.018499758984 | 0.018500906791 | 2572 | 1 |
| 2574 | 0.018498376341 | 0.018498376341 | 0.018499753690 | 2573 | 1 |
| 2575 | 0.018497847210 | 0.018497847210 | 0.018498231724 | 2574 | 1 |

## Verification
`python3 verify_circles_in_circle.py` checks every file with exact integer arithmetic on 12-decimal coordinates (container containment, pairwise distances >= 2r via a grid of cell width 2r, strict improvement over the prior value) and runs mutation tests that must be rejected. It prints `[VERIFY PASS]` and exits 0 only on success.

Coordinates: `sets/cci_<n>.txt`, one centre per line. Index: `sets/index.json`.

License: MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T13:54:00Z`
- **Strongest Prior Published Record Checked:** The live Packomania equal-circles-in-a-circle table (E. Specht, https://packomania.com/cci/, last update 30-Nov-2026) is the authoritative record of best known radii. For example it lists N=2279: 0.019635603881, N=1243: 0.026478972830 and N=2478: 0.018859959762 (from https://packomania.com/cci/txt/radius.txt). The searches turned up no later or better published values for these 20 n. Large-n papers such as arXiv 2303.02650 feed their results into that table.
- **Live External Sources Checked:**
  - https://packomania.com/cci/txt/radius.txt (live cci radius list; N=1242,1243,2279,2429,2478,2575 values match README 'live table radius' column verbatim)
  - https://packomania.com/cci/cci.html (table 'Last update: 30-Nov-2026', matches README)
  - https://packomania.com/cci/cci2279.html
  - https://arxiv.org/abs/2303.02650 (Geometric Batch Optimization for Packing Equal Circles in a Circle on Large Scale)
  - https://ideas.repec.org/a/eee/ejores/v327y2025i1p58-83.html (EJOR 2025, solution-hashing search, unequal circles)
  - https://www.arxiv.org/abs/1611.02323 (quasi-physical quasi-human algorithm, equal circles in circle)
  - https://arxiv.org/abs/2006.03819 (analytic formula for congruent circles in a circle)
<!-- VERIFYHASH_PRIOR_ART_END -->
