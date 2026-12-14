# Point set with few convex 5-holes: 19 points with 24

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25170897.svg)](https://doi.org/10.5281/zenodo.25170897)

A *convex 5-hole* (empty convex pentagon) of a finite planar point set P in general position
(no three points collinear) is a set of five points of P in convex position whose convex hull
contains no further point of P. Let h5(n) be the minimum number of convex 5-holes over all sets
of n points in general position (OEIS A276096).

This dataset contains one explicit integer point set:

| n  | convex 5-holes in this dataset | best published upper bound on h5(n) | file |
|----|-------------------------------:|------------------------------------:|------|
| 19 | **24** | 26 | `sets/five_holes_19_points_24.txt` |

Hence h5(19) <= 24.

The set is invariant under the linear map (x, y) -> (-y, x - y) of order 3: it consists of the
origin (last line of the file) and six orbits of three points each (lines 1-3, 4-6, ..., 16-18).

## Prior art (as retrieved)

- OEIS A276096, https://oeis.org/A276096, retrieved 2026-12-14T00:29:22Z (revision 38): terms
  0,0,0,0,0,0,0,0,0,1,2,3,3,6,9,11 for n = 1..16; no terms for n >= 17.
- arXiv:1703.05253, "A superlinear lower bound on the number of 5-holes", Table 1,
  https://arxiv.org/abs/1703.05253, PDF retrieved 2026-12-14T00:29:30Z: h5(17) <= 16, h5(18) <= 21,
  h5(19) <= 26, h5(20) <= 33.
- The earlier dataset `convex-5-holes-19-points-25-20-points-32` of this series contains a
  19-point set with 25 convex 5-holes; the present set has one fewer.

The comparison in the table is against the published table. The value in this dataset is an upper
bound only; no claim of optimality is made.

## Data format

The file in `sets/` has one point per line: two integers `x y`.

## Verification

```
python3 verify_five_holes.py
```

The verifier uses Python integers only and no third-party packages. It checks the number of
points, checks by exact orientation determinants that no three points are collinear, enumerates
all C(19,5) five-point subsets, counts those that are in convex position and contain no other
point of the set, and compares the count with the claimed value. It then runs fail-closed
mutation tests (a dropped point, a collinear triple and a point moved into a different cell of the
line arrangement must each be rejected) and prints `[VERIFY PASS]`.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T00:44:06Z`
- **Strongest Prior Published Record Checked:** The best published bound is h5(19) <= 26. It comes from Aichholzer, Balko, Hackl, Kynčl, Parada, Scheucher, Valtr, Vogtenhuber, "A superlinear lower bound on the number of 5-holes" (SoCG 2017 / JCTA; arXiv:1703.05253, Table 1). The same value is repeated in arXiv:2603.18484 (2026), Table 1, and in Scheucher's small-values table. I found no published 19-point set with 25 or fewer 5-holes; the only one is the bundle's own earlier dataset with 25.
- **Live External Sources Checked:**
  - https://oeis.org/A276096 (terms through n=16; no n=19 term)
  - https://arxiv.org/abs/1703.05253 (Aichholzer et al., A superlinear lower bound on the number of 5-holes, Table 1: h5(19) <= 26)
  - https://arxiv.org/html/2603.18484v1 (Astudillo-Marbán & Solé-Pi, There are many 5-holes, 2026, Table 1: h5(19) <= 26)
  - https://page.math.tu-berlin.de/~scheuch/supplemental/ES/smallvalues (Scheucher small-values table; search snippet shows n=19 entry ending in 26; page now returns 404)
  - https://arxiv.org/pdf/2610.23553 (Nicolas, Visibility Sets, Empty Pentagons..., 2026; no h5(19) bound found)
  - https://arxiv.org/pdf/1807.10848 (Scheucher, Two disjoint 5-holes; not about h5(19))
<!-- VERIFYHASH_PRIOR_ART_END -->
