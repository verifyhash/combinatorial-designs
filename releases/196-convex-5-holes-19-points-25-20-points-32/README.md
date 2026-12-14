# Point sets with few convex 5-holes: 19 points with 25 and 20 points with 32

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25170595.svg)](https://doi.org/10.5281/zenodo.25170595)

A *convex 5-hole* (empty convex pentagon) of a finite planar point set P in general position
(no three points collinear) is a set of five points of P in convex position whose convex hull
contains no further point of P. Let h5(n) be the minimum number of convex 5-holes over all sets
of n points in general position (OEIS A276096).

This dataset contains two explicit integer point sets:

| n  | convex 5-holes in this dataset | best published upper bound on h5(n) | file |
|----|-------------------------------:|------------------------------------:|------|
| 19 | **25** | 26 | `sets/five_holes_19_points_25.txt` |
| 20 | **32** | 33 | `sets/five_holes_20_points_32.txt` |

Hence h5(19) <= 25 and h5(20) <= 32.

## Prior art (as retrieved)

- OEIS A276096, https://oeis.org/A276096, retrieved 2026-12-14T00:22:25Z (revision 38): terms
  0,0,0,0,0,0,0,0,0,1,2,3,3,6,9,11 for n = 1..16; no terms for n >= 17.
- arXiv:1703.05253, "A superlinear lower bound on the number of 5-holes", Table 1,
  https://arxiv.org/abs/1703.05253, PDF retrieved 2026-12-14T00:22:31Z: h5(17) <= 16, h5(18) <= 21,
  h5(19) <= 26, h5(20) <= 33.

The comparison above is against that table. The values in this dataset are upper bounds only;
no claim of optimality is made.

## Data format

Each file in `sets/` has one point per line: two integers `x y`.

## Verification

```
python3 verify_five_holes.py
```

The verifier uses Python integers only and no third-party packages. For each file it checks the
number of points, checks by exact orientation determinants that no three points are collinear,
enumerates all C(n,5) five-point subsets, counts those that are in convex position and contain no
other point of the set, and compares the count with the claimed value. It then runs fail-closed
mutation tests (a dropped point, a collinear triple and a point moved into a different cell of the
line arrangement must each be rejected) and prints `[VERIFY PASS]`.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T00:36:52Z`
- **Strongest Prior Published Record Checked:** h5(19) <= 26 and h5(20) <= 33, from Table 1 of Aichholzer et al., 'A superlinear lower bound on the number of 5-holes' (arXiv:1703.05253; SoCG 2017 / JCTA 2020). The same values are reproduced unchanged as state of the art in arXiv:2603.18484 (March 2026). OEIS A276096 has no terms beyond n=16. No source found with fewer than 26 (n=19) or 33 (n=20).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1703.05253 (Aichholzer, Balko, Hackl, Kynčl, Parada, Scheucher, Valtr, Vogtenhuber, 'A superlinear lower bound on the number of 5-holes'; Table 1 read via https://arxiv.org/html/1703.05253v3: h5(17..20) <= 16, 21, 26, 33)
  - https://oeis.org/A276096 (terms 0,0,0,0,0,0,0,0,0,1,2,3,3,6,9,11 for n=1..16; no terms for n>=17)
  - https://arxiv.org/abs/2603.18484 (Astudillo-Marbán, Solé-Pi, 'There are many 5-holes', March 2026; its Table 1 still lists <=16, <=21, <=26, <=33 for n=17..20)
  - https://page.math.tu-berlin.de/~scheuch/supplemental/ES/smallvalues (Scheucher small-values page; search snippet only, shows upper bounds 26 and 33 for n=19, 20; the /suppl/ URL variant returned 404 on direct fetch)
  - https://arxiv.org/abs/1807.10848 (Scheucher, 'Two disjoint 5-holes in point sets'; different quantity h(5,5), not comparable)
  - https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2017.8 (SoCG 2017 version of the superlinear lower bound paper)
  - Searches of eprint.iacr.org, cryptographic venues and circuit benchmark repos are not applicable: this is a discrete-geometry point-set dataset, not a circuit; no .slp files or circuits/index.json exist in the bundle
<!-- VERIFYHASH_PRIOR_ART_END -->
