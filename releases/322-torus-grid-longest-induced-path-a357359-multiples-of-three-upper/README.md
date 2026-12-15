# An upper bound for induced paths in the n X n torus grid, n divisible by 3

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235059.svg)](https://doi.org/10.5281/zenodo.25235059)

Let a(n) be the maximum number of nodes in an induced (chordless) path in the n X n torus grid graph (OEIS A357359).

**Theorem.** For every n >= 4, a(n) <= floor((6n^2 - n - 3)/9). For n divisible by 3 this says

    a(n) <= 2n^2/3 - ceil((n+3)/9).

For every n >= 9 divisible by 3 this is strictly below the general bound floor((2n^2-1)/3) = 2n^2/3 - 1 given in OEIS, by about n/9 cells.

| n | OEIS A357359 | upper bound from OEIS | upper bound here | lower bound (file in `sets/`) |
|---|---|---|---|---|
| 24 | no term | 383 | **381** | 375 |
| 27 | no term | 485 | **482** | 476 |
| 30 | no term | 599 | **596** | 589 |
| 33 | no term | 725 | **722** | 714 |
| 36 | no term | 863 | **859** | 851 |
| 39 | no term | 1013 | **1009** | 1000 |
| 42 | no term | 1175 | **1171** | 1161 |
| 45 | no term | 1349 | **1344** | 1334 |
| 48 | no term | 1535 | **1530** | 1519 |

Prior art: https://oeis.org/A357359, retrieved 2026-12-15T08:03:26Z. Its data are a(3..9) = 5, 8, 14, 21, 28, 39, 50.
Only the upper bounds are new here. The lower bounds (2n-3)(n+1)/3 and their path files come from an earlier VerifyHash dataset.
No exact value is claimed. For n = 12, 15, 18, 21 earlier VerifyHash datasets have exact values, which are smaller than this bound.
For n not divisible by 3 the bound also holds, but earlier VerifyHash datasets have stronger ones.

## Proof

Let n >= 4 and take an induced path with k >= 2 cells (filled cells; the others are empty). Rows and columns are cyclic.
Let H and V be the numbers of horizontal and vertical edges of the torus with both ends empty, and S = H + V. Counting edge-ends at
filled cells, 4k - 2(k-1) = 2k + 2 edges join a filled and an empty cell, so 4(n^2 - k) = 2k + 2 + 2S, that is S = 2n^2 - 3k - 1.

**It is enough to show S >= n/3**, since then k <= (2n^2 - 1 - n/3)/3.

**Clean rows.** Call a row clean if every empty cell in it has four filled neighbours, and every filled cell in it has exactly two. Exchanging
rows and columns if needed, let V <= H. For row r add the number of horizontal empty-empty edges in it, the number of vertical
empty-empty edges that touch it, and the number of path ends in it. Over all rows these add to H + 2V + 2 <= 3S/2 + 2. If
S < n/3, this is less than n/2 + 2 <= n, so some row has sum 0 and is clean. It remains to show that S >= n/3 whenever a clean row exists.

**Runs.** Let row r be clean. It is not full, as a full row is a cycle. Its empty cells are isolated, so they split it into runs of
L_1, ..., L_c filled cells with sum (L_i + 1) = n. Let x be a filled cell of the row.

- No run has length 1: the two filled neighbours of x would be the cells above and below it. The cells left and right of x are empty, so the
  cells above those are filled. Then the cell above x has three filled neighbours, which is impossible.
- So L_i >= 2. An inner cell of a run has empty cells above and below it. An end cell of a run has exactly one filled vertical
  neighbour. If L_i = 2, the two end cells have theirs on opposite sides, since otherwise a 2 X 2 block is filled, which is a 4-cycle.

**Charges.** Each edge has two sides, the directions perpendicular to it; a side of the edge ab faces the two cells next to a and b in that
direction. We charge 2(L_i - 1) sides of empty-empty edges to every run, and show that no side is charged twice.

*Type 1.* Take the L_i cells above the run and the L_i cells below it. Exactly two of these cells are filled, next to the two ends of the run. So
among the horizontal edges inside these two blocks, exactly 2(L_i - 2) are empty-empty: if the filled cells are on the same side, (L_i - 3) + (L_i - 1),
and otherwise (L_i - 2) + (L_i - 2); for L_i = 2 there are none. Charge the side of each that faces row r.

*Type 2.* Let x be an end cell of the run, t = -1 if it is the left end and t = +1 if it is the right end, and let s = -1 or +1 be
the vertical direction to its filled vertical neighbour. Let w_0 be the neighbour of x inside the run, w_1 = x, and continue with steps that are alternately
vertical by s and horizontal by t: w_2 = w_1 + s, w_3 = w_2 + t, w_4 = w_3 + s, and so on. These cells form a staircase that closes after
2n steps, so w_(2n) = w_0. The cells w_0, w_1, w_2 are filled, and w_3 is filled because it lies next to the empty cell that ends the run.
Not all w_i are filled, as the staircase is a cycle. Let w_j be the first empty one, so 4 <= j <= 2n - 1. Let d be the step from w_(j-1) to w_j, and d' the step from
w_(j-2) to w_(j-1); the step before that is d again. The cell w_(j-2) has the two filled neighbours w_(j-3) = w_(j-2) - d and w_(j-1), so its neighbour e = w_(j-2) + d is empty.
Now e and w_j = e + d' are adjacent and both empty. Charge the side of this edge that faces w_(j-2) and w_(j-1), that is, the side -d.

**No side is charged twice.**

- *Two charges of type 1.* Different runs have disjoint blocks, the rows r-1 and r+1 are different, and only the side facing row r is used.
- *Type 1 and type 2.* The cells w_2, ..., w_(2n-1) lie outside row r, since w_(2i) and w_(2i+1) lie in row r + is. As 2 <= j-2 < j-1 <= 2n-2, a side charged by type 2 does
  not face two cells of row r. A side charged by type 1 does.
- *Two charges of type 2.* From the edge and its side we recover the end cell x. The side gives -d and the two facing cells p, p'. One of them is w_(j-2), and it has the property that the
  next cell in direction -d, which is w_(j-3), is filled. If both p and p' had this property, a 2 X 2 block would be filled, a 4-cycle. So w_(j-2) and w_(j-1) are
  determined, hence d, d', and from these s and t. Following the staircase backwards from w_(j-1), the first cell in row r is w_1 = x.
  Then x and t determine the run and its end.

**Conclusion.** Type 1 gives 2(L_i - 2) and type 2 gives 2 sides per run. Each empty-empty edge has two sides, so

    2S >= sum 2(L_i - 1) = 2(n - 2c),   S >= n - 2c.

Since L_i >= 2, we have 3c <= n, so S >= n/3. QED

Finally k <= floor((6n^2 - n - 3)/9), and for n = 3m this is 6m^2 - ceil((m+1)/3) = 2n^2/3 - ceil((n+3)/9).

## Files

- `sets/nN.txt`: an induced path with (2N-3)(N+1)/3 cells, one "row column" pair per line, in path order, 0-based.
- `verify_torus_multiples_of_three_upper.py`: the verifier (Python 3, standard library only, a few seconds).

## Verification

    python3 verify_torus_multiples_of_three_upper.py

It checks every path file over all pairs of cells and confirms that damaged copies are rejected. It builds the charges of the proof and confirms
that no side is charged twice, for every clean row and column of the path files, of all induced paths for n = 4 and 5, and for 3000 further
sets with a clean row (disjoint unions of induced paths, n = 6 to 24; the argument for a clean row applies to them unchanged).
It also checks the final arithmetic for n <= 3000. The bound for all n rests on the written proof above; these tests are a cross-check.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:22:45Z`
- **Strongest Prior Published Record Checked:** OEIS A357359 (https://oeis.org/A357359, retrieved 2026-12-15) lists exact terms only through a(9) = 50 and general upper bound a(n) <= floor((2n^2 - 1)/3) (= 2n^2/3 - 1 for 3 | n, giving 383..1535 for n = 24..48); Pike & Zou (2005), 'Decycling Cartesian products of two cycles' (SIAM J. Discrete Math. 19(3), 651-663) establishes decycling number ceil((n^2 + 2)/3) for n != 4, which yields the same induced-forest upper bound 2n^2/3 - 1 when 3 | n.
- **Live External Sources Checked:**
  - https://oeis.org/A357359
  - https://oeis.org/search?q=id:A357359&fmt=text
  - https://oeis.org/search?q=id:A357358&fmt=text
  - https://oeis.org/search?q=id:A331968&fmt=text
  - https://oeis.org/search?q=id:A357357&fmt=text
  - https://oeis.org/search?q=id:A357234&fmt=text
  - https://arxiv.org/abs/2301.01152
  - https://arxiv.org/abs/2610.20034
<!-- VERIFYHASH_PRIOR_ART_END -->
