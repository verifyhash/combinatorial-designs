# An upper bound for induced paths in the n X n torus grid, n = 1 (mod 3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235077.svg)](https://doi.org/10.5281/zenodo.25235077)

Let a(n) be the maximum number of nodes in an induced (chordless) path in the n X n torus grid graph (OEIS A357359).

**Theorem.** For every n >= 4 with n = 1 (mod 3),

    a(n) <= 2n(n-1)/3 - 1 + floor((2n+4)/5) = floor((10n^2 - 4n - 3)/15).

For n >= 10 this is strictly below the general bound floor((2n^2-1)/3) given in OEIS.

| n | OEIS A357359 | upper bound from OEIS | upper bound here | lower bound (file in `sets/`) |
|---|---|---|---|---|
| 19 | no term | 240 | **235** | 227 |
| 22 | no term | 322 | **316** | 307 |
| 25 | no term | 416 | **409** | 399 |
| 28 | no term | 522 | **515** | 503 |
| 31 | no term | 640 | **632** | 619 |
| 34 | no term | 770 | **761** | 747 |
| 37 | no term | 912 | **902** | 887 |
| 40 | no term | 1066 | **1055** | 1039 |

Prior art: https://oeis.org/A357359, retrieved 2026-12-15T07:57:45Z. Its data are a(3..9) = 5, 8, 14, 21, 28, 39, 50.
Only the upper bounds are new here. The lower bounds 2n(n-1)/3 - 1 and their path files come from earlier VerifyHash datasets.
No exact value is claimed: the gap between the two bounds is floor((2n+4)/5). For n = 10 and 13 earlier VerifyHash datasets have
the exact values 59 and 103, which are smaller than the bound (63 and 109).

## Proof

Let n = 3m + 1, n >= 4, and take an induced path with k >= 2 cells. Rows are cyclic. In row r let

- e_r = number of empty cells, rho_r = number of maximal horizontal runs of occupied cells,
- h_r = number of horizontally adjacent empty pairs, so rho_r = e_r - h_r (no row is full, since a full row is a cycle),
- v_r = number of columns in which rows r and r+1 are both empty, t_r = number of path ends in row r.

Put g_r = e_r - m, R_r = rho_r - m, H = sum h_r, V = sum v_r, A = sum R_r. Then g_r - R_r = h_r >= 0.

**Row identity.** Row r has n - e_r - rho_r horizontal path edges, and n - e_r - e_(r+1) + v_r path edges join rows r and r+1. The degrees in
row r sum to 2(n - e_r) - t_r. Hence

    v_(r-1) + v_r + t_r = 2g_r + g_(r-1) + g_(r+1) + 2R_r - 2.        (1)

**Run lemma.** |R_(r+1) - R_r| <= v_r. Proof: an inner cell of a run already has two neighbours, so it faces an empty cell of row r+1. So the
empty cells of row r+1 that face a given run of row r form one contiguous block (possibly empty). Thus all but v_r of the empty cells of
row r+1 lie in at most rho_r blocks, and a block of b >= 1 cells contains b - 1 adjacent pairs. So h_(r+1) >= e_(r+1) - v_r - rho_r, that is
rho_(r+1) <= rho_r + v_r. Exchanging the two rows gives the other inequality.

**Claim.** V >= 2A - 1. Let K be the set of rows with R_r >= 1, and P the sum of R_r over K, so P >= A.

- If K is empty, then A <= 0 and the claim holds.
- If K is all rows, sum (1) over all rows: 2V + 2 = 4 sum(g_r) + 2P - 2n >= 4P, as g_r >= R_r and P >= n.
- Otherwise K is a union of maximal cyclic intervals. For one interval i..j with L rows, let p be its sum of R_r, so p >= L. Sum (1) over it:

      2(v_i + ... + v_(j-1)) + v_(i-1) + v_j + t = 4 sum(g_r) - g_i - g_j + g_(i-1) + g_(j+1) + 2p - 2L,

  where t counts the ends in the interval. On the right, 4 sum(g_r) - g_i - g_j >= 4p - R_i - R_j because g_r >= R_r and all
  coefficients are nonnegative (also when i = j), and g_(i-1) >= R_(i-1) >= R_i - v_(i-1), g_(j+1) >= R_(j+1) >= R_j - v_j by the run lemma.
  So 2(v_(i-1) + v_i + ... + v_j) + t >= 4p. The v-terms of different intervals are different, since a row outside K separates them.
  Adding over all intervals gives 2V + 2 >= 4P >= 4A.

**Columns.** The same holds with rows and columns exchanged. This exchanges H and V; let B be the column version of A. So H >= 2B - 1.

**Conclusion.** The path has k - 1 edges. The numbers of horizontal and vertical runs (single cells included) are k minus the number of
horizontal, respectively vertical, path edges, so together they are 2k - (k-1) = k + 1. Hence k + 1 = 2nm + T with T = A + B. Counting
all 2n^2 edges of the torus by their empty ends gives H + V = 2n^2 - 3k - 1 = 2n + 2 - 3T. The claim gives H + V >= 2T - 2. So 5T <= 2n + 4,
and k = 2nm - 1 + T <= 2n(n-1)/3 - 1 + floor((2n+4)/5). QED

## Files

- `sets/nN.txt`: an induced path with 2N(N-1)/3 - 1 cells, one "row column" pair per line, in path order, 0-based.
- `verify_torus_one_mod_three_upper.py`: the verifier (Python 3, standard library only, about a second).

## Verification

    python3 verify_torus_one_mod_three_upper.py

It checks every path file over all pairs of cells and confirms that damaged copies are rejected. It tests the run lemma on all
admissible pairs of rows for n <= 8, every step of the proof on all induced paths for n = 4 and on 2000 further induced paths for
n = 7 to 19, and the final arithmetic for n <= 3000. The bound for all n rests on the written proof above; these tests are a cross-check.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:23:20Z`
- **Strongest Prior Published Record Checked:** OEIS A357359 (https://oeis.org/A357359, Pontus von Bromssen, Oct 2022) lists exact terms only through a(9) = 50 and gives the general upper bound a(n) <= floor((2n^2 - 1)/3) (yielding 240, 322, 416, 522, 640, 770, 912, 1066 for n = 19..40, n = 1 mod 3); Pike & Zou (2005, SIAM J. Discrete Math. 19(3), 551-563, https://epubs.siam.org/doi/10.1137/S0895480103437530) give decycling number ceil((n^2 + 2)/3) for C_n □ C_n (n != 4), implying only the same induced-forest upper bound (2n^2 - 2)/3 for n = 1 (mod 3). The claimed bound strictly improves these by floor((4n - 7)/15) (i.e., by 5 to 11 for n = 19..40).
- **Live External Sources Checked:**
  - https://oeis.org/A357359
  - https://oeis.org/A357358
  - https://oeis.org/A331968
  - https://oeis.org/A357357
  - https://oeis.org/A357234
  - https://arxiv.org/abs/2301.01152
  - https://arxiv.org/abs/2610.20034
  - https://epubs.siam.org/doi/10.1137/S0895480103437530
<!-- VERIFYHASH_PRIOR_ART_END -->
