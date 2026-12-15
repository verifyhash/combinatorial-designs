# Half-dependent kings on n x n boards: twelve improved lower bounds for OEIS A103139, n = 24 and 26 to 36

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234519.svg)](https://doi.org/10.5281/zenodo.25234519)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** Explicit boards that improve twelve published lower bounds.

| n | lower bound in OEIS A103139 | best published lower bound found | lower bound here | board |
|---|---|---|---|---|
| 24 | 345 | 345 | 346 | `sets/n24_k346.txt` |
| 26 | 405 | 405 | 407 | `sets/n26_k407.txt` |
| 27 | 438 | 438 | 440 | `sets/n27_k440.txt` |
| 28 | 471 | 471 | 472 | `sets/n28_k472.txt` |
| 29 | 504 | 504 | 507 | `sets/n29_k507.txt` |
| 30 | 540 | 540 | 542 | `sets/n30_k542.txt` |
| 31 | 576 | 576 | 579 | `sets/n31_k579.txt` |
| 32 | 614 | 614 | 617 | `sets/n32_k617.txt` |
| 33 | 654 | 654 | 658 | `sets/n33_k658.txt` |
| 34 | 693 | 694 | 696 | `sets/n34_k696.txt` |
| 35 | 735 | 735 | 740 | `sets/n35_k740.txt` |
| 36 | 777 | 777 | 781 | `sets/n36_k781.txt` |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T03:29:56Z. Its exact values end at n = 11, and a
comment lists lower bounds for later terms. Ionascu, Pritikin and Wright (arXiv:math/0608140) show a
board with 694 kings for n = 34, one more than the OEIS comment, and state a(n) >= (3 n^2 - 7)/5 for
all n <= 35, which does not exceed the listed bounds at these sizes.
These are lower bounds only: no upper bound is proved or checked in this dataset.

## Files

- `sets/n<n>_k<k>.txt`: the boards, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count and the rule for every king, and confirms that damaged copies are rejected. It also
confirms that no further king can be added to any of these boards.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:07:55Z`
- **Strongest Prior Published Record Checked:** OEIS A103139 (rev #30, May 9, 2021, https://oeis.org/A103139) gives exact values only through n=11 (a(11)=73) and lower bounds 345 (n=24), 405 (26), 438 (27), 471 (28), 504 (29), 540 (30), 576 (31), 614 (32), 654 (33), 693 (34), 735 (35), 777 (36); Eugen J. Ionascu, Dan Pritikin, and Stephen E. Wright, 'k-Dependence and Domination in Kings Graphs' (https://arxiv.org/abs/math/0608140, Amer. Math. Monthly 115 (2008), 820-836, https://www.jstor.org/stable/27642610) additionally exhibit a 694-king board for n=34 (Figure 1c), state h(K[n,n]) >= (3n^2 - 7)/5 for n <= 35 (which does not exceed the OEIS bounds at these sizes), and prove Theorem 1's (3n^2 + 3)/5 = 471 (n=28) and 654 (n=33). All 12 submitted boards strictly beat these best live records by +1 to +5 kings.
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/search?q=id:A103139&fmt=text
  - https://oeis.org/history?seq=A103139
  - https://oeis.org/A103139/b103139.txt
  - https://arxiv.org/abs/math/0608140
  - https://arxiv.org/html/math/0608140v1
  - https://www.jstor.org/stable/27642610
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html
<!-- VERIFYHASH_PRIOR_ART_END -->
