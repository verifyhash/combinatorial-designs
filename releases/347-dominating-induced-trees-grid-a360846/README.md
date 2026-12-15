# Number of dominating induced trees in the grid graph P_m x P_n: exact values for m = 5..10, n up to 120

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25246599.svg)](https://doi.org/10.5281/zenodo.25246599)

A *dominating induced tree* of a graph G is a vertex set D such that the induced
subgraph G[D] is a tree (connected and acyclic) and D is a dominating set of G
(every vertex of G is in D or adjacent to a vertex of D).

Let T(m,n) denote the number of dominating induced trees of the grid graph
P_m x P_n. T(m,n) = T(n,m).

This dataset contains **585 exact values** of T(m,n) for m = 5,...,10 and
n up to 120, all of them in the range m + n >= 31.

## Prior art (live, retrieved 2026-12-15T16:16:02Z)

* OEIS [A360846](https://oeis.org/A360846) — "Array read by antidiagonals: T(m,n) is the
  number of dominating induced trees in the grid graph P_m X P_n" (A. Howroyd, Feb 2023).
  The published b-file [b360846.txt](https://oeis.org/A360846/b360846.txt) contains
  exactly 435 terms, i.e. antidiagonals 1..29, which is all cells with m + n <= 30.
  The only stated formula is the symmetry T(n,m) = T(m,n); no closed form and no
  recurrence is given.
* OEIS [A360847](https://oeis.org/A360847) — main diagonal T(n,n), published for n <= 14.

Hence every cell with m + n >= 31 is outside the published range, and every value in
this dataset is new.

## Contents

* `graphs/a360846_rows_5_10.txt` — lines `m n T(m,n)`, for m = 5..10 and all
  n with m + n >= 31, n <= 120. Values are exact integers (up to 302 decimal digits).
* `graphs/b360846.txt` — the published OEIS b-file of A360846 (435 terms), used as the
  cross-check set by the verifier.

## Selected new values

| m | n | T(m,n) |
|---|---|--------|
| 5 | 26 | 170762672784877741352262319 |
| 6 | 25 | 8044328079112918533427413033497 |
| 7 | 24 | 124640862691481578862486944367191542 |
| 8 | 23 | 647180364080360430302915396219669474631 |
| 9 | 22 | 1139259770177164421594857529370967495825043 |
| 10 | 21 | 684453408029533884165721645809444274234967789 |
| 5 | 120 | 5322008423300722736454848709441340485637... (122 digits) |
| 10 | 120 | 2603804319687271052562426392676825191600... (261 digits) |

(The first row of the table lists, for each m, the first cell beyond the published
range; full values for all 585 cells are in the data file.)

## Verification

```
python3 verify_dominating_induced_trees_grid.py --data .
```

The verifier independently recomputes T(m,n) for all m = 1..10 and n = 1..120 with
exact integer arithmetic, checks the symmetry T(m,n) = T(n,m), checks that **all 435
published OEIS A360846 terms that fall in the range m <= 10, n <= 120 are reproduced exactly**
(245 cells), and then checks every one of the 585 staged values. It prints
`[VERIFY PASS]` and exits 0 only if all checks succeed. Runtime: a few minutes.

## License

MIT (see LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T16:26:33Z`
- **Strongest Prior Published Record Checked:** OEIS A360846 by Andrew Howroyd (Feb 2023, https://oeis.org/A360846 and https://oeis.org/A360846/b360846.txt): 435 terms covering antidiagonals 1..29 (all cells with m+n<=30), with only the symmetry formula T(n,m)=T(m,n) and no closed form or recurrence for m>=3; main diagonal OEIS A360847 (https://oeis.org/A360847) gives n<=14 (m+n<=28), and OEIS A360848 (https://oeis.org/A360848) covers only row m=2.
- **Live External Sources Checked:**
  - https://oeis.org/A360846
  - https://oeis.org/A360846/b360846.txt
  - https://oeis.org/A360847
  - https://oeis.org/A360848
  - https://oeis.org/search?q=%22dominating+induced+trees%22&fmt=text
  - https://oeis.org/search?q=766,7629,78981,820308&fmt=text
  - https://oeis.org/search?q=2685,46032,820308,14605388&fmt=text
<!-- VERIFYHASH_PRIOR_ART_END -->
