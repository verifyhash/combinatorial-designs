# Longest induced paths in the n X n torus grid for n = 2 (mod 3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25229279.svg)](https://doi.org/10.5281/zenodo.25229279)

Let a(n) be the maximum number of nodes in an induced (chordless) path in the n X n torus grid graph (OEIS A357359).

**Theorem.**
1. For every n >= 5 with n = 2 (mod 3): a(n) <= (2n-3)(n+1)/3.
2. Equality holds for every n = 5 (mod 6), by an explicit construction.
3. Equality also holds for every n = 2 (mod 6) with 8 <= n <= 302, by an explicit construction checked cell by cell.

New single values, for example:

| n | OEIS A357359 | general upper bound in OEIS, floor((2n^2-1)/3) | here (exact) |
|---|---|---|---|
| 5, 8 | 14, 39 | | reproduced |
| 26 | no term | 450 | 441 |
| 29 | no term | 560 | 550 |
| 32 | no term | 682 | 671 |
| 35 | no term | 816 | 804 |
| 38 | no term | 962 | 949 |
| 41 | no term | 1120 | 1106 |
| 44 | no term | 1290 | 1275 |
| 47 | no term | 1472 | 1456 |
| 50 | no term | 1666 | 1649 |

Prior art: https://oeis.org/A357359, retrieved 2026-12-15T07:27:14Z. Its data are a(3..9) = 5, 8, 14, 21, 28, 39, 50.
The values for n = 11, 14, 17, 20, 23 (76, 125, 186, 259, 344) appear in earlier VerifyHash datasets and agree with the formula.
Nothing is claimed for n = 0 or 1 (mod 3), nor equality for n = 2 (mod 6) beyond 302.

## Upper bound

Take an induced path with k cells, n = 2 (mod 3), n >= 5. In row r let e_r be the number of empty cells, h_r the number of
horizontally adjacent empty pairs, t_r the number of path ends, and v_r the number of columns in which rows r and r+1 are both empty.
Rows are cyclic. Put d_r = 3e_r - n and S = sum(h_r + v_r). Counting edges gives S = 2n^2 - 3k - 1, and counting cells
gives sum(d_r) = 3(n^2 - k) - n^2 = S + 1.

**Row identity.** Row r has n - 2e_r + h_r horizontal path edges, and n - e_r - e_(r+1) + v_r path edges join it to row r+1.
The degrees in row r sum to 2(n - e_r) - t_r. Hence

    4d_r + d_(r-1) + d_(r+1) = 3(2h_r + v_(r-1) + v_r + t_r).

Since d_r = 1 (mod 3), write d_r = 1 + 3g_r with g_r an integer, and c_r = 2h_r + v_(r-1) + v_r + t_r >= 0. Then

    4g_r + g_(r-1) + g_(r+1) = c_r - 2 >= -2.        (1)

**Row lemma.** If h_r = v_r = 0 then h_(r+1) = e_(r+1) - e_r = g_(r+1) - g_r.
The same holds with r+1 and r exchanged.
Proof. Row r is not full (a full row is a cycle). Above or below an empty cell of row r the cell of row r+1 is occupied, so the empty
cells of row r+1 face runs of occupied cells of row r, and those facing different runs are not adjacent. A run of length 1
faces an empty cell, else that cell would have three neighbours. A run of length 2 faces at least one empty cell, else there is a
4-cycle. In a longer run each inner cell already has two neighbours, so it faces an empty cell. So each run faces a nonempty
contiguous block of m empty cells, which has m - 1 adjacent pairs. There are e_r runs; sum up.

**Claim.** sum(g_r) >= 1. Suppose sum(g_r) <= 0.
If g_r = -m < 0, then by (1) its neighbours have positive parts adding to at least 4m - 2. Every positive entry has at most two
negative neighbours, so the positive entries add to at least the sum of (4m-2)/2 = 2m - 1 >= m over the negative ones. So the sum is 0,
every negative entry is -1 with nonnegative neighbours adding to exactly 2, and both neighbours of each positive entry are -1.

*Case A: some g_r is negative.* For such r, (1) gives c_r = 0, so h_r = v_(r-1) = v_r = t_r = 0, and the neighbours of r are (1,1) or (2,0) in
some order.
- Suppose a neighbour, say r+1, has g = 0. By the row lemma h_(r+1) = 1, and (1) at r+1 reads
  -1 + g_(r+2) + 2 = 2 + v_(r+1) + t_(r+1), so g_(r+2) >= 1. But a positive entry has only neighbours -1, a contradiction.
- So the rows alternate between -1 and 1. At a row with g = 1 both v are 0, the row lemma gives h = 2, and (1) gives
  4 - 2 + 2 = 4 + t, so t = 0. No row contains a path end, a contradiction.

*Case B: all g_r = 0.* Then sum(d_r) = n, so S = n - 1 and c_r = 2 for every r. If some h_r = 1, then v_(r-1) = v_r = 0, and by
the row lemma the neighbouring rows cannot have h = 0 (that would give h_r = 0), so they have h = 1 too. So all rows have h = 1 and t = 0, a
contradiction. Hence h_r = 0 for all r: no two empty cells are horizontally adjacent. The argument so far used only S <= n - 1 and
applies equally to columns, so no two empty cells are vertically adjacent either. Then S = 0, contradicting S = n - 1 >= 4.

So sum(g_r) >= 1, sum(d_r) >= n + 3, S >= n + 2, and k = (2n^2 - 1 - S)/3 <= (2n^2 - n - 3)/3 = (2n-3)(n+1)/3.

## Construction

Let W(a,b) = ".." + "XX."*a + "XXX" + ".XX"*b, a cyclic word of length 5 + 3(a+b).

- n = 6q+5: row r holds W(q,q) shifted right by floor(r/2), and by a further (n+1)/2 if r is odd. Delete the cell (0,2).
- n = 6q+8: even rows hold W(q,q+1) and odd rows W(q+1,q), shifted right by floor(r/2), odd rows by a further (n-2)/2.
  Delete the cell (0, n/2).

**Proof for n = 6q+5.** Before the deletion, the cell in row r with index x in its word has its lower neighbour at index x + 3q + 2 (mod n) in
the word of row r+1 (at the seam too), because the whole pattern is invariant under T = (2 rows down, 1 column right). The occupied
indices are 2+3i and 3+3i (0 <= i < q), 3q+2, 3q+3, 3q+4, and 3q+6+3i and 3q+7+3i (0 <= i < q). The occupied lower neighbours are exactly
2+3i -> 3q+4+3i (0 <= i <= q) and 3q+6+3i -> 3+3i (0 <= i < q). So each cell has exactly two neighbours. Starting at index 2 and following the
cycle, one goes down to 3q+4, left to 3q+3 and 3q+2, down to 6q+4, left, down to 3q, left, down to 6q+1, and so on, until
index 3 and then index 2. This visits each of the 4q+3 occupied indices once, with 2q+1 steps down and 2q+2 steps left. The
displacement (2q+1, -(2q+2)) equals j T with j = -(2q+2) (mod n), as 2j = -4q-4 = 2q+1 (mod 6q+5). Since 3(2q+2) = 1 (mod n), j is coprime
to n, so the cycle returns only after n such rounds and contains all n(4q+3) cells. The pattern is a single induced cycle, and
deleting one cell leaves an induced path with n(4q+3) - 1 = (2n-3)(n+1)/3 cells.

For n = 6q+8 the verifier checks every n up to 302 directly.

## Files

- `sets/nN.txt` for N = 26, 29, ..., 50: an optimal path, one "row column" pair per line, in path order, 0-based.
- `verify_torus_path_family.py`: the verifier (Python 3.10 or later, standard library only, a few seconds).

## Verification

    python3 verify_torus_path_family.py

It checks every path of the family for 5 <= n <= 302 and every file in `sets/` (two cells are torus-adjacent exactly when they are
consecutive), confirms that damaged copies are rejected, tests the row identity, the row lemma and the integer inequality exhaustively for
small sizes, and confirms by exhaustive enumeration that no longer path exists for n = 5, 8, 11, 14.
The upper bound for all n rests on the written proof above; the small-size tests are a cross-check of its steps.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T08:45:38Z`
- **Strongest Prior Published Record Checked:** OEIS A357359 (https://oeis.org/A357359): exact terms only for n=3..9, the general upper bound a(n) <= (2n^2-1)/3, and a(n) >= A357358(n)-1. Since A357358(14)=126, this already gave a(14) >= 125, which equals the README formula at n=14; the README does not present n=14 as new. The Pike-Zou decycling number ceil((mn+2)/3) for C_m x C_n (m,n not 4), as quoted in arXiv:2501.06902, gives an induced forest bound of (2n^2-2)/3 for n = 2 mod 3. That equals floor((2n^2-1)/3), e.g. 450 at n=26, and is weaker than the bundle's bound of 441. No published exact value or matching bound was found for n = 26, 29, ..., 50 or for the general family.
- **Live External Sources Checked:**
  - https://oeis.org/A357359 (read via fetch: data a(3..9) = 5,8,14,21,28,39,50; bound (2n^2-1)/3; lower bounds from A357358 and A331968)
  - https://oeis.org/A357358 (read via fetch: longest induced cycle in the n X n torus, data for n=3..14)
  - https://oeis.org/A357358/b357358.txt (read via fetch)
  - https://oeis.org/A331968 (read via fetch: planar grid snake analogue)
  - https://arxiv.org/abs/2610.20034 (Alkauskas, HTML version read via fetch: planar board only, no torus)
  - https://arxiv.org/abs/2301.01152 (Beluhov, partly read via fetch: king and knight graphs and planar boards; no torus content found, later sections seen only as a summary)
  - https://epubs.siam.org/doi/10.1137/S089548010444016X (Pike and Zou, Decycling Cartesian Products of Two Cycles; paywalled, formula seen only as quoted in arXiv:2501.06902)
  - https://arxiv.org/abs/2501.06902 (search extract only: quotes the Pike-Zou formula)
<!-- VERIFYHASH_PRIOR_ART_END -->
