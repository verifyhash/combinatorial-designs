# Number of maximal independent vertex sets in the 12 x 12 and 13 x 13 torus grid graphs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25248643.svg)](https://doi.org/10.5281/zenodo.25248643)

## Problem

The *n x n torus grid graph* is the Cartesian product `C_n [] C_n` of two cycles
of length `n`: its vertex set is `Z_n x Z_n`, and `(r, c)` is adjacent to
`(r+1, c)`, `(r-1, c)`, `(r, c+1)` and `(r, c-1)`, all indices taken modulo `n`.

A set `S` of vertices is a *maximal independent vertex set* if no two vertices of
`S` are adjacent and no vertex outside `S` can be added without destroying that
property; equivalently, `S` is an independent dominating set.

`a(n)` denotes the number of maximal independent vertex sets of `C_n [] C_n`
(OEIS [A321250](https://oeis.org/A321250)).

## New exact values

| n | a(n) | status |
|---|------|--------|
| 12 | 122265164050812 | **new** |
| 13 | 34294930940467990 | **new** |

## Comparison with prior art

The live OEIS entry [A321250](https://oeis.org/A321250) (retrieved 2026-12-15)
listed the data line

```
1, 2, 6, 42, 220, 3644, 62272, 1794762, 83280570, 6210321492, 682849731586
```

that is, `a(1) .. a(11)`. The entry carries the keyword `more` and provides no
b-file, no formula and no generating function, so the largest previously
published value was `a(11) = 682849731586`.

No value of `a(12)` or `a(13)` appears in the literature. In particular
*Statistics of maximal independent sets in grid-like graphs*
([arXiv:2506.22317](https://arxiv.org/abs/2506.22317)) gives no exact counts for
`C_m [] C_n`; its Theorem 2.6 only proves that `|MIS(H [] C_n)|` is even for
every graph `H` without isolated vertices, a parity property that both new
values satisfy and that the verification script re-checks.

The full table of exact values for `n = 1 .. 13` is in
[`graphs/A321250.txt`](graphs/A321250.txt).

## Verification

`verify_a321250.py` uses only the Python standard library and performs an exact
re-derivation in unbounded integer arithmetic. It prints `[VERIFY PASS]` and
exits 0 only when every checked value matches, and it includes fail-closed
mutation tests — dropping the domination requirement, dropping the independence
requirement, bypassing the symmetry reduction, and perturbing a claimed value —
all of which must be rejected. For `n = 3` and `n = 4` the values are
additionally confirmed against a brute-force enumeration of all `2^(n^2)`
vertex subsets.

```
python3 verify_a321250.py                                            # n = 3..13 (compute-heavy)
python3 verify_a321250.py --nmin 3 --nmax 8                          # fast subset, includes brute force
python3 verify_a321250.py --nmin 12 --nmax 13 --skip-brute --lanes 512
```

All eleven previously published terms `a(1) .. a(11)` are reproduced exactly by
the same procedure.

## Files

- `graphs/A321250.txt` — exact values `a(n)` for `n = 1 .. 13`
- `verify_a321250.py` — zero-dependency exact verifier
- `MANIFEST.json`, `CITATION.cff`, `.zenodo.json`, `LICENSE`

## Author

VerifyHash — <https://verifyhash.com> — <hello@verifyhash.com>

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T17:22:27Z`
- **Strongest Prior Published Record Checked:** OEIS A321250 (revision #40, 2026-06-28, https://oeis.org/A321250) lists exact terms a(1)..a(11) only, with largest known term a(11) = 682849731586 contributed by Jash Doshi (2026-06-23, also documented in https://github.com/c0mpli/maya/blob/main/contributions.md); no pending OEIS draft exists and arXiv:2506.22317 (https://arxiv.org/abs/2506.22317) gives parity only (Theorem 2.6) with no exact counts for a(12) or a(13).
- **Live External Sources Checked:**
  - https://oeis.org/A321250
  - https://oeis.org/search?q=id:A321250&fmt=text
  - https://oeis.org/A321250/b321250.txt
  - https://oeis.org/history?seq=A321250
  - https://oeis.org/draft/A321250
  - https://github.com/c0mpli/maya/blob/main/contributions.md
  - https://arxiv.org/abs/2506.22317
  - https://arxiv.org/html/2506.22317v1
<!-- VERIFYHASH_PRIOR_ART_END -->
