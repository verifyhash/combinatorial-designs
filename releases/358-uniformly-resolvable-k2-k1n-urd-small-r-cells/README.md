# Uniformly resolvable (K2,K1,n)-URD(v;r,s) designs with small r for n = 5, 7, 9, 11

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25262045.svg)](https://doi.org/10.5281/zenodo.25262045)

## Problem

A **(K2,K1,n)-URD(v;r,s)** is a decomposition of the edge set of the complete graph
K_v into `r` parallel classes each consisting of K_2's (i.e. 1-factors) and `s`
parallel classes each consisting of copies of the star K_{1,n} (i.e. K_{1,n}-factors:
every vertex lies in exactly one star of the class).

Necessary conditions: `r = v - 1 - 2nx` and `s = (n+1)x` for an integer
`0 <= x <= floor((v-1)/(2n))`, with `v` even when `r > 0` and `(n+1) | v` when `s > 0`.

## New verified configurations

Each file `designs/urd_n<n>_v<v>_r<r>_s<s>.txt` lists the `s` K_{1,n}-factors
(one class per line, each star written `center,leaf,...,leaf`) followed by the `r`
1-factors (one class per line, each edge written `a,b`). Vertices are `0..v-1`.

Previously open cells, settled EXISTENT:

| n | v | r | s | live prior art for this v |
|---|---|---|---|---|
| 5 | 108 | 7 | 60 | v = m(n+1), m = 18: only r >= m+2n-1 = 27 known |
| 5 | 144 | 3 | 84 | m = 24: only r >= 33 known |
| 5 | 180 | 19 | 96 | m = 30: only r >= 39 known |
| 5 | 216 | 5 | 126 | m = 36: only r >= 45 known |
| 5 | 252 | 31 | 132 | m = 42: only r >= 51 known |
| 5 | 288 | 7 | 168 | m = 48: only r >= 57 known |
| 7 | 192 | 9 | 104 | m = 24: only r >= 37 known |
| 9 | 300 | 11 | 160 | m = 30: only r >= 47 known |
| 9 | 400 | 3 | 220 | m = 40: only r >= 57 known |
| 11 | 432 | 13 | 228 | m = 36: only r >= 57 known |

In eight of these -- (5;108;7,60), (5;144;3,84), (5;216;5,126), (5;288;7,168),
(7;192;9,104), (9;300;11,160), (9;400;3,220), (11;432;13,228) -- the value of `r`
is the **minimum** admissible one, `r = (v-1) mod 2n`, i.e. `s` is the maximum
possible number of K_{1,n}-factors for that v.

Known-true control cells, included as consistency checks (already covered by the
live prior art, r = 1 with v = 2(n+1) mod n(n+1)): (5;72;1,42), (7;128;1,72),
(9;200;1,110).

## Live prior art

Live source: <https://arxiv.org/abs/2504.15148> (retrieved 2026-12-16). For odd
n >= 5 the existence problem is stated there as still open and in progression;
designs on v = m(n+1) points are given only for r >= m+n-1 (m odd) and
r >= m+2n-1 (m even), and the case r = 1 is known for v = 2(n+1) (mod n(n+1)).
The fully settled cases n = 3 and n = 4 are not touched here. Every cell in the
table above has r strictly below the stated threshold for its v and is not of the
r = 1 form, so it was not settled by the live prior art, nor by any other source
located on 2026-12-16.

## Verification

```
python3 verify_urd.py designs
```

Exits 0 and prints `[VERIFY PASS]` only if, for every design: every K_{1,n}-factor
is a spanning collection of v/(n+1) vertex-disjoint copies of K_{1,n}, every
1-factor is a perfect matching, all classes are pairwise edge-disjoint, the union
of all classes is exactly E(K_v) with each edge used once, and the parameters
satisfy the necessary conditions. The script additionally runs fail-closed
mutation tests: deliberately corrupted witnesses must be rejected.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T00:38:16Z`
- **Strongest Prior Published Record Checked:** Jehyun Lee and Melissa Keranen, 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors' (arXiv:2504.15148, https://arxiv.org/abs/2504.15148, Apr 2025) establishes (K2,K1,n)-URD(v;r,s) for odd n>=3 and v=m(n+1) only for r >= m+n-1 (odd m>=3, Theorem 5.1) and r >= m+2n-1 (even m>=4, Theorem 5.2), explicitly leaving smaller r open; combined with Lee & Keranen (arXiv:2504.15142, https://arxiv.org/abs/2504.15142, Apr 2025) and Australas. J. Combin. 92(2) (2025) / arXiv:2312.09371 (https://arxiv.org/abs/2312.09371) which settle only the extremal r=1 case (v = 2(n+1) mod n(n+1)).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/src/2504.15148
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/src/2504.15142
  - https://arxiv.org/abs/2312.09371
  - https://digitalcommons.mtu.edu/etdr/1940/
  - https://doi.org/10.37099/mtu.dc.etdr/1940
  - https://api.openalex.org/works?search=uniformly+resolvable+decompositions+star+factors
<!-- VERIFYHASH_PRIOR_ART_END -->
