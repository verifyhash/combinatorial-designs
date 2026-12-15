# Improved Packings of Equal Circles in a Unit Circle for n = 1846, 1849, 1850

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25226900.svg)](https://doi.org/10.5281/zenodo.25226900)

Author: VerifyHash (https://verifyhash.com, hello@verifyhash.com)

Live reference: https://www.packomania.com/cci/ (table "Last update: 30-Nov-2026", retrieved 2026-12-15T01:46:17Z).

| n | prior best radius | new radius | gain |
|---|---|---|---|
| 1846 | 0.021797128443 | 0.021797134099 | 5.656e-09 |
| 1849 | 0.021773844187 | 0.021773860659 | 1.647e-08 |
| 1850 | 0.021763244683 | 0.021763248093 | 3.410e-09 |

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

- **Verified (UTC):** `2026-12-15T07:11:51Z`
- **Strongest Prior Published Record Checked:** E. Specht, Packomania 'Circles in a circle' table, last update 30-Nov-2026, https://www.packomania.com/cci/ (reference [31], program cci, 1999-2026): r(1846)=0.021797128443, r(1849)=0.021773844187, r(1850)=0.021763244683. The bundle's radii are 0.021797134099, 0.021773860659 and 0.021763248093, all strictly larger. No published value that ties or beats them was found.
- **Live External Sources Checked:**
  - https://www.packomania.com/cci/ (table 'Last update: 30-Nov-2026'; rows 1846-1850 read by a web-fetch agent)
  - https://www.packomania.com/cci/txt/radius.txt (fetched directly; 1846: 0.021797128443, 1849: 0.021773844187, 1850: 0.021763244683)
  - https://www.packomania.com/pending-requests.html (14-Dec-2026; cci submissions by Karl Desfontaines and Ben Meadows)
  - https://www.packomania.com/ (front page)
  - https://arxiv.org/abs/2303.02650 (Geometric Batch Optimization, equal circles in a circle; search result only, targets n=300-1000)
  - https://arxiv.org/abs/1611.02323 (Quasi-physical Quasi-human algorithm; search result only, n<=320)
  - https://github.com/vidigoat/optimization-records (193 cci records; none for n=1846, 1849 or 1850)
  - https://github.com/Thanh-Van-2001/packomania-records-2026 (2,120 packings in other containers; no cci)
<!-- VERIFYHASH_PRIOR_ART_END -->
