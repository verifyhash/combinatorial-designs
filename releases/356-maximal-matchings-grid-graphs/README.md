# Number of maximal matchings in the grid graph P_m x P_n for 4 <= m <= 11 and m + n >= 25

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25260393.svg)](https://doi.org/10.5281/zenodo.25260393)

## Definition

Let `P_m x P_n` be the `m x n` rectangular grid graph (Cartesian product of two
paths): vertices `(i,j)` with `1 <= i <= m`, `1 <= j <= n`, edges between
vertices at Euclidean distance 1.

A **matching** is a set of pairwise non-adjacent edges. A matching `M` is
**maximal** (a *maximal independent edge set*) if no edge of the graph can be
added to it, equivalently if the set of `M`-unsaturated vertices is independent.

`T(m,n)` denotes the number of maximal matchings of `P_m x P_n`.
`T(m,n) = T(n,m)`.

## Prior art (live sources, retrieved 2026-12-16)

| Source | Coverage |
| --- | --- |
| [OEIS A288026](https://oeis.org/A288026) — array `T(m,n)` read by antidiagonals, [b-file](https://oeis.org/A288026/b288026.txt) | exactly 276 terms = complete antidiagonals `m + n <= 24` |
| [OEIS A286945](https://oeis.org/A286945) — row `m = 2` | `n <= 500` |
| [OEIS A288028](https://oeis.org/A288028) — row `m = 3` | `n <= 200` |
| [OEIS A287595](https://oeis.org/A287595) — diagonal `T(n,n)` | `n <= 16` |

Hence every cell with `m + n >= 25` and `4 <= min(m,n)` was open prior to this
dataset.

## New verified values

`graphs/maximal_matchings_grid.csv` contains **296 new exact values** of
`T(m,n)`, namely all cells with `m + n >= 25` in the ranges

| row `m` | new columns `n` | count |
| --- | --- | --- |
| 4 | 21 … 60 | 40 |
| 5 | 20 … 60 | 41 |
| 6 | 19 … 60 | 42 |
| 7 | 18 … 60 | 43 |
| 8 | 17 … 55 | 39 |
| 9 | 16 … 50 | 35 |
| 10 | 15 … 45 | 31 |
| 11 | 14 … 38 | 25 |

(by symmetry these also give `T(n,m)` for the transposed cells).

Selected values:

```
T(4,21)  = 3127209411542650
T(4,60)  = 1126088796399124434909022422221886443325535664
T(8,55)  = 2311993665173718992776714913548115486316571160323445973913861718936784994976324377084029
T(9,50)  = 660218852461624308063792368712890250714476919479357126825253429286188270439083565821161873
T(10,45) = 1462765936676190999325309116372225910448390623534961879067341747619848722419698491346142709
T(11,38) = 849244969888140101837690354091355198564341273845097692180879824129463584931347086221
```

This includes the first previously-open cell on each antidiagonal
`m + n = 25, 26, ...` with `4 <= min(m,n) <= 11`, e.g. `T(11,14)`, `T(10,15)`,
`T(9,16)`, `T(8,17)`, `T(7,18)`, `T(6,19)`, `T(5,20)`, `T(4,21)`.

## Verification

```
python3 verify_maximal_matchings_grid.py
```

Prints `[VERIFY PASS]` and exits 0 only when all of the following hold exactly:

1. agreement with an exhaustive brute-force enumeration of all edge subsets on
   every grid with `m * n <= 9`;
2. exact reproduction of every published OEIS b-file term the verifier reaches
   (all A288026 antidiagonal terms with `min(m,n) <= 11`, A287595 for `n <= 11`,
   A288028 for `n <= 60`), read from the bundled copies in `graphs/`;
3. exact recomputation of all 296 values in
   `graphs/maximal_matchings_grid.csv`;
4. fail-closed mutation tests (perturbed value rejected, transposition
   symmetry, small-grid ground truth, path case `T(1,23) = 465`).

The verifier is zero-dependency Python 3 and evaluates the identity

```
T(m,n) = sum over independent vertex sets U of P_m x P_n of pm((P_m x P_n) - U)
```

where `pm` counts perfect matchings — a characterisation independent of the one
used to produce the table.

## Files

- `graphs/maximal_matchings_grid.csv` — the new values, `m,n,T(m,n)`
- `graphs/b288026_published.txt`, `graphs/b287595_published.txt`,
  `graphs/b288028_published.txt` — published OEIS b-files used as cross-checks
- `verify_maximal_matchings_grid.py` — exact verifier

## License

MIT, Copyright (c) 2026 VerifyHash — <https://verifyhash.com>, <hello@verifyhash.com>

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T23:50:51Z`
- **Strongest Prior Published Record Checked:** OEIS A288026 (https://oeis.org/A288026, b-file https://oeis.org/A288026/b288026.txt) contains 276 terms covering complete antidiagonals m + n <= 24; separate rows exist only for m = 1 (A182097/A000931), m = 2 up to n = 500 (https://oeis.org/A286945), and m = 3 up to n = 200 (https://oeis.org/A288028); the main diagonal T(n,n) is published up to n = 16 in OEIS A287595 (https://oeis.org/A287595, b-file https://oeis.org/A287595/b287595.txt). No published values were found for any cell with 4 <= m <= 11 and m + n >= 25.
- **Live External Sources Checked:**
  - https://oeis.org/A288026
  - https://oeis.org/A288026/b288026.txt
  - https://oeis.org/A287595
  - https://oeis.org/A287595/b287595.txt
  - https://oeis.org/A288028
  - https://oeis.org/A288028/b288028.txt
  - https://oeis.org/A286945
  - https://oeis.org/A286945/b286945.txt
<!-- VERIFYHASH_PRIOR_ART_END -->
