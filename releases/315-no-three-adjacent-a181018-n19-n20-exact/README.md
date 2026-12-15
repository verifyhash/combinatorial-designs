# No three adjacent 1's in a line: a(19) = 182 and a(20) = 202

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25227550.svg)](https://doi.org/10.5281/zenodo.25227550)

Let a(n) be the largest number of 1's in an n x n 0/1 matrix in which no three consecutive cells of a row,
a column or a diagonal (either direction) are all 1 (OEIS A181018).

**Result.** a(19) = 182 and a(20) = 202.

| n | status in OEIS A181018 | here |
|---|---|---|
| 6..13 | listed | reproduced by the verifier |
| 16 | a(16) = 130 (last term) | not recomputed |
| 19 | open; formula lower bound 181 | a(19) = 182, exact |
| 20 | open; formula lower bound 200 | a(20) = 202, exact |

Prior art: https://oeis.org/A181018, retrieved 2026-12-15T06:45:05Z. Its data end at n = 16, and the entry gives the
general lower bounds ceiling(2n/3)^2 and ceiling(n^2/2). The values a(17) = 146 and a(18) = 164 are in the separate
VerifyHash dataset no-three-adjacent-a181018-n17-n18-exact and are not used here.

## Files

- `sets/n19_k182.txt`, `sets/n20_k202.txt`: matrices attaining the maxima, one row per line.
- `verify_no_three_adjacent.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_no_three_adjacent.py

Lower bounds: both matrices are checked window by window, and damaged copies must be rejected (a completed line of
three at every position in each of the four directions, a missing 1, a wrong character, a wrong row length).

Upper bounds: let M(j) be the exact maximum for j x n strips (computed by the verifier).

- n = 20: M(10) = 102. With 203 ones, the upper or the lower half would hold 102, so (turning the matrix upside down
  if needed) the first 10 rows form a maximum strip.
- n = 19: M(9) = 88, M(10) = 98. With 183 ones, the first 9 rows hold at least 87 or the last 10 rows at least 97.

All such strips are generated, keeping the last two rows and the largest count. They are extended row by row; after i
rows at least K - M(n-i) ones are needed. Near the bottom the states are joined to all strips with nearly M(r) ones.
Nothing reaches K = 203 or K = 183. The same routine must find the published value and refuse the next one for
n = 6..13. The run takes about one minute in one process and needs about 2 GB of memory.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T07:38:07Z`
- **Strongest Prior Published Record Checked:** OEIS A181018 (https://oeis.org/A181018): exact terms only up to a(16)=130 (Peter J. Taylor, Jan 2016). For n=19 and n=20 the strongest published result found is the lower bound a(n) >= ceiling(n^2/2) (Heino, crediting Jaakko Himberg, 2015), giving 181 and 200. No published exact value or nontrivial upper bound for n=19 or n=20 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A181018 (data end at a(16)=130; formulas ceiling(2n/3)^2, 2k(2k+1) for n=3k, ceiling(n^2/2); no values for n>=17)
  - https://oeis.org/A181018/b181018.txt (n=1..16 only)
  - https://oeis.org/A181018/a181018.java.txt (Peter J. Taylor's row DP; main loop covers n=1..13, no hard-coded values for n>=17)
  - https://oeis.org/A181018/a181018.py.txt (Scheucher's integer-programming generator; no results for n>=17)
  - https://oeis.org/A181019 and https://oeis.org/A181019/b181019.txt (rectangular table; 496 antidiagonal terms, diagonal reaches n=16 only)
  - https://oeis.org/A181020 (n x (n+1), n<=10)
  - https://oeis.org/A181021 (n x (n+2), n<=10)
  - https://oeis.org/A260090 (search result only: related king-graph sequence, a different problem)
<!-- VERIFYHASH_PRIOR_ART_END -->
