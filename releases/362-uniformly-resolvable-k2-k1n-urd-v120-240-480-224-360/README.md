# Uniformly resolvable (K_2, K_{1,n})-URD(v; r, s) designs for (v,r) = (120,9), (240,9), (480,9), (224,13), (360,17)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25264384.svg)](https://doi.org/10.5281/zenodo.25264384)

## Definition

A **(K_2, K_{1,n})-URD(v; r, s)** is a partition of the edge set of the complete
graph K_v into r + s *resolution classes*, where

* each of the r classes is a **1-factor** of K_v (a perfect matching spanning all v vertices), and
* each of the s classes is a **K_{1,n}-factor** of K_v (v/(n+1) vertex-disjoint
  stars K_{1,n} whose vertices together are all v vertices).

Necessary conditions (n odd): s = (n+1)x and r = v - 1 - 2nx for some integer
x with 0 <= x <= floor((v-1)/(2n)); v is even when r > 0; (n+1) | v when s > 0.

## New verified results

| n | v | r | s | status |
|---|---|---|---|--------|
| 5 | 120 | 9 | 66 | **EXISTS** (new) |
| 5 | 240 | 9 | 138 | **EXISTS** (new) |
| 5 | 480 | 9 | 282 | **EXISTS** (new) |
| 7 | 224 | 13 | 120 | **EXISTS** (new) |
| 9 | 360 | 17 | 190 | **EXISTS** (new) |

In every case r = 2n - 1 equals (v-1) mod 2n, i.e. the **smallest value of r**
permitted by the necessary conditions for that v (equivalently, the largest
admissible number s of star classes).

## Comparison with the live prior art

Live source: J. Lee, M. Keranen, *Uniformly resolvable decompositions of K_v
into 1-factors and odd n-star factors*, arXiv:2504.15148v1 (retrieved
2026-12-16). Writing m = v/(n+1), that work settles (K_2, K_{1,n})-URD(v; r, s)
for odd n only when

* r >= m + n - 1 (m odd), or
* r >= m + 2n - 1 (m even),

and states that the general problem "is still open and in progression". The
case r = 1 (all odd n) and the cases n = 3, n = 4 are known from earlier work.

All five cells above lie strictly below those thresholds and were not settled
by the live source or by any other record located online as of 2026-12-16:

| n | v | m = v/(n+1) | published threshold on r | r here |
|---|---|---|---|---|
| 5 | 120 | 20 | 29 | 9 |
| 5 | 240 | 40 | 49 | 9 |
| 5 | 480 | 80 | 89 | 9 |
| 7 | 224 | 28 | 41 | 13 |
| 9 | 360 | 36 | 53 | 17 |

Since r = 2n - 1 is minimal for each v listed, these results are not dominated
by, and do not follow from, any admissible larger-r cell for the same v.

## Data

`designs/urd_n<n>_v<v>_r<r>_s<s>.json` — one file per design, with keys
`n`, `v`, `r`, `s`, `one_factors` (list of r lists of `[u, w]` edges) and
`star_factors` (list of s lists of `[center, [leaf_1, ..., leaf_n]]`).
Vertices are the integers 0, ..., v-1.

## Verification

```
python3 verify_urd_k2_odd_star.py
```

Exits 0 and prints `[VERIFY PASS]` only if, for every file in `designs/`,
every 1-factor is a perfect matching on {0,...,v-1}, every star factor is a
spanning set of v/(n+1) vertex-disjoint K_{1,n}'s, the r + s classes partition
E(K_v) exactly (each of the v(v-1)/2 pairs covered exactly once, no repeats),
and the declared (n, v, r, s) satisfy the necessary conditions. The script also
runs fail-closed mutation tests: five corrupted copies of a design must each be
rejected. No external dependencies.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T02:06:16Z`
- **Strongest Prior Published Record Checked:** J. Lee and M. Keranen, 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors', arXiv:2504.15148v1 (21 Apr 2025, https://arxiv.org/abs/2504.15148), Theorem 5.1 & Theorem 5.2: settles (K_2, K_{1,n})-URD(v; r, s) for odd n >= 3 only for r >= m + n - 1 (odd m = v/(n+1) >= 3) and r >= m + 2n - 1 (even m >= 4), explicitly leaving r < m + 2n - 1 (i.e., r < 29, 49, 89, 41, 53 for these five v values) open; companion paper arXiv:2504.15142v1 (https://arxiv.org/abs/2504.15142) settles only r = 1 (which is inadmissible for v == 0 mod 2n). Complete solutions were previously known only for n = 3 (Chen & Cao, Discrete Math. 339, 2016) and n = 4 (Keranen, Kreher, Milici, Tripodi, Australas. J. Combin. 76(1), 2020).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/html/2504.15148v1
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/html/2504.15142v1
  - https://arxiv.org/abs/2312.09371
  - https://export.arxiv.org/api/query?search_query=all:%22uniformly+resolvable%22&sortBy=submittedDate&sortOrder=descending&max_results=20
  - https://doi.org/10.2298/FIL2505717W
<!-- VERIFYHASH_PRIOR_ART_END -->
