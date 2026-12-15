# Long induced paths in the n X n torus grid for every multiple of 3

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234907.svg)](https://doi.org/10.5281/zenodo.25234907)

Let a(n) be the maximum number of nodes in an induced (chordless) path in the n X n torus grid graph (OEIS A357359).

**Theorem.** For every n >= 12 divisible by 3, a(n) >= (2n-3)(n+1)/3.

| n | OEIS A357359 | explicit lower bound from OEIS | upper bound from OEIS | here |
|---|---|---|---|---|
| 24 | no term | 327 | 383 | >= **375** |
| 27 | no term | 421 | 485 | >= **476** |
| 30 | no term | 527 | 599 | >= **589** |
| 33 | no term | 645 | 725 | >= **714** |
| 36 | no term | 775 | 863 | >= **851** |
| 39 | no term | 917 | 1013 | >= **1000** |
| 42 | no term | 1071 | 1175 | >= **1161** |
| 45 | no term | 1237 | 1349 | >= **1334** |
| 48 | no term | 1415 | 1535 | >= **1519** |

Prior art: https://oeis.org/A357359, retrieved 2026-12-15T07:50:19Z. Its data are a(3..9) = 5, 8, 14, 21, 28, 39, 50, and it
gives a(n) <= (2n^2-1)/3 and a(n) >= A331968(n-1). The lower bound column puts m = n-1 into the explicit bound
2*floor(m/3)*(2m-3*floor(m/3)-2)+5 <= A331968(m) printed in https://oeis.org/A331968. That entry also gives
A331968(m) <= (2m(m+1)-1)/3, so the theorem exceeds anything the planar (n-1) X (n-1) grid can give, by about n/3 cells.

Only lower bounds are claimed: no upper bound below the OEIS one is proved here for n = 0 (mod 3). The same expression
(2n-3)(n+1)/3 is the exact value for all n = 2 (mod 3), n >= 5, and for n = 12, 15, 18, 21 (earlier VerifyHash datasets),
and also at n = 6 and 9 in the OEIS data. Whether it is exact for every multiple of 3 from 6 on is open.

## Construction

Let n = 3m, m >= 4. Rows and columns are 0..n-1, columns are read mod n. Row r has the following empty cells; all others are filled.

- Basic row: the columns x = 1 - r (mod 3). Used for m+1 <= r <= n-1.
- Row 0: the basic row and also column 5.
- Rows 1 <= r <= m-2: with p = 2r+2, the columns p+1, p+3, and p+5+3i for 0 <= i <= m-2.
- Row m-1: the basic row with column 2m+2 replaced by 2m+1.
- Row m: the basic row and also columns 2m+2, 2m+3.

The number of empty cells is (2m-1)m + (m+1) + (m-2)(m+1) + m + (m+2) = 3m^2 + m + 1, so 6m^2 - m - 1 = (2m-1)(3m+1) = (2n-3)(n+1)/3 cells are filled.

## Proof that it is an induced path

Call a maximal horizontal run of filled cells a run. Below, every run is listed together with all vertical filled pairs (read off
from the lists of empty cells), so each filled cell is seen to have at most two filled neighbours.

**Rows m+1 to n-1.** All runs have two cells. The right cell of a run has its filled vertical neighbour above, and the left cell has it below,
where it is again a right cell. So a strand that enters row m+1 from above in column c leaves row n-1 downwards from column c - 2m + 1.
The possible c are those with c = 2 - m (mod 3), except that column c = 2m+2 has an empty cell above it (row m). So (m+1, 2m+2) has one neighbour only.

**Row 0.** Strands enter it in the columns y = c - 2m + 1 = 0 (mod 3). The run on columns 5, 6 of a basic row is cut down to the single
cell 6. A strand entering at y = 6 goes straight down to column 6 of row 1; one entering at any other y goes down from column y-1.

**Rows 1 to m-2.** Row r has m+1 runs: the single cells p, p+2, p+4 (numbers j = 0, 1, 2) and the pairs p+6+3i, p+7+3i for 0 <= i <= m-3 (numbers
j = 3+i). The next row has p+2 in place of p. Straight down go: the single cells, and the left cell of each pair. Run j of row r is thereby joined to run j-1 (mod m+1) of
row r+1, which is entered at its right cell. So run j of row 1 is joined to run j' = j+4 (mod m+1) of row m-2.
In row 1 (p = 4) the strand from y = 3i enters run j = i-1 for 2 <= i <= m+1 (columns mod n, so i = m and m+1 stand for y = 0 and 3).
Run j = 0 of row 1 is the single cell (1,4). The cell (0,4) above it is empty, so (1,4) has one neighbour only.

**Rows m-1 and m.** Here p = 2m-2 belongs to row m-2. Row m-1 has the single cell p+2, the triple p+4, p+5, p+6, and otherwise pairs. Runs j' = 2 and j' = 3 of row m-2
come down to p+4 and p+6, the two ends of the triple. Below the triple row m is empty, and above its middle cell row m-2 is empty, so these two strands are
joined there. All other strands pass: run j' = 0 enters row m-1 at column 2m-2, j' = 1 at column 2m (the single cell), and j' = 3+i with i >= 1 at column 2m+4+3i.
Pairs are left from their left cell. All of them enter row m at the right cell of a pair, leave it from the left cell, and reach row m+1 in column
c' = 2m-4, 2m-1 and 2m+2+3i respectively. With j' = j+4 (mod m+1) and y = 3(j+1) this is c' = y + 2m + 2 (mod n) in every case.

**Conclusion.** One trip downwards through all n rows takes column c of row m+1 to c' = (c - 2m + 1) + 2m + 2 = c + 3. Start at the end (1,4), where j = 0: the path first reaches row m+1 at
c = 2m+5, and then at 2m+8, 2m+11, ..., up to c = 2m-1 (mod n), which is m-1 arrivals. From c = 2m-1 it comes to y = 0, which is j = m-1 and j' = 2, is joined through the
triple to j' = 3, that is j = m and y = 3, and then goes upwards through row 0 and rows n-1, ..., m+1 to column c = 2m+2, where it stops at the second end (m+1, 2m+2).
All m+1 runs of every row among 1..m-2, all m pairs of every row among m+1..n-1 and all runs of the rows 0, m-1 and m are used. So the filled cells form one path, and since all filled
neighbours were listed, it is induced.

## Files

- `sets/nN.txt`: the path for each N in the table, one "row column" pair per line, in path order, 0-based.
- `verify_torus_multiples_of_three.py`: the verifier (Python 3, standard library only). Run

      python3 verify_torus_multiples_of_three.py

  It checks every listed path over all pairs of cells, checks the closed form cell by cell for n = 12, 15, ..., 240, and confirms that
  altered paths are rejected. It takes a few seconds and prints [VERIFY PASS].

License: MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:17:51Z`
- **Strongest Prior Published Record Checked:** OEIS A357359 (https://oeis.org/A357359, retrieved 2026-12-15) lists exact terms only for n=3..9 (5, 8, 14, 21, 28, 39, 50) with general bounds a(n) <= (2n^2-1)/3, a(n) >= A357358(n)-1 (https://oeis.org/A357358 ends at n=14 with a(12)=88 -> 87 < 91), and a(n) >= A331968(n-1) (https://oeis.org/A331968), whose explicit lower bound 2*floor(m/3)*(2m-3*floor(m/3)-2)+5 gives 327..1415 for n=24..48 and whose upper bound (2m(m+1)-1)/3 limits any planar (n-1)x(n-1) embedding to at most 367..1503 (strictly below 375..1519 by n/3).
- **Live External Sources Checked:**
  - https://oeis.org/A357359
  - https://oeis.org/A331968
  - https://oeis.org/A357358
  - https://oeis.org/A357234
  - https://oeis.org/A357357
  - https://oeis.org/A360917
  - https://arxiv.org/abs/2301.01152
  - https://arxiv.org/abs/2505.13640
<!-- VERIFYHASH_PRIOR_ART_END -->
