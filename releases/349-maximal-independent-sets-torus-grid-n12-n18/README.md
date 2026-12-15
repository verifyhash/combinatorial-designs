# Maximal independent vertex sets in the n x n torus grid graph: exact values for n = 12 to 18 (OEIS A321250)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25249005.svg)](https://doi.org/10.5281/zenodo.25249005)

## Problem

The *n x n torus grid graph* is the Cartesian product `C_n x C_n` of two cycles: its
vertices are the pairs `(i, j)` with `i, j` in `Z_n`, and `(i, j)` is adjacent to
`(i +/- 1, j)` and `(i, j +/- 1)`, indices taken modulo `n`.

A set `S` of vertices is a **maximal independent vertex set** if no two vertices of `S`
are adjacent and `S` is not properly contained in another independent set — equivalently,
`S` is independent and every vertex outside `S` has a neighbour in `S`.

`a(n)` is the number of maximal independent vertex sets of `C_n x C_n`
([OEIS A321250](https://oeis.org/A321250)).

## New exact values

Prior art: the OEIS entry A321250 (retrieved 2026-12-15) lists a single data line
`1, 2, 6, 42, 220, 3644, 62272, 1794762, 83280570, 6210321492, 682849731586`,
i.e. `a(1)` through `a(11)`, carries the keyword `more`, and has no b-file and no
formula or generating function. No published source gives `a(n)` for `n >= 12`.

| n | a(n) | status |
|---|------|--------|
| 11 | 682849731586 | published (OEIS) |
| 12 | 122265164050812 | **new** |
| 13 | 34294930940467990 | **new** |
| 14 | 15007362511642378782 | **new** |
| 15 | 10289219526381559930246 | **new** |
| 16 | 11122192025311990468545994 | **new** |
| 17 | 18822822216102241104230441092 | **new** |
| 18 | 49975965335413310423754562481042 | **new** |

All eleven published terms `a(1) .. a(11)` are reproduced exactly.

The full table, including the published terms, is in `graphs/a321250.txt`
(whitespace-separated `n  a(n)`, one term per line).

## Verification

```
python3 verify_a321250.py
```

prints `[VERIFY PASS]` and exits 0 only if every check below passes:

1. **Brute force.** For `n = 3` and `n = 4` all `2^(n^2)` vertex subsets are enumerated
   and tested directly for independence and domination.
2. **Two independent exact algorithms.** For `3 <= n <= 7` the count is computed both as
   the trace of the `n`-th power of the ordered-column-pair transfer matrix and by the
   pending-witness column automaton; the two must agree with each other and with the
   published terms.
3. **Full recomputation.** Every claimed term with `n <= 12` (the default bound) is
   recomputed from scratch in exact integer arithmetic and compared with
   `graphs/a321250.txt` and with the OEIS data line.
4. **Fail-closed mutation tests.** Removing the domination requirement, and separately
   removing the horizontal independence requirement, must each change the value of
   `a(5)`; if either mutation still reproduces `a(5) = 220`, the script fails.

To re-derive further terms exactly, raise the recomputation bound, e.g.

```
python3 verify_a321250.py --upto 14
```

The runtime of the pure-Python recomputation grows by roughly a factor of five per unit
increase of `n`, which is why the default bound is 12.

## Files

- `graphs/a321250.txt` — exact values of `a(n)` for `n = 1 .. 18`
- `verify_a321250.py` — zero-dependency exact verifier
- `MANIFEST.json`, `CITATION.cff`, `.zenodo.json`, `LICENSE`

## License

MIT, Copyright (c) 2026 VerifyHash — <https://verifyhash.com>, <hello@verifyhash.com>

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T17:34:26Z`
- **Strongest Prior Published Record Checked:** OEIS A321250 (https://oeis.org/A321250, updated 2026-06-28) gives exact terms only up to n = 11: a(11) = 682849731586 (contributed by Jash Doshi, 2026-06-23), with keywords 'nonn,more' and no extended b-file; arXiv:2506.22317 (https://arxiv.org/abs/2506.22317) studies MIS statistics on grid-like graphs without publishing exact counts for C_n x C_n at n >= 12.
- **Live External Sources Checked:**
  - https://oeis.org/A321250
  - https://oeis.org/search?q=id:A321250&fmt=text
  - https://oeis.org/A321250/b321250.txt
  - https://oeis.org/search?q=42,220,3644,62272&fmt=text
  - https://oeis.org/search?q=maximal+independent+torus+grid&fmt=text
  - https://arxiv.org/abs/2506.22317
  - https://mathworld.wolfram.com/TorusGridGraph.html
<!-- VERIFYHASH_PRIOR_ART_END -->
