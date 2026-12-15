# Longest induced cycles in the n X n torus grid: exact for all n = 2 (mod 3), and n = 15

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235509.svg)](https://doi.org/10.5281/zenodo.25235509)

Let a(n) be the maximum number of nodes in an induced (chordless) cycle in the n X n torus grid graph (OEIS A357358).

**Theorem.** For every n >= 5 with n = 2 (mod 3), a(n) = n(2n-1)/3.

In addition a(15) = 140, by exhaustive enumeration.

| n | OEIS A357358 | here (exact) |
|---|---|---|
| 5, 8, 14 | 15, 40, 126 | reproduced |
| 10, 12, 13 | 58, 88, 104 | reproduced |
| **11** | **73** | **77** (the listed term is too small) |
| 15 | no term | 140 |
| 17 | no term | 187 |
| 20 | no term | 260 |
| 23 | no term | 345 |
| 26, 29, 32, ... | no term | 442, 551, 672, ... = n(2n-1)/3 |

Prior art: https://oeis.org/A357358, retrieved 2026-12-15T10:02:56Z. Its data are a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126.

**The listed a(11) = 73 is contradicted by this induced cycle with 77 cells**, which can be checked by hand
(every X has exactly two X neighbours on the torus, and the X cells are connected):

    X.XX.XX.XX.
    X.X.XX.XX.X
    .XX.X.XX.XX
    XX.XX.X.XX.
    X.XX.XX.X.X
    .XX.XX.XX.X
    .X.XX.XX.XX
    XX.X.XX.XX.
    X.XX.X.XX.X
    .XX.XX.X.XX
    XX.XX.XX.X.

No induced cycle with 78 or more cells exists for n = 11, by the proof below and by enumeration.

**Corollary (longest induced paths, OEIS A357359).** Deleting one cell of an induced cycle leaves an induced path, so the
longest induced path has at least n(2n-1)/3 - 1 = (2n-3)(n+1)/3 cells for every n = 2 (mod 3), n >= 5. An earlier VerifyHash
dataset proves that this is also an upper bound, and had equality for n = 2 (mod 6) only up to n = 302; equality now holds for all
n = 2 (mod 3), n >= 5.

## Upper bound

Take an induced cycle with L cells. Rows are cyclic. In row r let e_r be the number of empty cells, h_r the number of horizontally adjacent
empty pairs, and v_r the number of columns in which rows r and r+1 are both empty. Put d_r = 3e_r - n.

Row r has n - 2e_r + h_r horizontal cycle edges, and n - e_r - e_(r+1) + v_r cycle edges join it to row r+1. The degrees in row r
sum to 2(n - e_r). Hence

    4d_r + d_(r-1) + d_(r+1) = 3(2h_r + v_(r-1) + v_r) >= 0.

Let n = 2 (mod 3). Then d_r = 1 + 3g_r with g_r an integer, and

    4g_r + g_(r-1) + g_(r+1) >= -2.        (1)

**Claim.** sum(g_r) >= 0. If g_r = -m < 0, then by (1) the positive parts of its two neighbours add to at least 4m - 2. Each
positive entry has at most two negative neighbours, so the positive entries add to at least the sum of (4m-2)/2 = 2m - 1 >= m over all
negative entries.

So sum(d_r) >= n. Since sum(d_r) = 3(n^2 - L) - n^2 = 2n^2 - 3L, this gives L <= (2n^2 - n)/3 = n(2n-1)/3.

## Construction

Let n = 3j + 2 with j >= 1. Leave cell (r, c) empty exactly when its index x = (c - 2r) mod n is 1, 4, 7, ..., 3j+1, and choose all
other cells. The rule is consistent on the torus because it depends only on c - 2r modulo n. Each row has j + 1 empty cells, so
n(2j+1) = n(2n-1)/3 cells are chosen. The chosen indices are 0, the numbers 3i (1 <= i <= j) and the numbers 3i+2 (0 <= i < j).

A step right or left changes x by +1 or -1, a step down or up by -2 or +2. The chosen neighbours are:

- x = 3i+2 (0 <= i < j): right (3i+3) and down (3i). Left is 3i+1 and up is 3i+4, both empty.
- x = 3i (1 <= i <= j): left (3i-1) and up (3i+2, which is index 0 when i = j). Right is 3i+1 and down is 3i-2, both empty.
- x = 0: up (2) and down (n-2 = 3j). Right is 1 and left is n-1 = 3j+1, both empty.

So every chosen cell has exactly two chosen neighbours. Start at index 0 and go down to index 3j. Then alternate left and down,
through 3j-1, 3j-3, 3j-4, ..., 3, 2, until index 0 is reached again. This round visits all 2j + 1 chosen indices once and uses j + 1 steps
down. Since gcd(j+1, 3j+2) = 1, the walk is back in its starting row with index 0 only after n rounds, and then it has visited
n(2j+1) distinct cells, that is, all chosen cells. The pattern is therefore one induced cycle.

## The case n = 15

The number of adjacent empty-empty pairs is S = 2n^2 - 3L. The verifier enumerates all row-by-row fillings with S at most its value at
L = 141 (its header explains the bound on partial sums) and finds no induced cycle. The file `graphs/n15.txt` has 140 cells.

## Files

- `graphs/nN.txt` for N = 10 to 15, 17, 20, 23, ..., 50: an optimal cycle as a vertex set, one "row column" pair per line, 0-based.
- `verify_torus_induced_cycle.py`: the verifier (Python 3.10 or later, standard library only, under a minute).

## Verification

    python3 verify_torus_induced_cycle.py

It checks every file in `graphs/` and the construction for all n = 2 (mod 3) up to 302 (two chosen neighbours per cell, one connected
component, stated size), tests the row identity and the integer inequality on small sizes, confirms by exhaustive enumeration that no
longer induced cycle exists for n = 4 to 15 and n = 17, compares the enumeration with a plain listing of all induced cycles for n = 4, 5, 6,
and confirms that damaged inputs are rejected. The statement for all n rests on the written proof above.
Nothing is claimed for n = 0 or 1 (mod 3) beyond the listed sizes.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:30:36Z`
- **Strongest Prior Published Record Checked:** OEIS A357358 (https://oeis.org/A357358, last updated Dec 14 2022) lists only a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126 (with erroneous a(11) = 73), no terms for n >= 15, and only the asymptotic formula a(n) ~ 2*n^2/3; OEIS A357359 (https://oeis.org/A357359) lists only a(3..9) = 5, 8, 14, 21, 28, 39, 50 and upper bound (2*n^2-1)/3.
- **Live External Sources Checked:**
  - https://oeis.org/A357358
  - https://oeis.org/search?q=id:A357358&fmt=text
  - https://oeis.org/A357358/b357358.txt
  - https://oeis.org/A357359
  - https://oeis.org/search?q=id:A357359&fmt=text
  - https://oeis.org/search?q=id:A357357&fmt=text
  - https://oeis.org/search?q=id:A331968&fmt=text
  - https://oeis.org/search?q=id:A360915&fmt=text
<!-- VERIFYHASH_PRIOR_ART_END -->
