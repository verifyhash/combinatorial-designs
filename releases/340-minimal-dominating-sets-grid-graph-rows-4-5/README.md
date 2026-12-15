# Number of minimal dominating sets in the grid graph P_4 x P_n (n <= 46) and P_5 x P_n (n <= 34)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242261.svg)](https://doi.org/10.5281/zenodo.25242261)

A *dominating set* of a graph G is a set D of vertices with N[v] cap D != {} for every
vertex v, where N[v] is the closed neighbourhood of v.  D is a *minimal dominating set*
if no proper subset of D is dominating, equivalently if every v in D has a *private
neighbour*: a vertex u in N[v] with N[u] cap D = {v}.

Let T(m,n) be the number of minimal dominating sets of the grid graph P_m x P_n.
This dataset gives exact values of T(4,n) for n = 1..46 and T(5,n) for n = 1..34.

## Prior art (live, retrieved 2026-12-15)

- OEIS A286847, array T(m,n): <https://oeis.org/A286847>
- b-file (Andrew Howroyd), 153 terms = antidiagonals 1..17: <https://oeis.org/A286847/b286847.txt>
  This covers exactly the cells with m + n <= 18, hence row 4 up to n = 14 and row 5
  up to n = 13.
- OEIS A290382, main diagonal T(n,n): <https://oeis.org/A290382> (n = 0..12).

All 69 cells of this dataset that overlap the published b-file agree with it exactly
(rows 4 and 5, n <= 14 and n <= 13 respectively, plus the transposed cells T(m,4),
T(m,5)).

## New exact values

Row 4, n = 15..46 (prior published frontier: n = 14):

| m | n | T(m,n) |
|---|---|--------|
| 4 | 15 | 2108846262 |
| 4 | 16 | 8894919408 |
| 4 | 17 | 37517488090 |
| 4 | 18 | 158213906606 |
| 4 | 19 | 667325482667 |
| 4 | 20 | 2814358571169 |
| 4 | 21 | 11869752509350 |
| 4 | 22 | 50061328702895 |
| 4 | 23 | 211133509264651 |
| 4 | 24 | 890467732568393 |
| 4 | 25 | 3755565096823696 |
| 4 | 26 | 15839227579978137 |
| 4 | 27 | 66802473814819432 |
| 4 | 28 | 281741405234487780 |
| 4 | 29 | 1188253950833452911 |
| 4 | 30 | 5011497964570713004 |
| 4 | 31 | 21136154556538522884 |
| 4 | 32 | 89142411370273971629 |
| 4 | 33 | 375960960394255447862 |
| 4 | 34 | 1585627455090207539554 |
| 4 | 35 | 6687434493197155468835 |
| 4 | 36 | 28204469451255262960091 |
| 4 | 37 | 118953254059549061109480 |
| 4 | 38 | 501689159891063291270752 |
| 4 | 39 | 2115890116784568473087315 |
| 4 | 40 | 8923834370785908744649687 |
| 4 | 41 | 37636557488216530625878280 |
| 4 | 42 | 158733387495198431475458083 |
| 4 | 43 | 669463149100109248918751559 |
| 4 | 44 | 2823482288567255287093159835 |
| 4 | 45 | 11908127045023533351760129338 |
| 4 | 46 | 50222907476464482898969205093 |

Row 5, n = 14..34 (prior published frontier: n = 13):

| m | n | T(m,n) |
|---|---|--------|
| 5 | 14 | 75299621511 |
| 5 | 15 | 455966503751 |
| 5 | 16 | 2761278060243 |
| 5 | 17 | 16722978306717 |
| 5 | 18 | 101269564599078 |
| 5 | 19 | 613296469720244 |
| 5 | 20 | 3714075148406830 |
| 5 | 21 | 22492285645826200 |
| 5 | 22 | 136212624437829964 |
| 5 | 23 | 824896353079518606 |
| 5 | 24 | 4995542875972419811 |
| 5 | 25 | 30252788097051090691 |
| 5 | 26 | 183209629025771098980 |
| 5 | 27 | 1109509942304175838816 |
| 5 | 28 | 6719145225850159598630 |
| 5 | 29 | 40690864697353440261838 |
| 5 | 30 | 246422170389424893317466 |
| 5 | 31 | 1492322370041193847279267 |
| 5 | 32 | 9037441914117824059810619 |
| 5 | 33 | 54730370204476299670937918 |
| 5 | 34 | 331444834897766459234846419 |

53 cells are new relative to the live published tables.

## Verification

```
python3 verify_minimal_dominating_sets_grid.py
```

Prints `[VERIFY PASS]` and exits 0 only if: (1) an exhaustive enumeration over all
2^(mn) vertex subsets, applying the definition of a minimal dominating set directly,
reproduces T(m,n) for every grid with m*n <= 20; (2) an independent exact
column-transfer computation reproduces every one of the 80 values in
`graphs/minimal_dominating_sets_grid.json`; (3) perturbed values are rejected and the
independent anchors T(2,2)=6, T(3,3)=16, T(4,4)=306, T(4,5)=1167 are reproduced.

## License

MIT, see LICENSE.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:18:26Z`
- **Strongest Prior Published Record Checked:** OEIS A286847 (https://oeis.org/A286847) and its live b-file by Andrew Howroyd (https://oeis.org/A286847/b286847.txt, 153 terms = antidiagonals 1..17, covering m+n <= 18), which publish row 4 only up to T(4,14) = 500260465 and row 5 only up to T(5,13) = 12429415244; OEIS A290382 (https://oeis.org/A290382) covers only the main diagonal T(n,n) for n=0..12, and dedicated row sequences exist only for rows 1-3 (A253412, A290379, A286848).
- **Live External Sources Checked:**
  - https://oeis.org/A286847
  - https://oeis.org/A286847/b286847.txt
  - https://oeis.org/A290382
  - https://oeis.org/A286848
  - https://mathworld.wolfram.com/MinimalDominatingSet.html
  - https://arxiv.org/abs/2408.08053
<!-- VERIFYHASH_PRIOR_ART_END -->
