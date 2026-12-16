# (K2, K1,5)-URD(24; 3, 12)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25263607.svg)](https://doi.org/10.5281/zenodo.25263607)

## Problem

A *uniformly resolvable decomposition* `(K2, K_{1,n})-URD(v; r, s)` is a partition of the
edge set of the complete graph `K_v` into `r + s` resolution classes (spanning subgraphs),
such that `r` classes consist only of copies of `K2` (i.e. are 1-factors / perfect matchings)
and `s` classes consist only of copies of the star `K_{1,n}` (i.e. are `K_{1,n}`-factors).

The necessary conditions require `r = v - 1 - 2nx`, `s = (n+1)x` for an integer
`0 <= x <= floor((v-1)/(2n))`, with `v` even whenever `r > 0` and `(n+1) | v` whenever `s > 0`.

## New verified configuration

| n | v | r | s | status in live prior art | this record |
|---|---|---|---|--------------------------|-------------|
| 5 | 24 | 3 | 12 | open (not covered) | **EXISTS** (explicit decomposition) |

The live source gives solutions for `v = m(n+1)` only for `r >= m + n - 1` (`m` odd) and
`r >= m + 2n - 1` (`m` even), and explicitly excludes all `(r, s)` with `r` below those
thresholds. For `n = 5`, `v = 24` one has `m = 4` (even), so the published threshold is
`r >= 13`; the cell `(r, s) = (3, 12)` lies strictly below it and is stated to be open
("the general `(K2,K_{1,n})-URD(v; r, s)` is still open and in progression").
Settled elsewhere in the literature: `n = 3`, `n = 4`, and `r = 1` for all odd `n`
(for `n = 5`, `r = 1` additionally forces `v == 12 (mod 30)`, which excludes `v = 24`).
`r = 3` with `v = 24`, `n = 5` is therefore not settled by any of those results.

`(24; 3, 12)` is the smallest `v` in the unresolved small-`r` region for `n = 5`.

## Data

`designs/urd_24_3_12_n5.json` — point set `{0,...,23}`, the 3 one-factors
(each 12 edges) and the 12 `K_{1,5}`-factors (each 4 stars, given as
`[center, leaf, leaf, leaf, leaf, leaf]`). Total: `3*12 + 12*20 = 276 = C(24,2)` edges.

## Verification

```
python3 verify_urd_24_3_12_n5.py
```

Exits 0 and prints `[VERIFY PASS]` only if all 3 one-factors are perfect matchings,
all 12 star classes are spanning sets of 4 vertex-disjoint 5-stars, and the 15 classes
partition `E(K_24)` exactly (every one of the 276 edges exactly once). Five fail-closed
mutation tests confirm the checker rejects perturbed inputs.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T01:32:16Z`
- **Strongest Prior Published Record Checked:** Lee & Keranen (Apr 2025), 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors', arXiv:2504.15148 (https://arxiv.org/abs/2504.15148), Theorem 5.2 solves (K_2, K_{1,n})-URD(v; r, s) for v = m(n+1) (odd n >= 3, even m >= 4) only for r >= m + 2n - 1 (for n = 5, v = 24, m = 4: r >= 13, covering only (24; 23, 0) and (24; 13, 6) and explicitly excluding r < 13). Companion results Lee & Keranen (AJC 92(2) 2025 / arXiv:2312.09371, https://arxiv.org/abs/2312.09371) and Lee & Keranen (arXiv:2504.15142, https://arxiv.org/abs/2504.15142) solve only r = 1 (requiring v == 12 mod 30 for n = 5, excluding v = 24); Lee's 2025 PhD dissertation (https://doi.org/10.37099/mtu.dc.etdr/1940) confirms the small-r (r >= 3) regime remains open.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/html/2504.15148v1
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/html/2504.15142v1
  - https://arxiv.org/abs/2312.09371
  - https://arxiv.org/html/2312.09371v1
  - https://doi.org/10.37099/mtu.dc.etdr/1940
  - https://ajc.maths.uq.edu.au/volumes/92
<!-- VERIFYHASH_PRIOR_ART_END -->
