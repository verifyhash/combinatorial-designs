# Point set with few convex 5-holes: 18 points with 20

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25171523.svg)](https://doi.org/10.5281/zenodo.25171523)

A *convex 5-hole* (empty convex pentagon) of a finite planar point set P in general position
(no three points collinear) is a set of five points of P in convex position whose convex hull
contains no further point of P. Let h5(n) be the minimum number of convex 5-holes over all sets
of n points in general position (OEIS A276096).

This dataset contains one explicit integer point set:

| n  | convex 5-holes in this dataset | best published upper bound on h5(n) | file |
|----|-------------------------------:|------------------------------------:|------|
| 18 | **20** | 21 | `sets/five_holes_18_points_20.txt` |

Hence h5(18) <= 20.

## Prior art (as retrieved)

- OEIS A276096, https://oeis.org/A276096, retrieved 2026-12-14T00:37:13Z (revision 38): terms
  0,0,0,0,0,0,0,0,0,1,2,3,3,6,9,11 for n = 1..16; no terms for n >= 17.
- arXiv:1703.05253, "A superlinear lower bound on the number of 5-holes", Table 1,
  https://arxiv.org/abs/1703.05253, PDF retrieved 2026-12-14T00:37:19Z: h5(17) <= 16, h5(18) <= 21,
  h5(19) <= 26, h5(20) <= 33.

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
all C(18,5) five-point subsets, counts those that are in convex position and contain no other
point of the set, and compares the count with the claimed value. It then runs fail-closed
mutation tests (a dropped point, a collinear triple and a point moved into a different cell of the
line arrangement must each be rejected) and prints `[VERIFY PASS]`.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T00:53:48Z`
- **Strongest Prior Published Record Checked:** h5(18) <= 21: Aichholzer et al., "A superlinear lower bound on the number of 5-holes" (SoCG 2017 / JCTA 2020, arXiv:1703.05253, Table 1). Scheucher's small-values page also lists h5(18) as "..21" (seen only in a search snippet; the page now returns 404). OEIS A276096 has no terms for n >= 17. I found nothing published with 20 or fewer 5-holes on 18 points.
- **Live External Sources Checked:**
  - https://oeis.org/A276096
  - https://arxiv.org/abs/1703.05253
  - https://page.math.tu-berlin.de/~scheuch/supplemental/ES/smallvalues
  - https://arxiv.org/abs/2603.18484
  - https://arxiv.org/abs/2311.03645
  - https://arxiv.org/abs/1807.10848
  - https://arxiv.org/abs/1111.5656
  - https://drops.dagstuhl.de/opus/volltexte/2017/7200/
<!-- VERIFYHASH_PRIOR_ART_END -->
