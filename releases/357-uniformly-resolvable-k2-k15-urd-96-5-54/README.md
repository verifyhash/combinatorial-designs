# Uniformly resolvable (K2, K1,5)-URD(96; 5, 54)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25261371.svg)](https://doi.org/10.5281/zenodo.25261371)

## Definition

A **(K2, K1,n)-URD(v; r, s)** is a decomposition of the edge set of the
complete graph `K_v` into `r + s` parallel classes (spanning subgraphs whose
components partition the vertex set), of which exactly `r` classes consist of
copies of `K_2` (perfect matchings) and exactly `s` classes consist of copies
of the star `K_{1,n}`.

Necessary conditions (n odd): there is an integer `x` with
`0 <= x <= floor((v-1)/(2n))` such that `s = (n+1)x` and `r = v-1-2nx`;
`v` is even if `r > 0`; and `(n+1) | v` if `s > 0`.

## New verified configuration

| n | v  | r | s  | status |
|---|----|---|----|--------|
| 5 | 96 | 5 | 54 | **EXISTS** (explicit decomposition, this repository) |

Parameter check: `v = 96 = 16 * (5+1)`, `x = 9`, `s = 6*9 = 54`,
`r = 95 - 10*9 = 5`, and `6*5 + 10*54 = 570 = 6*95` edges.

## Comparison with the live prior art

Live source: arXiv:2504.15148v1 (retrieved 2026-12-16). For `v = m(n+1)` with
`n` odd and `m` even, the published existence results cover only

    r >= m + 2n - 1,

which for `n = 5`, `m = 16` (i.e. `v = 96`) means `r >= 25`. The paper states
explicitly that all pairs `(r, s)` with `r` below that bound are excluded, and
that the general `(K2,K1,n)-URD(v; r, s)` problem "is still open and in
progression". The case `r = 1` is settled separately for all odd `n`; the
cases `n = 3` and `n = 4` are settled completely.

The cell `(n, v, r, s) = (5, 96, 5, 54)` therefore lies strictly inside the
published open region (`1 < r = 5 < 25`) and is not implied by any of the
settled families: by the necessary conditions above each admissible pair
`(r, s)` is a separate existence question, so no monotone closure applies.

## Verification

    python3 verify_urd_96_5_54.py

Prints `[VERIFY PASS]` and exits 0 only if the design in `designs/` is an exact
decomposition: every factor is checked to be a spanning parallel class of the
correct type and size, and the multiset of all edges over all 59 factors is
checked to be exactly `E(K_96)` with every edge appearing exactly once. Four
fail-closed mutation tests are also run and must all be rejected.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T00:20:16Z`
- **Strongest Prior Published Record Checked:** Jehyun Lee and Melissa Keranen, 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors' (arXiv:2504.15148v1, 21 Apr 2025, https://arxiv.org/abs/2504.15148), Theorem 5.2: for v = m(n+1) with odd n >= 3 and even m >= 4, existence of (K2, K1,n)-URD(v; r, s) is established only for r >= m + 2n - 1 (for n = 5, m = 16, v = 96: r >= 25), explicitly excluding all pairs with r < 25. Companion results for r = 1 (arXiv:2312.09371 / Australas. J. Combin. 92(2), 2025, https://arxiv.org/abs/2312.09371; arXiv:2504.15142, https://arxiv.org/abs/2504.15142) do not apply to v = 96 (which is 6 mod 30, so r_min = 5).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/html/2504.15148v1
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/html/2504.15142v1
  - https://arxiv.org/abs/2312.09371
  - https://arxiv.org/html/2312.09371v1
  - https://export.arxiv.org/api/query?search_query=all:%22uniformly+resolvable%22+AND+(all:star+OR+all:K_2)
  - https://api.openalex.org/works?filter=title.search:%22uniformly+resolvable%22
<!-- VERIFYHASH_PRIOR_ART_END -->
