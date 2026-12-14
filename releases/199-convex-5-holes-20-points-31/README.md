# Point set with few convex 5-holes: 20 points with 31

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25171782.svg)](https://doi.org/10.5281/zenodo.25171782)

A *convex 5-hole* (empty convex pentagon) of a finite planar point set P in general position
(no three points collinear) is a set of five points of P in convex position whose convex hull
contains no further point of P. Let h5(n) be the minimum number of convex 5-holes over all sets
of n points in general position (OEIS A276096).

This dataset contains one explicit integer point set:

| n  | convex 5-holes in this dataset | best published upper bound on h5(n) | file |
|----|-------------------------------:|------------------------------------:|------|
| 20 | **31** | 33 | `sets/five_holes_20_points_31.txt` |

Hence h5(20) <= 31.

## Prior art (as retrieved)

- OEIS A276096, https://oeis.org/A276096, retrieved 2026-12-14T00:52:55Z (revision 38): terms
  0,0,0,0,0,0,0,0,0,1,2,3,3,6,9,11 for n = 1..16; no terms for n >= 17.
- arXiv:1703.05253, "A superlinear lower bound on the number of 5-holes", Table 1,
  https://arxiv.org/abs/1703.05253, PDF retrieved 2026-12-14T00:55:38Z: h5(17) <= 16, h5(18) <= 21,
  h5(19) <= 26, h5(20) <= 33.
- The earlier dataset `convex-5-holes-19-points-25-20-points-32` of this series contains a
  20-point set with 32 convex 5-holes; the present set has one fewer.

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
all C(20,5) five-point subsets, counts those that are in convex position and contain no other
point of the set, and compares the count with the claimed value. It then runs fail-closed
mutation tests (a dropped point, a collinear triple and a point moved into a different cell of the
line arrangement must each be rejected) and prints `[VERIFY PASS]`.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T01:02:00Z`
- **Strongest Prior Published Record Checked:** h5(20) <= 33: Aichholzer et al., 'A superlinear lower bound on the number of 5-holes', SoCG 2017 / arXiv:1703.05253, Table 1. The same bound is repeated in arXiv:2603.18484 (2026). No public source found states a 20-point set with 31 or fewer convex 5-holes. OEIS A276096 gives no term for n >= 17.
- **Live External Sources Checked:**
  - https://oeis.org/A276096 (terms through n=16; no terms for n>=17)
  - https://arxiv.org/abs/1703.05253 (Aichholzer, Balko, Hackl, Kynčl, Parada, Scheucher, Valtr, Vogtenhuber, 'A superlinear lower bound on the number of 5-holes', Table 1: h5(20) <= 33)
  - https://arxiv.org/abs/2603.18484 ('There are many 5-holes', 2026; reproduces the same small-n table, h5(20) <= 33)
  - https://arxiv.org/pdf/1807.10848 (Scheucher, 'Two disjoint 5-holes in point sets')
  - https://arxiv.org/abs/1111.5656 (Aichholzer, Hackl, Vogtenhuber, 'On 5-gons and 5-holes')
  - https://page.math.tu-berlin.de/~scheuch/supplemental/5holes/smallvalues/ (Scheucher's example sets for n<=40; returned HTTP 404 on every fetch attempt, so its n=20 entry could not be read)
  - https://scheucher.dev/files/theses/dissertation_2020.pdf (listed in search results only)
<!-- VERIFYHASH_PRIOR_ART_END -->
