# No three adjacent 1's in a line: a lower bound for every n >= 17

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234981.svg)](https://doi.org/10.5281/zenodo.25234981)

Let a(n) be the largest number of 1's in an n x n 0/1 matrix in which no three consecutive cells of a row,
a column or a diagonal (either direction) are all 1 (OEIS A181018).

**Theorem.** For every n >= 17, a(n) >= n^2/2 + 2 if n is even, and a(n) >= (n^2 + 3)/2 if n is odd.

Prior art: https://oeis.org/A181018, retrieved 2026-12-15T08:02:56Z. Its data end at a(16) = 130. Its general lower bounds are
ceiling(n^2/2), ceiling(2n/3)^2 and, for n = 3k, 2k(2k+1). For n >= 17 the largest of them is ceiling(n^2/2), so the
theorem improves it by 2 for every even n and by 1 for every odd n.

| n | general lower bound in A181018 | here |
|---|---|---|
| 31 | 481 | 482 |
| 32 | 512 | 514 |
| 33 | 545 | 546 |
| 34 | 578 | 580 |
| 35 | 613 | 614 |
| 36 | 648 | 650 |
| 37 | 685 | 686 |
| 38 | 722 | 724 |
| 39 | 761 | 762 |
| 40 | 800 | 802 |
| even n >= 18 | n^2/2 | n^2/2 + 2 |
| odd n >= 17 | (n^2+1)/2 | (n^2+3)/2 |

This is a lower bound only; no upper bound is claimed here. For n = 17..30 separate VerifyHash datasets show that
these values are exact. Those results are not used here, but some of the matrices here were assembled from pieces of
the matrices in those datasets.

## Proof

Write t(n) for the value in the theorem. Matrices with t(n) ones for n = 17..30 are in `sets/`. This settles
n = 17..22. The eight sizes n = 23..30 cover all residues modulo 8, and `sets/bands.txt` gives for each of them
numbers r, p, c, q with p and q dividing 8 such that

1. rows r, r+1 equal rows r+p, r+p+1, and columns c, c+1 equal columns c+q, c+q+1;
2. the p rows r..r+p-1 contain p*n/2 ones, the q columns c..c+q-1 contain q*n/2 ones, and the p x q block where they
   cross contains p*q/2 ones.

Insert further copies of the p rows directly after them, 8t rows in total. By (1), any three consecutive rows of the
taller matrix are three consecutive rows of the original one. All forbidden lines lie in three consecutive rows, so
none appears. Every row is a copy of an old row, so the column equalities in (1) still hold, and 8t columns can be
inserted in the same way. By (2) the new (n+8t) x (n+8t) matrix has

t(n) + 4tn + 4tn + 32t^2 = t(n) + ((n+8t)^2 - n^2)/2 = t(n+8t)

ones. Every size n >= 23 is reached. QED

## Files

- `sets/n*_k*.txt`: the matrices, one row per line; `sets/bands.txt`: the numbers n, r, p, c, q.
- `verify_no_three_adjacent_all_n.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_no_three_adjacent_all_n.py

It checks every matrix line by line, checks (1) and (2), builds all sizes 23..150 and checks them cell by cell, and
requires damaged copies to be rejected: a completed line of three at every position in each of the four directions,
each missing 1, a wrong character, wrong dimensions, a wrong count, and any changed cell in the repeated rows or columns.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:20:15Z`
- **Strongest Prior Published Record Checked:** OEIS A181018 (rev. #81, Oct 6 2025, https://oeis.org/A181018): exact terms end at a(16) = 130; strongest general lower bound for all n >= 17 is a(n) >= ceiling(n^2/2) via the 4x2 periodic block [1100; 0011] (Juhani Heino / Jaakko Himberg, Aug 11 2015), alongside a(n) >= ceiling(2n/3)^2 and a(3k) >= 2k(2k+1) (M. F. Hasler, Jul 17 2015).
- **Live External Sources Checked:**
  - https://oeis.org/A181018
  - https://oeis.org/search?q=id:A181018&fmt=text
  - https://oeis.org/history?seq=A181018
  - https://oeis.org/A181018/a181018.py.txt
  - https://oeis.org/A181018/a181018.java.txt
  - https://oeis.org/A181019
  - https://oeis.org/A181019/b181019.txt
  - https://codegolf.stackexchange.com/questions/68678/tic-tac-toe-with-only-crosses
<!-- VERIFYHASH_PRIOR_ART_END -->
