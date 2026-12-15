# (K_2,K_{1,5})-URD(180;9,102)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25260205.svg)](https://doi.org/10.5281/zenodo.25260205)

A **uniformly resolvable (K_2,K_{1,n})-decomposition** `(K_2,K_{1,n})-URD(v;r,s)` is a
partition of the edge set of the complete graph `K_v` into `r` resolution classes that
are perfect matchings (1-factors, blocks isomorphic to `K_2`) and `s` resolution
classes that are spanning `K_{1,n}`-factors (each a partition of the `v` vertices into
`v/(n+1)` vertex-disjoint `n`-stars).

Necessary conditions for odd `n` (with `x` a non-negative integer):

```
s = (n+1)x,   r = v - 1 - 2nx,   0 <= x <= floor((v-1)/(2n)),
v even if r > 0,   (n+1) | v if s > 0.
```

## New verified configuration

| n | v | r | s | x | status |
|---|---|---|---|---|---|
| 5 | 180 | 9 | 102 | 17 | **EXISTS** (this bundle) |

The 9 one-factors and 102 `K_{1,5}`-factors partition all `C(180,2) = 16110` edges
of `K_180`; each `K_{1,5}`-factor consists of 30 vertex-disjoint 5-stars.

## Live prior art

Live source: <https://arxiv.org/abs/2504.15148> (retrieved 2026-12-16).
For odd `n` and `v = m(n+1)`, that source settles `(r,s)` only for
`r >= m + n - 1` (`m` odd) and `r >= m + 2n - 1` (`m` even), and states explicitly
that the general problem "is still open and in progression".
Here `v = 180`, `n = 5`, `m = 30` is even, so the published threshold is
`r >= m + 2n - 1 = 39`. The configuration `r = 9` lies strictly below that threshold
and is therefore in the region left unresolved by the live source. The case `r = 1`
(all odd `n`) and the cases `n = 3`, `n = 4` are settled elsewhere and are not
affected. No published or preprint source was found settling `(180;9,102)`.

## Verification

```
python3 verify_urd_180_9_102.py
```

Prints `[VERIFY PASS]` and exits 0 only after expanding the witness to its full
explicit 111 resolution classes and checking that every class is a spanning factor of
the declared type and that the classes partition `E(K_180)` exactly; it also runs
seven fail-closed mutation tests.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T23:44:16Z`
- **Strongest Prior Published Record Checked:** Jehyun Lee and Melissa Keranen, 'Uniformly resolvable decompositions of K_v into 1-factors and odd n-star factors' (arXiv:2504.15148, 2025-04-21, https://arxiv.org/abs/2504.15148, Theorem 5.2): for odd n >= 3 and even m = v/(n+1) >= 4, settles (K_2,K_{1,n})-URD(v;r,s) only for r >= m + 2n - 1 (for v=180, n=5, m=30: r >= 39, i.e., s <= 84) and explicitly leaves r < m + 2n - 1 open; companion papers arXiv:2312.09371 (Australas. J. Combin. 92(2), 2025) and arXiv:2504.15142 settle only r=1 (inapplicable to v=180, where r == 9 mod 10).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2504.15148
  - https://arxiv.org/html/2504.15148v1
  - https://arxiv.org/abs/2504.15142
  - https://arxiv.org/abs/2312.09371
  - https://doi.org/10.37099/mtu.dc.etdr/1940
  - https://export.arxiv.org/api/query?search_query=all:%22uniformly+resolvable%22&sortBy=submittedDate&sortOrder=descending&max_results=20
  - https://api.openalex.org/works?filter=title.search:%22uniformly+resolvable%22&sort=publication_year:desc&per-page=50
  - https://api.crossref.org/works?query.title=uniformly+resolvable+star&rows=25&sort=published&order=desc
<!-- VERIFYHASH_PRIOR_ART_END -->
