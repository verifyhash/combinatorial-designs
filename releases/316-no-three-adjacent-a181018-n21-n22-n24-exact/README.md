# No three adjacent 1's in a line: a(21) = 222, a(22) = 244 and a(24) = 290

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25228533.svg)](https://doi.org/10.5281/zenodo.25228533)

Let a(n) be the largest number of 1's in an n x n 0/1 matrix in which no three consecutive cells of a row,
a column or a diagonal (either direction) are all 1 (OEIS A181018).

**Result.** a(21) = 222, a(22) = 244 and a(24) = 290.

| n | status in OEIS A181018 | here |
|---|---|---|
| 6..13 | listed | reproduced by the verifier |
| 16 | a(16) = 130 (last term) | not recomputed |
| 21 | open; formula lower bound 221 | a(21) = 222, exact |
| 22 | open; formula lower bound 242 | a(22) = 244, exact |
| 24 | open; formula lower bound 288 | a(24) = 290, exact |

Prior art: https://oeis.org/A181018, retrieved 2026-12-15T07:09:12Z. Its data end at n = 16, and the entry gives the
general lower bounds ceiling(2n/3)^2 and ceiling(n^2/2). The values for n = 17..20 are in separate VerifyHash
datasets and are not used here. n = 23 is not claimed.

## Files

- `sets/n21_k222.txt`, `sets/n22_k244.txt`, `sets/n24_k290.txt`: matrices attaining the maxima, one row per line.
- `verify_no_three_adjacent.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_no_three_adjacent.py

Lower bounds: each matrix is checked window by window, and damaged copies must be rejected (a completed line of
three at every position in each of the four directions, a missing 1, a wrong character, a wrong row length).

Upper bounds: let M(j) be the exact maximum for j x n strips (computed by the verifier).

- n = 24: M(12) = 146. With 291 ones, the upper or the lower half would hold 146, a maximum strip.
- n = 22: M(11) = 124. With 245 ones, the upper or the lower half would hold at least 123.
- n = 21: M(10) = 107, M(11) = 118. With 223 ones, the first 10 rows hold at least 107 or the last 11 at least 117.

All such strips are generated, keeping the last two rows and the largest count. They are extended row by row; after i
rows at least K - M(n-i) ones are needed. Near the bottom the states are joined to all strips with nearly M(r) ones.
Nothing reaches K = 291, 245 or 223. The same routine must find the published value and refuse the next one for
n = 6..13. The run takes about three minutes with three processes and up to about 4 GB of memory.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T08:14:59Z`
- **Strongest Prior Published Record Checked:** OEIS A181018 (https://oeis.org/A181018): exact data end at a(16)=130 (a(13)-a(16) by Peter J. Taylor, Jan 2016). For larger n it gives only the general lower bounds ceiling(2n/3)^2 (M. F. Hasler) and ceiling(n^2/2) (Juhani Heino, 2015), i.e. 221, 242 and 288 for n=21, 22 and 24. No published exact value or matching upper bound for these n was found.
- **Live External Sources Checked:**
  - https://oeis.org/A181018 (full entry read via a fetch agent: 16 terms, ends at a(16)=130; lower bounds ceiling(2n/3)^2 and ceiling(n^2/2); no exact values or upper bounds for n>=17)
  - https://oeis.org/A181018/b181018.txt (read: only n=1..16)
  - https://oeis.org/A181018/a181018.java.txt (Peter J. Taylor DP program, read: main loop covers n=1..13 only)
  - https://oeis.org/A181018/a181018.py.txt (Manfred Scheucher LP generator, read: no values)
  - https://oeis.org/A181019 (rectangular table T(n,k) whose diagonal is A181018; seen in search results only)
  - https://oeis.org/A261212 (fully symmetric variant, a(n) <= A181018(n); seen in search results only)
  - https://arxiv.org/pdf/2609.25133 (certified no-three-in-line computations; search result only, concerns general collinearity, a different problem)
  - https://arxiv.org/pdf/2209.01447 (extensible no-three-in-line; search result only, different problem)
<!-- VERIFYHASH_PRIOR_ART_END -->
