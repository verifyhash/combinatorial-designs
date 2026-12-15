# Kings on n x n tori attacking at most four others: a(n) = floor(3n^2/5) for every n = 2 or 6 (mod 10), n >= 6

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234768.svg)](https://doi.org/10.5281/zenodo.25234768)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Theorem.** If n >= 6 and n = 2 or 6 (mod 10), then a(n) = floor(3n^2/5).

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**: it is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. This bundle proves the lower bound, by boards that
meet it. Without the cited bound the boards prove a(n) >= floor(3n^2/5) for these n.

## Comparison with the live table

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T05:05:05Z. Its listed values end at
a(13) = 100. The entry also states equality when 5 divides n; that case is not claimed here.

| n | OEIS A101201 | here | source |
|---|---|---|---|
| 6, 12 | 21, 86 | same values (already listed) | OEIS |
| 16 | not listed | a(16) = 153 | `sets/n16_k153.txt` |
| 22 | not listed | a(22) = 290 | `sets/n22_k290.txt` |
| 26 + 10t, t >= 0 | not listed | 405 + 312t + 60t^2 | `sets/n26_k405.txt` and the proof below |
| 32 + 10t, t >= 0 | not listed | 614 + 384t + 60t^2 | `sets/n32_k614.txt` and the proof below |

First values: a(26) = 405, a(32) = 614, a(36) = 777, a(42) = 1058, a(46) = 1269, a(52) = 1622,
a(56) = 1881, a(62) = 2306. Boards for n = 16, 22, 26, 32 and 36 also appear in earlier VerifyHash
bundles for this sequence; the values for n = 42, 46, 52, ... and the statement for all n are new here.

## Proof of the lower bound

Let B be one of the two base boards (n = 26, k = 405 or n = 32, k = 614), rows and columns numbered from
0. The verifier checks that

1. B has k = floor(3n^2/5) kings and every king attacks at most four others;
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
3(n + 10t)^2/5 = 3n^2/5 + 12nt + 60t^2, so this equals floor(3(n + 10t)^2/5).

The sizes 26 + 10t and 32 + 10t, with n = 16 and 22 from the files and n = 6 and 12 from the OEIS entry,
are all n >= 6 with n = 2 or 6 (mod 10).

## Files

- `sets/n{N}_k{K}.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings_family.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings_family.py

It checks conditions 1 to 3 and the index argument, builds the boards for t = 0..8 and checks every king on
them directly, and confirms that damaged input is rejected: every single-cell change, a king moved next to
a king that already attacks four, wrong counts, a missing row, a bad symbol and a misplaced strip.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:15:18Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (https://oeis.org/A101201, updated 2026-12-11) lists exact values only through a(13) = 100 (0, 2, 5, 9, 15, 21, 28, 37, 47, 60, 71, 86, 100) and cites Joel Cruz Cabrera's Lean 4 proof of the upper bound a(n) <= floor(3n^2/5) for n >= 3 (https://github.com/joelcanary/lattice-density-lean, PALOMAR-2026-11-26-000025), with exact equality previously established only for 5 | n (a(5k) = 15k^2).
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/search?q=id:A101201&fmt=text
  - https://github.com/joelcanary/lattice-density-lean
  - https://raw.githubusercontent.com/joelcanary/lattice-density-lean/main/README.md
  - https://raw.githubusercontent.com/joelcanary/lattice-density-lean/main/Challenge.lean
  - https://raw.githubusercontent.com/joelcanary/lattice-density-lean/main/LatticeDensity/Four.lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
  - https://arxiv.org/abs/math/0608140
<!-- VERIFYHASH_PRIOR_ART_END -->
