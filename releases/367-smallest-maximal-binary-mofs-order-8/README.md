# Smallest maximal set of binary mutually orthogonal frequency squares of order 8: mu(8) <= 15

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25288039.svg)](https://doi.org/10.5281/zenodo.25288039)

## Definitions

A *binary frequency square* of type `(n; lambda_0, lambda_1)` is an `n x n` (0,1)-matrix
with exactly `lambda_0` zeros and `lambda_1` ones in every row and in every column.
Two such squares `F, G` of type `(n; n/2, n/2)` are **orthogonal** if there are exactly
`lambda_1^2 = (n/2)^2` cells in which both contain a 1.
A set of pairwise orthogonal such squares is a set of **binary MOFS(n; n/2)**.

A set of `k`-MOFS(n; n/2) is **type-maximal** (`k`-maxMOFS(n; n/2)) if no binary frequency
square of type `(n; n/2, n/2)` is orthogonal to every square of the set.
For even `n`, `mu(n)` denotes the smallest `k` for which a `k`-maxMOFS(n; n/2) exists.

## Result

| quantity | prior published bounds | this work |
|---|---|---|
| `mu(8)` | `3 <= mu(8) <= 49` | **`3 <= mu(8) <= 15`** |

`matrices/maxmofs8_k15.txt` contains 15 binary frequency squares of type `(8; 4, 4)` that are
pairwise orthogonal and admit **no** orthogonal mate of the same type. Hence

```
mu(8) <= 15.
```

Prior art (live, retrieved 2026-12-16): the lower bound `mu(n) > 2` for `n = 0 mod 4` and the
upper bound `mu(n) <= 49` for all `n = 8 mod 16` (hence for `n = 8`) are Theorem 2 and
Corollary 9 of arXiv:2009.03475; arXiv:2511.00921v1 ("Maximal sets of mutually orthogonal
frequency squares and Doehlert-Klee designs") gives further type-maximal families but no
order-8 value. No value of `mu(8)` below 49 was published.

## Verification

```
python3 -I verify_mu8.py
```

Prints `[VERIFY PASS]` and exits 0 only if all of the following hold exactly:

1. each of the 15 matrices is an `8 x 8` (0,1)-matrix with all row and column sums equal to 4;
2. all 105 pairs have exactly 16 cells containing 1 in both squares, and the squares are distinct;
3. **exhaustively**, none of the 116 963 796 250 `8 x 8` (0,1)-matrices with all row and column
   sums equal to 4 is orthogonal to all 15 squares (complete meet-in-the-middle enumeration over
   every splitting into the first four and last four rows; complete, not sampled);
4. two fail-closed mutation tests are rejected (a two-cell toggle, and the proper 14-element
   subset, which must be reported extendable).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T11:40:59Z`
- **Strongest Prior Published Record Checked:** 3 <= mu(8) <= 49 from Cavenagh, Mammoliti, and Wanless, 'Maximal sets of mutually orthogonal frequency squares', arXiv:2009.03475 (Des. Codes Cryptogr. 89, 2021, 525-558): lower bound mu(n) > 2 for n = 0 (mod 4) (Theorem 19) and upper bound mu(n) <= 49 for n = 8 (mod 16) (Corollary 9, which for n = 8 is the complete set size (8-1)^2 = 49); confirmed still unimproved for balanced binary MOFS(8;4,4) through Bodkin, Cavenagh, and Wanless (arXiv:2511.00921, Nov 2025) and live arXiv search on 2026-12-16.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2009.03475
  - https://arxiv.org/abs/2511.00921
  - https://arxiv.org/abs/2212.01746
  - https://arxiv.org/abs/1912.08972
  - https://arxiv.org/abs/2003.03920
  - https://arxiv.org/abs/2212.10706
  - https://users.monash.edu.au/~iwanless/data/
  - https://bridges.monash.edu/articles/thesis/The_combinatorics_of_binary_matrices/32631462
<!-- VERIFYHASH_PRIOR_ART_END -->
