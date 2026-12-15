# No three adjacent 1's in a line: an upper bound for every n >= 61

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235155.svg)](https://doi.org/10.5281/zenodo.25235155)

Let a(n) be the largest number of 1's in an n x n 0/1 matrix in which no three consecutive cells of a row,
a column or a diagonal (either direction) are all 1 (OEIS A181018).

**Theorem.** For every n >= 61,

- a(n) <= n^2/2 + 2*ceil(n/12) if n is even,
- a(n) <= n^2/2 + 2*ceil(n/12) + 11/2 if n is odd.

**Corollary.** a(n) = n^2/2 + O(n), so a(n)/n^2 tends to 1/2. The lower half, a(n) >= ceiling(n^2/2), is the
construction of Juhani Heino in the OEIS entry and is not ours.

Prior art: https://oeis.org/A181018, retrieved 2026-12-15T08:06:12Z. Its data end at a(16) = 130. It gives general lower bounds, but
no general upper bound. The last term alone gives a(16k) <= 130k^2 by cutting the matrix into 16 x 16 blocks, which is a
density of 130/256 = 0.5078. The table compares this with the theorem.

| n | lower bound in A181018 | upper bound from a(16) | upper bound here |
|---|---|---|---|
| 64 | 2048 | 2080 | 2060 |
| 80 | 3200 | 3250 | 3214 |
| 96 | 4608 | 4680 | 4624 |
| 160 | 12800 | 13000 | 12828 |

The theorem is not claimed to be sharp: the gap to the lower bound grows like n/6.

## Proof

Let M(m,w) be the largest number of 1's in an m x w matrix with the same property, and E(m,w) = 2M(m,w) - mw.

1. For rows x, y of width w let f_m(x,y) be the maximum of 2*(number of 1's) - mw over valid m x w matrices whose last two
   rows are x, y. Then f_(m+1)(y,z) = max over x of f_m(x,y) + 2|z| - w, where x runs over the rows for which x, y, z
   contain no forbidden line. This step is monotone and commutes with adding constants. So if f_(s+p) <= f_s in every
   entry, then f_(m+p) <= f_m for all m >= s, and E(m+p,w) <= E(m,w) for all m >= s.
2. The verifier computes these tables and finds such an inequality with p = 8 for w = 10, 11, 12. Finitely many values
   of m then give:

| w | valid for all | E(m,w), m even | E(m,w), m odd |
|---|---|---|---|
| 10 | m >= 3 | <= 4 | <= 6 |
| 11 | m >= 13 | <= 6 | <= 5 |
| 12 | m >= 6 | <= 4 | <= 4 |

3. Let n >= 61, t = ceil(n/12) and n = 12t - i with 0 <= i <= 11. Cut the n columns into t strips: for even i, i/2 of
   width 10 and the others of width 12; for odd i, one of width 11, (i-1)/2 of width 10 and the others of width 12.
   At most 6 strips are narrower than 12, and t >= 6, so this is possible. Every strip is a valid n x w matrix, so
   2a(n) - n^2 is at most the sum of E(n,w) over the strips. For even n this is at most 4t. For odd n it is at most
   4t + 1 + 2*(i-1)/2 = 4t + i <= 4t + 11. QED

## Files

- `sets/strip_bounds.json`: the constants of step 2.
- `verify_no_three_adjacent_upper_bound.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_no_three_adjacent_upper_bound.py

It takes about 1.5 minutes with three processes. It compares the tables with plain enumeration on small boards,
recomputes step 2 from nothing, checks the cutting in step 3, and requires altered claims to be rejected: each constant
lowered by one, a starting value of m that is too small, and a missing value of m.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:24:41Z`
- **Strongest Prior Published Record Checked:** OEIS A181018 (rev #81, Oct 6 2025, https://oeis.org/A181018) and A181019 (https://oeis.org/A181019, b181019.txt up to n+k=32): exact values up to a(16) = 130 (Peter J. Taylor, Jan 2016) and lower bound a(n) >= ceil(n^2/2) (Juhani Heino / Jaakko Himberg, Aug 2015), with no general upper bound formula; finite-block tiling from the lowest-density published entry T(15,15) = a(15) = 114 gives density 114/225 = 0.50667 (and a(16) = 130 gives 130/256 = 0.50781), strictly worse than the bundle's a(n) = n^2/2 + O(n) bound.
- **Live External Sources Checked:**
  - https://oeis.org/A181018
  - https://oeis.org/A181018/a181018.java.txt
  - https://oeis.org/A181018/a181018.py.txt
  - https://oeis.org/A181019
  - https://oeis.org/A181019/b181019.txt
  - https://oeis.org/A261212
  - https://oeis.org/A260090
  - https://oeis.org/A381749
<!-- VERIFYHASH_PRIOR_ART_END -->
