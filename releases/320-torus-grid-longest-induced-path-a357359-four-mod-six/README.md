# Long induced paths in the n X n torus grid for every n = 4 mod 6

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234967.svg)](https://doi.org/10.5281/zenodo.25234967)

Let a(n) be the maximum number of nodes in an induced (chordless) path in the n X n torus grid graph (OEIS A357359).

**Theorem.** For every n >= 10 with n = 4 (mod 6), a(n) >= 2n(n-1)/3 - 1.

| n | OEIS A357359 | explicit lower bound from OEIS | upper bound from OEIS | here |
|---|---|---|---|---|
| 22 | no term | 271 | 322 | >= **307** |
| 28 | no term | 455 | 522 | >= **503** |
| 34 | no term | 687 | 770 | >= **747** |
| 40 | no term | 967 | 1066 | >= **1039** |
| 46 | no term | 1295 | 1410 | >= **1379** |
| 52 | no term | 1671 | 1802 | >= **1767** |
| 58 | no term | 2095 | 2242 | >= **2203** |
| 64 | no term | 2567 | 2730 | >= **2687** |

Prior art: https://oeis.org/A357359, retrieved 2026-12-15T07:55:05Z. Its data are a(3..9) = 5, 8, 14, 21, 28, 39, 50, and it
gives a(n) <= (2n^2-1)/3, a(n) >= A357358(n) - 1 and a(n) >= A331968(n-1). The data of https://oeis.org/A357358 end at n = 14 and those of
https://oeis.org/A331968 at 17, so they say nothing for n >= 22. The lower bound column puts m = n-1 into the explicit bound
2*floor(m/3)*(2m-3*floor(m/3)-2)+5 <= A331968(m) printed in A331968. That entry also cites A331968(m) = 2m^2/3 + O(m) without
explicit constants, and gives A331968(m) <= (2m(m+1)-1)/3, so the theorem is at least as large as anything the planar (n-1) X (n-1) grid can give.

Earlier VerifyHash datasets have a(10) = 59 and a(16) >= 159, which the theorem reproduces, and the same formula 2n(n-1)/3 - 1 for n = 1 (mod 6), n >= 7.
With this dataset the formula is a lower bound for all n = 1 (mod 3), n >= 7. For n = 4 (mod 6), n >= 22 those datasets gave less (285 at n = 22).
Only lower bounds are claimed here. The formula is not optimal at n = 7, where a(7) = 28.

## Construction

Let n = 3a+4 with a >= 2 even. Let W be the cyclic word X.X.(XX.)^a of length n, with positions 0..n-1. Put

    C = { (r,c) : position (c - 2r) mod n of W is X },  rows r and columns c are 0..n-1.

The path is C without the two cells (1,0) and (1,2), and with the cell (0,1) added.

## Proof

A cell at position x has its right, left, upper (row r-1) and lower (row r+1) neighbours at positions x+1, x-1, x+2, x-2 (mod n).
The filled positions are 0, 2, and 4+3i, 5+3i for 0 <= i < a. Their filled neighbours are:

- 0: the upper one 2, and the lower one n-2 = 5+3(a-1). Positions n-1 and 1 are empty.
- 2: the upper one 4, and the lower one 0. Positions 1 and 3 are empty.
- 4+3i: the right one 5+3i, and the lower one 2+3i, which is 5+3(i-1), or 2 if i = 0. Positions 3+3i and 6+3i are empty.
- 5+3i: the left one 4+3i, and the upper one 7+3i, which is 4+3(i+1), or 0 if i = a-1. Positions 6+3i and 3+3i are empty.

So every cell of C has exactly two neighbours in C, and C is a disjoint union of induced cycles.

**C consists of two cycles.** Start at position 0 in row r and go up, up, and then a times right and up. This visits every filled position once and
returns to position 0 in row r-(a+2). A cell at position 0 is fixed by its row. As a is even, gcd(a+2, 3a+4) = gcd(a+2, 2) = 2, so
there are exactly two cycles: A contains the cells at position 0 in the even rows, and B those in the odd rows.
Together they have n(2a+2) = 2n(n-1)/3 cells.

**The three changed cells.**
- (1,0) has position n-2. Its filled neighbours are (1,n-1) and the upper one (0,0), at position 0 in row 0. So it belongs to A, and A without it is an
  induced path from (0,0) to (1,n-1).
- (1,2) has position 0 and lies in row 1, so it belongs to B. Its filled neighbours are (0,2) and (2,2), and B without it is an induced path from (0,2) to (2,2).
- (0,1) has position 1 and is empty in C. Its neighbours are (0,0) and (0,2), both filled, and (n-1,1) and (1,1), at positions 3 and n-1, both empty.

So the added cell (0,1) is adjacent to exactly one end of each of the two paths and to nothing else, and no other adjacency arises. The result is one induced path from
(1,n-1) to (2,2) with 2n(n-1)/3 - 2 + 1 = 2n(n-1)/3 - 1 cells. This proves the theorem.

## Files

- `sets/nN.txt`: the path for each N in the table, one "row column" pair per line, in path order, 0-based.
- `verify_torus_four_mod_six.py`: the verifier (Python 3, standard library only).

## Verification

    python3 verify_torus_four_mod_six.py

It builds the path for every n = 4 (mod 6) from 10 to 310, tests the steps of the proof (degrees, two equal cycles, the changed cells), and checks that two cells are
torus-adjacent exactly when they are consecutive. It does the same for every file in `sets/`, and confirms that damaged copies are rejected. The statement for all n rests on the proof above.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:19:36Z`
- **Strongest Prior Published Record Checked:** OEIS A357359 (https://oeis.org/A357359) lists exact terms only for n = 3..9 (a(9) = 50), with lower bounds a(n) >= A357358(n)-1 (data end at n = 14, https://oeis.org/A357358) and a(n) >= A331968(n-1) (data end at m = 17, explicit lower bound 2*floor(m/3)*(2m-3*floor(m/3)-2)+5 giving 271, 455, 687, 967, 1295, 1671, 2095, 2567 for n = 22, 28, 34, 40, 46, 52, 58, 64, https://oeis.org/A331968; A357234 notes a planar lower bound of 275 for m = 21, https://oeis.org/A357234). Kroger & Validi (arXiv:2612.04002, Dec 2026, https://arxiv.org/abs/2612.04002) prove exact toroidal optima a(10) = 59, a(20) = 259, and a(23) = 344, with no results for n = 4 (mod 6) at n >= 22. Beluhov (arXiv:2301.01152, https://arxiv.org/abs/2301.01152) proves only asymptotic 2mn/3 + O(m+n) for planar grids without explicit constants.
- **Live External Sources Checked:**
  - https://oeis.org/A357359
  - https://oeis.org/A357358
  - https://oeis.org/A331968
  - https://oeis.org/A357234
  - https://oeis.org/A357357
  - https://oeis.org/A360917
  - https://arxiv.org/abs/2612.04002
  - https://arxiv.org/abs/2301.01152
<!-- VERIFYHASH_PRIOR_ART_END -->
