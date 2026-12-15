# Long induced cycles in the n X n torus grid for n = 0, 1 (mod 3), and a(19) = 228

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235681.svg)](https://doi.org/10.5281/zenodo.25235681)

Let a(n) be the maximum number of nodes in an induced (chordless) cycle in the n X n torus grid graph (OEIS A357358).

**Theorem.**

- a(n) >= 2n(n-1)/3 for every n = 0 (mod 3), n >= 12, and for every n = 1 (mod 6), n >= 7.
- a(n) >= 2n(n-1)/3 - 4 for every n = 4 (mod 6), n >= 16.
- a(19) = 228, with the upper bound by exhaustive enumeration.

| n | OEIS A357358 | here |
|---|---|---|
| 16 | no term | >= 156 |
| 18 | no term | >= 204 |
| 19 | no term | **228, exact** |
| 21 | no term | >= 280 |
| 22 | no term | >= 304 |
| 24 | no term | >= 368 |
| 25 | no term | >= 400 |
| 27 | no term | >= 468 |
| 28 | no term | >= 500 |
| 30 | no term | >= 580 |
| 31 | no term | >= 620 |
| 33 | no term | >= 704 |
| 34 | no term | >= 744 |

Prior art: https://oeis.org/A357358, retrieved 2026-12-15T10:13:47Z. Its data are a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126; there is
no term for n >= 15 and no construction for general n. An earlier VerifyHash dataset (torus-grid-longest-induced-cycle-a357358) settles all
n = 2 (mod 3) and n = 15, where a(15) = 140 = 2n(n-1)/3. The formulas above also give the listed terms at n = 7, 12, 13 and the value at n = 15.
For n other than 19 only lower bounds are claimed here.

Rows r and columns c run from 0 to n-1 and are cyclic. U, D, L, R are steps up (r-1), down (r+1), left (c-1), right (c+1).

## n = 0 (mod 3)

Let n = 3m, m >= 4. Rows 0 to n-5 are, for r = 0, 1, 2 (mod 3),

    (.XX)^(m-1) X..      (X.X)^(m-2) X...XX      (XX.)^m

and the last four rows are

    (XX.)^(m-2) XXX.X.   (.XX)^(m-2) ..X.XX   (X.X)^m   (XX.)^(m-1) X..

For n = 18:

    .XX.XX.XX.XX.XXX..
    X.XX.XX.XX.XX...XX
    XX.XX.XX.XX.XX.XX.
    .XX.XX.XX.XX.XXX..
    X.XX.XX.XX.XX...XX
    XX.XX.XX.XX.XX.XX.
    .XX.XX.XX.XX.XXX..
    X.XX.XX.XX.XX...XX
    XX.XX.XX.XX.XX.XX.
    .XX.XX.XX.XX.XXX..
    X.XX.XX.XX.XX...XX
    XX.XX.XX.XX.XX.XX.
    .XX.XX.XX.XX.XXX..
    X.XX.XX.XX.XX...XX
    XX.XX.XX.XX.XXX.X.
    .XX.XX.XX.XX..X.XX
    X.XX.XX.XX.XX.XX.X
    XX.XX.XX.XX.XX.X..

**Size.** Rows 0 to n-5 contain m-1, m-1 and m-2 rows of the three kinds, with 2m-1, 2m-1 and 2m chosen cells. The last four have 2m, 2m-1, 2m, 2m-1. The sum is
6m^2 - 2m = 2n(n-1)/3.

**Two neighbours.** Outside the last six columns a cell is empty exactly when c = r (mod 3), so a chosen cell there has one chosen horizontal and one
chosen vertical neighbour. The last six columns and the two columns next to them contain the same neighbourhoods for all m >= 4, because rows
0 to n-5 repeat with period 3. So the check for n = 12 and n = 15 covers all m.

**One cycle.** Put k = n - 4, A = RURURR, B = LDLDLL, and start at (0,1). Follow, for even m,

    (UL)^3 UURR (DR)^k [A (DR)^k]^(m/2-2) A (DR)^(k-1) RDDRDDLL (UL)^k [B (UL)^k]^(m/2-2) B (UL)^(k-2)

and for odd m

    (UL)^3 UURR (DR)^k [A (DR)^k]^((m-3)/2) RUULUULL (UL)^(k-1) [B (UL)^k]^((m-3)/2) B (UL)^(k-2).

The j-th block (DR)^k (j = 0, 1, ...) starts at (n-5-6j, 0), and the block A after it at (n-9-6j, n-4): (DR)^k goes k = -4 rows down and k columns right, and A
goes two rows up and four columns right. In the second half the blocks B start in column n-1, six rows further down each time, in rows 4, 10, ... for
even m and 1, 7, ... for odd m. The blocks DR and UL stay on c - r = 1, 2 (mod 3), which are chosen cells; the blocks A and B lie in the
rows of period 3, and the remaining pieces are at the fixed places next to the last four rows. So the walk stays on chosen cells and returns to (0,1).
Its length is 2n(n-1)/3, the number of chosen cells. It never steps straight back, so it runs around one cycle of the two-neighbour graph, a whole
number of times. That number is 1, because (UL)^3 UU occurs only once in the word. Hence this cycle contains all chosen cells.

## n = 1 (mod 6)

Let n = 3a + 4. Let W be the cyclic word X.X.(XX.)^a with positions 0..n-1, and let C be the set of cells (r,c) for which position x = (c - 2r) mod n of W is X. Right, left, up and down
change x by +1, -1, +2, -2. The chosen positions are 0, 2, 4+3i and 5+3i (0 <= i < a), with these chosen neighbours:

- 0: up (2) and down (n-2 = 5+3(a-1)).  2: up (4) and down (0).
- 4+3i: right (5+3i) and down (2+3i).  5+3i: left (4+3i) and up (7+3i, which is position 0 for i = a-1).

So C is a disjoint union of induced cycles with n(2a+2) = 2n(n-1)/3 cells. From position 0 the moves up, up, (right, up)^a visit every chosen position once and
return to position 0, a+2 rows higher. So the number of cycles is gcd(a+2, 3a+4) = gcd(a+2, 2). For n = 1 (mod 6), a is odd and C is one cycle.

## n = 4 (mod 6)

Now a is even, a >= 4, and C consists of two cycles; a cell at position 0 lies in one or the other according to the parity of its row.
Going up from position 0 in row q, the cycle meets position 4+3i and 5+3i in row q-2-i.

- T1 = (3,11), (2,11), (2,12) has positions 5, 7, 8 and is a stretch of the cycle with q = 5. Its outer neighbours on the cycle are (3,10) and (1,12).
- T2 = (1,9), (1,10), (0,10) has positions 7, 8, 10 and is a stretch of the cycle with q = 4. Its outer neighbours on the cycle are (2,9) and (0,11).

These are different cycles. Remove T1 and T2, which leaves two induced paths, and add (1,11) and (2,10), which are at the empty positions 9 and 6. Their chosen neighbours are now

- (1,11): (1,12) and (0,11), since (1,10) and (2,11) were removed;
- (2,10): (2,9) and (3,10), since (1,10) and (2,11) were removed.

Each new cell joins an end of one path to an end of the other, and the new cells are not adjacent. The result is one induced cycle with 2n(n-1)/3 - 6 + 2 cells.

## a(19) = 228

19 = 1 (mod 6) gives 228 cells. For an induced cycle with L cells the number of adjacent empty-empty pairs is S = 2n^2 - 3L, so L >= 229 means S <= 35. The verifier
enumerates all row-by-row fillings with such S (its header explains the bound on partial sums) and finds no induced cycle.

## Files and verification

- `graphs/nN.txt`: the chosen cells for each N, one "row column" pair per line, 0-based.
- `verify_torus_induced_cycle_families.py`: the verifier (Python 3.10 or later, standard library only, a few minutes).

    python3 verify_torus_induced_cycle_families.py

It checks every file, all three families for every n up to 200 (two chosen neighbours per cell, one component, size, walk and splice steps), the enumeration for n = 19,
and that damaged inputs are rejected. The statements for all n rest on the proofs above.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:34:16Z`
- **Strongest Prior Published Record Checked:** OEIS A357358 (https://oeis.org/A357358, retrieved 2026-12-15): exact terms only for n = 3..14 (6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126; Pontus von Brömssen & Elijah Beregovsky, 2022) and asymptotic a(n) ~ 2*n^2/3, with no terms for n >= 15 and no explicit general-n torus construction. Related planar grid results: OEIS A357357 (https://oeis.org/A357357) up to n = 17 (a_grid(15) = 140, a_grid(17) = 180, implying weaker (n-1)x(n-1) embeddings such as a_torus(16) >= 140 and a_torus(18) >= 180) and Nikolai Beluhov (2023, https://arxiv.org/abs/2301.01152, Proposition 3) giving 2mn/3 + O(m+n) for grid graphs.
- **Live External Sources Checked:**
  - https://oeis.org/A357358
  - https://oeis.org/A357358/b357358.txt
  - https://oeis.org/A357357
  - https://oeis.org/A357359
  - https://oeis.org/A331968
  - https://oeis.org/A360915
  - https://arxiv.org/abs/2301.01152
  - https://arxiv.org/abs/2311.15899
<!-- VERIFYHASH_PRIOR_ART_END -->
