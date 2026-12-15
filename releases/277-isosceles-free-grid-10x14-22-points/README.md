# 22 points in the 10 x 14 grid with no isosceles triangle

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25219670.svg)](https://doi.org/10.5281/zenodo.25219670)

**Statement.** There is a set of 22 points of the 10 x 14 integer grid such that no three distinct
points form an isosceles triangle (non-collinear triples with two equal sides). Hence
T(10,14) = T(14,10) >= 22 for the array OEIS A271914.

**Prior art.** OEIS A271914 (https://oeis.org/A271914, b-file retrieved 2026-12-14T21:30:47Z) lists
T(n,k) exactly for n+k <= 23 (terms 1..253). The cell T(10,14) (antidiagonal n+k = 24) is not listed.
The best lower bound implied by the listed table is 20, by monotonicity
T(10,14) >= max(T(10,13), T(9,14)) = max(20, 20) = 20 (the bound T(n,k) >= max(n,k) gives only 14).

| cell | implied by live table | this bundle |
|------|----------------------|-------------|
| T(10,14) | >= 20 | >= 22 |

This is a lower bound only; the exact value is not claimed (the conjectured upper bound n+k-1 is 23).

**Witness.** `sets/grid_10x14_22.txt`: first line `10 14`, then 10 rows of 14 characters (1 = chosen).

```
01111111111110
10000000000001
10000000000001
00000000000000
00000000000000
00000000000000
10000000000001
00000000000000
10000000000001
10000000000001
```

**Verification.** `python3 verify_isosceles_free.py` enumerates all triples of chosen points, rejects any
non-collinear triple with two equal squared side lengths, confirms the count, and runs fail-closed
mutation tests (a planted isosceles triple (0,0),(2,0),(1,1), wrong dimensions, wrong counts are rejected).
It also reports that no single point can be added. Prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T02:49:23Z`
- **Strongest Prior Published Record Checked:** OEIS A271914 (https://oeis.org/A271914, b-file by C. W. Wu and A. C. Özgen, terms 1..253, n+k <= 23). T(10,14) is not listed. The best bound implied by monotonicity (Wu, arXiv:1605.00180, Lemma 4) is T(10,14) >= max(T(10,13), T(9,14)) = 20. No published explicit value or lower bound for T(10,14) was found.
- **Live External Sources Checked:**
  - https://oeis.org/A271914 (live entry, comments, formulas, revision history)
  - https://oeis.org/A271914/b271914.txt (live b-file, parsed in full: terms 1..253, i.e. n+k <= 23)
  - https://oeis.org/A271914/a271914_2.txt (Özgen, witnesses and method for a(124), a(133), a(179)-a(253); definition and value tables read, pattern-searched for lower bounds beyond n+k = 23)
  - https://oeis.org/A271907 and https://oeis.org/A271907/a271907.txt (square-grid diagonal)
  - https://arxiv.org/abs/1605.00180 (C. W. Wu, Section 6: T(n,k) properties and constructions)
  - https://arxiv.org/abs/2611.35008 (Korsky, Avoiding Isosceles Triangles in the Integer Grid; asymptotic linear bound)
  - https://arxiv.org/abs/2610.04194 (Sparse coloring for isosceles-free grids; keyword search of text)
  - https://arxiv.org/abs/2606.26399 (Geometry-Aware MCTS; keyword search of text, square grids)
<!-- VERIFYHASH_PRIOR_ART_END -->
