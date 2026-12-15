# Kings on n x n tori attacking at most four others: a(n) = floor(3n^2/5) for n = 1, 3, 4, 8 (mod 10), and within one for n = 7, 9 (mod 10)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234814.svg)](https://doi.org/10.5281/zenodo.25234814)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Theorem.**

1. If n >= 18 and n = 1, 3, 4 or 8 (mod 10), then a(n) = floor(3n^2/5).
2. If n >= 17 and n = 7 or 9 (mod 10), then floor(3n^2/5) - 1 <= a(n) <= floor(3n^2/5).

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**: it is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. This bundle proves the lower bounds, by explicit
boards. Without the cited bound only the lower bounds are proved.

Two other cases are not claimed here: n = 0, 5 (mod 10), where the OEIS entry states equality, and
n = 2, 6 (mod 10), n >= 6, treated in the earlier VerifyHash bundle
`torus-kings-4-dependence-a101201-infinite-family`. With them, a(n) is floor(3n^2/5) or one less for
every n >= 15, and the only n >= 15 for which the bound might be missed are those with n = 7 or 9 (mod 10).

## Comparison with the live table

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T05:10:25Z. Its listed values end at a(13) = 100.

| n | OEIS A101201 | here | floor(3n^2/5) | base board |
|---|---|---|---|---|
| 28 + 10t | not listed | a(n) = 470 + 336t + 60t^2 | same | `sets/n28_k470.txt` |
| 31 + 10t | not listed | a(n) = 576 + 372t + 60t^2 | same | `sets/n31_k576.txt` |
| 33 + 10t | not listed | a(n) = 653 + 396t + 60t^2 | same | `sets/n33_k653.txt` |
| 34 + 10t | not listed | a(n) = 693 + 408t + 60t^2 | same | `sets/n34_k693.txt` |
| 27 + 10t | not listed | a(n) >= 436 + 324t + 60t^2 | one more | `sets/n27_k436.txt` |
| 29 + 10t | not listed | a(n) >= 503 + 348t + 60t^2 | one more | `sets/n29_k503.txt` |

Here t >= 0. The smaller sizes of the theorem use single boards that also appear in earlier VerifyHash
bundles: n = 17 (172 kings), 18 (194), 19 (215), 21 (264), 23 (317) and 24 (345). Whether a(n) is
floor(3n^2/5) or one less is not decided here for n = 7, 9 (mod 10).

## Proof of the lower bounds

Let B be one of the six base boards in the table, with n rows and k kings, rows and columns numbered
from 0. The verifier checks that

1. every king of B attacks at most four others, and k is floor(3n^2/5), or floor(3n^2/5) - 1 for
   n = 27 and 29;
2. rows 0 and 1 equal rows 10 and 11, and columns 0 and 1 equal columns 10 and 11;
3. rows 0..9 hold 6n kings, columns 0..9 hold 6n kings, and their 10 x 10 intersection holds 60.

For t >= 0 put s(i) = i mod 10 if i < 10t, and s(i) = i - 10t otherwise. Let B(t) be the board of size
n + 10t whose cell (i, j) is the cell (s(i), s(j)) of B. In words: the first ten rows are repeated t more
times, and then the first ten columns are repeated t more times.

*Each king still attacks at most four others.* Take three cyclically consecutive indices of B(t). Their
images under s are three cyclically consecutive indices of B, except that after 9 the images may continue
with 0, 1 in place of 10, 11. By (2) those rows (columns) are equal. So every 3 x 3 window of B(t) is a
3 x 3 window of B, and (1) applies.

*The count is right.* By (3), B(t) has k + 6nt + 6nt + 60t^2 = k + 12nt + 60t^2 kings, and
3(n + 10t)^2/5 = 3n^2/5 + 12nt + 60t^2. So the distance to floor(3(n + 10t)^2/5) is the same for all t.

## Files

- `sets/n{N}_k{K}.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings_all_residues.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings_all_residues.py

It checks conditions 1 to 3 and the index argument, builds the boards for t = 0..8 and checks every king on
them directly, and confirms that damaged input is rejected: every single-cell change, a king moved next to
a king that already attacks four, wrong counts, a missing row, a bad symbol and a misplaced strip.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:15:46Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (https://oeis.org/A101201, last updated Dec 11, 2026) lists exact values only through a(13) = 100 (0, 2, 5, 9, 15, 21, 28, 37, 47, 60, 71, 86, 100), together with Joel Cruz Cabrera's upper bound a(n) <= floor(3n^2/5) for n >= 3 (Lean 4 formalization at https://github.com/joelcanary/lattice-density-lean, PALOMAR-2026-11-26-000025) and equality only for 5 | n (a(5k) = 15k^2); Ionascu, Pritikin & Wright (Amer. Math. Monthly 115(9), 2008, https://arxiv.org/abs/math/0608140) gave only the asymptotic bounds 3/5 <= tau_4 <= 0.608956.
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/A101201/b101201.txt
  - https://oeis.org/A101201/a101201.txt
  - https://oeis.org/A400317
  - https://github.com/joelcanary/lattice-density-lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
  - https://arxiv.org/abs/math/0608140
  - https://zenodo.org/api/records?q=A101201
<!-- VERIFYHASH_PRIOR_ART_END -->
