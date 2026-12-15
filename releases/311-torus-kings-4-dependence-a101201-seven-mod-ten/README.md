# Kings on n x n tori attacking at most four others: a(n) = floor(3n^2/5) for all n = 7 (mod 10), n >= 57

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234841.svg)](https://doi.org/10.5281/zenodo.25234841)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Theorem.** If n >= 57 and n = 7 (mod 10), then a(n) = floor(3n^2/5).

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**: it is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. This bundle proves the lower bounds, by explicit
boards. Without the cited bound only the lower bounds are proved.

## Comparison with the live table

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T05:14:35Z. Its listed values end at a(13) = 100.

| n | OEIS A101201 | earlier VerifyHash boards | here | floor(3n^2/5) | board |
|---|---|---|---|---|---|
| 57 | not listed | 1948 | a(57) = 1949 | 1949 | `sets/n57_k1949.txt` |
| 67 + 10t, t >= 0 | not listed | one less | a(n) = 2693 + 804t + 60t^2 | same | `sets/n67_k2693.txt` |

The earlier boards are those of the bundle `torus-kings-4-dependence-a101201-all-residues`, which reach
floor(3n^2/5) - 1 for n = 7 and 9 (mod 10). The sizes n = 27, 37, 47 and the class n = 9 (mod 10) are not
decided here.

## How the boards are built

Both boards have n rows made of a 5 x n torus pattern U with 3n kings (zero distance from density 3/5) and an
11 x n torus pattern V with (33n - 1)/5 kings. The first two rows of U and V are equal, so copies of them
can be stacked in any order: every three consecutive rows of the stack are consecutive rows of U or of V. Two
copies of V and (n - 22)/5 copies of U give n rows and 3(n - 22)n/5 + 2(33n - 1)/5 = (3n^2 - 2)/5 =
floor(3n^2/5) kings.

## Proof for n = 67 + 10t

Let B be the 67 x 67 board, rows and columns numbered from 0. The verifier checks that

1. every king of B attacks at most four others, and B has 2693 = floor(3 * 67^2 / 5) kings;
2. rows 0 and 1 equal rows 10 and 11, and columns 0 and 1 equal columns 10 and 11;
3. rows 0..9 hold 402 kings, columns 0..9 hold 402 kings, and their 10 x 10 intersection holds 60.

For t >= 0 put s(i) = i mod 10 if i < 10t, and s(i) = i - 10t otherwise. Let B(t) be the board of size
67 + 10t whose cell (i, j) is the cell (s(i), s(j)) of B. Take three cyclically consecutive indices of
B(t). Their images under s are cyclically consecutive indices of B, except that after 9 the images may
continue with 0, 1 in place of 10, 11. By (2) those rows (columns) are equal. So every 3 x 3 window of B(t)
is a 3 x 3 window of B, and each king still attacks at most four others. By (3), B(t) has
2693 + 804t + 60t^2 kings, and 3(67 + 10t)^2/5 = 2693.4 + 804t + 60t^2, so B(t) reaches the bound.

## Files

- `sets/n{N}_k{K}.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings_seven_mod_ten.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings_seven_mod_ten.py

It checks every king of both boards, conditions 1 to 3 and the index argument, builds the boards for
t = 0..8 and checks every king on them directly, and confirms that damaged input is rejected: every
single-cell change, a king moved next to a king that already attacks four, wrong counts, a missing row, a bad
symbol and a misplaced strip.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:16:23Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (https://oeis.org/A101201, updated 2026-12-11) lists exact terms only through a(13) = 100 (with a(7) = 28 = floor(3*7^2/5) - 1) and cites Joel Cruz Cabrera's Lean 4 formalization (https://github.com/joelcanary/lattice-density-lean, Palomar PALOMAR-2026-11-26-000025 at https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025) proving a(n) <= floor(3n^2/5) for n >= 3 with equality when 5 | n (a(5k) = 15k^2); no prior published construction attains floor(3n^2/5) for n = 7 (mod 10), n >= 57 (earlier VerifyHash boards cited in README reached floor(3n^2/5) - 1).
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/A101201/b101201.txt
  - https://oeis.org/A400317
  - https://github.com/joelcanary/lattice-density-lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
  - https://data.palomar-registry.org/entries/PALOMAR-2026-11-26-000025-v1.json
  - https://arxiv.org/abs/math/0608140
  - https://github.com/verifyhash/combinatorial-designs
<!-- VERIFYHASH_PRIOR_ART_END -->
