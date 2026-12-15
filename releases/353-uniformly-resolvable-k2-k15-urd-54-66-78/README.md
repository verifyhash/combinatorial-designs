# Uniformly resolvable (K_2, K_{1,5})-decompositions URD(K_v; r, s) of K_54, K_66 and K_78

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25259085.svg)](https://doi.org/10.5281/zenodo.25259085)

## Definition

A **(K_2, K_{1,n})-URD(K_v; r, s)** is a partition of the edge set of the complete
graph K_v into r + s spanning subgraphs (factors), of which exactly r are
1-factors (perfect matchings of K_v) and exactly s are K_{1,n}-factors
(factors whose every connected component is a star K_{1,n} on n+1 vertices).

Necessary conditions (Lemma 2.1 of the live source): if a (K_2, K_{1,n})-URD(K_v; r, s)
with n odd exists, then for some integer x with 0 <= x <= floor((v-1)/(2n)),

    s = (n+1)x,    r = v - 1 - 2nx,

with v even whenever r > 0 and (n+1) | v whenever s > 0.

## New verified results

The three admissible triples below are settled **EXISTS** by the explicit designs
in `designs/`. Each has n = 5, v = 6m with m odd, and r = m - n - 1.

| v  | n | m  | r | s  | x | status |
|----|---|----|---|----|---|--------|
| 54 | 5 | 9  | 3 | 30 | 5 | EXISTS |
| 66 | 5 | 11 | 5 | 36 | 6 | EXISTS |
| 78 | 5 | 13 | 7 | 42 | 7 | EXISTS |

## Comparison with the live prior art

Live source: arXiv:2504.15148v1 (only version, submitted 21 Apr 2025), retrieved
2026-12-15.

* Theorem 5.1 of that paper gives, for v = m(n+1) with n odd and m odd, a
  (K_2, K_{1,n})-URD(K_v; r, s) for every pair with
  r = 2n*l + (m + n - 1), s = (n+1)((m-1)/2 - l), l >= 0 — that is, only for
  r >= m + n - 1. All admissible pairs with smaller r are explicitly excluded
  there, and the paper states that the general (K_2, K_{1,n})-URD problem
  "is still open and in progression", the standard methods being inapplicable
  when the number of 1-factors is small.
* The companion preprint arXiv:2504.15142 settles the extremal case r = 1 only.
  The cases n = 3 (Chen & Cao, Discrete Math. 339 (2016) 2056-2062) and n = 4 are
  settled elsewhere. No later work on this problem was found (no citing works
  indexed; the 2025 Michigan Tech PhD thesis etdr/1940 restates small r > 1 with
  odd n as remaining open).

For each v in {54, 66, 78} with n = 5, the admissible pairs are those with
x <= floor((v-1)/10); the pair with the largest x (equivalently the smallest
positive r, namely r = m - n - 1) is the unique one lying below the Theorem 5.1
threshold. The designs here settle exactly those pairs, so each of
(v, n) = (54, 5), (66, 5) and (78, 5) is now completely determined: a
(K_2, K_{1,5})-URD(K_v; r, s) exists for every pair (r, s) satisfying the
necessary conditions.

## Data format

Each file in `designs/` records v, n, m, r, s and two base objects over Z_v:
`short_star` (a star, given as centre followed by its n leaves) and
`base_star_factor` (a list of m stars in the same format). The verifier expands
these into all r + s factors and checks the full decomposition from scratch.

## Verification

```
python3 verify_urd_k2_k1n_odd_small_r.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every design, the necessary
conditions hold, every one of the s star factors is a spanning union of m
vertex-disjoint K_{1,5}'s, every one of the r 1-factors is a perfect matching,
and the r + s factors partition E(K_v) exactly (each of the v(v-1)/2 edges once).
Five fail-closed mutation tests are also run and must all be rejected.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T23:06:22Z`
- **Strongest Prior Published Record Checked:** J. Lee and M. Keranen, 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors' (arXiv:2504.15148v1, 21 Apr 2025, https://arxiv.org/abs/2504.15148), Theorem 5.1 settles (K_2, K_{1,n})-URD(K_v; r, s) for v = m(n+1) with odd n >= 3 and odd m >= 3 only for r >= m + n - 1 (explicitly excluding all r < m + n - 1); companion preprints J. Lee and M. Keranen, arXiv:2504.15142v1 (https://arxiv.org/abs/2504.15142) and arXiv:2312.09371 / Australas. J. Combin. 92(2) (2025) 116-141 (https://arxiv.org/abs/2312.09371) settle only r = 1; J. Lee's 2025 PhD dissertation (https://digitalcommons.mtu.edu/etdr/1940) confirms small r > 1 remains open for odd n >= 5.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/html/2504.15148v1
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/html/2504.15142v1
  - https://arxiv.org/abs/2312.09371
  - https://arxiv.org/html/2312.09371v1
  - https://digitalcommons.mtu.edu/etdr/1940
  - https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2504.15148
<!-- VERIFYHASH_PRIOR_ART_END -->
