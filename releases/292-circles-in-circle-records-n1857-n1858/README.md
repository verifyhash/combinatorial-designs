# Improved Packings of Equal Circles in a Unit Circle for n = 1857, 1858

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25228301.svg)](https://doi.org/10.5281/zenodo.25228301)

Author: VerifyHash (https://verifyhash.com, hello@verifyhash.com)

Live reference: https://www.packomania.com/cci/ (table "Last update: 30-Nov-2026", retrieved 2026-12-15T02:01:13Z).

| n | prior best radius | new radius | gain |
|---|---|---|---|
| 1857 | 0.021716757147 | 0.021716764759 | 7.612e-09 |
| 1858 | 0.021711274852 | 0.021711275495 | 6.430e-10 |

Problem: place n non-overlapping equal circles of radius r inside the unit
circle so that r is as large as possible. Each listed packing has a common
radius strictly larger than the best-known value in the live Packomania table.

`sets/cci_<n>.txt` holds the centres (12 decimals); `sets/index.json` lists
prior and new radii. Run `python3 verify_circles_in_circle.py`. It checks
containment, non-overlap and strict gain with exact integer arithmetic at
scale 10^-12, runs mutation tests, and prints `[VERIFY PASS]`.

The Packomania front page reports a queue of pending submissions, so a
competing value may appear in a later table update.

License: MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T08:06:36Z`
- **Strongest Prior Published Record Checked:** Packomania table 'The best known packings of equal circles in a circle' (E. Specht, https://www.packomania.com/cci/, last update 30-Nov-2026, reference [31] 'program cci, 1999-2026'): r(1857)=0.021716757147 and r(1858)=0.021711274852. No published value that ties or beats the bundle's radii was found.
- **Live External Sources Checked:**
  - https://www.packomania.com/cci/ (last update 30-Nov-2026; rows N=1857 and N=1858 read via a fetch agent)
  - https://www.packomania.com/cci/txt/radius.txt (1857: 0.021716757147; 1858: 0.021711274852)
  - https://www.packomania.com/pending-requests.html (14-Dec-2026; the cci queue includes Karl Desfontaines, 2253 candidates in the range 126-5000, no radii or N list)
  - https://github.com/DaxRay/circle-packing (benchmark ratios 46.048457 and 46.060423, i.e. r=0.0217162542 and 0.0217106127, both smaller)
  - https://github.com/Thanh-Van-2001/packomania-records-2026 (16 other containers, not circle-in-circle)
  - https://github.com/Hashirama1337s/moki-julio-circle-packing (its N=1857/1858 entries are for circles in a square; no cci rows in the manifest)
  - https://github.com/elder-plinius/V3R1T4S (circle-in-circle claims only for N=3949, 4141, 4153, 4315, 4357)
  - https://github.com/TheBenMeadows/packing-records (no N=1857/1858 file found)
<!-- VERIFYHASH_PRIOR_ART_END -->
