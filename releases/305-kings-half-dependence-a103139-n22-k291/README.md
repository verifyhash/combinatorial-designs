# Half-dependent kings on the 22 x 22 board: a set of 291 kings, improved lower bound for OEIS A103139

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234642.svg)](https://doi.org/10.5281/zenodo.25234642)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** a(22) >= 291, by an explicit board.

| n | lower bound in OEIS A103139 | lower bound here | board |
|---|---|---|---|
| 22 | 289 | 291 | `sets/n22_k291.txt` |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T04:03:38Z. Its exact values end at n = 11, and a
comment lists lower bounds for later terms. The general bound a(n) >= (3 n^2 - 7)/5 of Ionascu, Pritikin
and Wright (arXiv:math/0608140) also gives 289 at n = 22. An earlier VerifyHash dataset,
kings-half-dependence-a103139-n17-n25-lower-bounds, has a board with 290 kings; this one replaces it.
This is a lower bound only: no upper bound is proved or checked in this dataset.

## Files

- `sets/n22_k291.txt`: the board, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count and the rule for every king, and confirms that damaged copies are rejected. It also
confirms that no further king can be added to this board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:11:52Z`
- **Strongest Prior Published Record Checked:** OEIS A103139 (https://oeis.org/A103139, exact through n=11, comments listing lower bounds for n>=11) and Ionascu, Pritikin & Wright, 'k-Dependence and Domination in Kings Graphs' (https://arxiv.org/abs/math/0608140; Amer. Math. Monthly 115 (2008), 820-836, https://www.jstor.org/stable/27642610) both give a(22) >= 289 (README also notes an earlier VerifyHash dataset with 290 kings, which 291 strictly beats).
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/A103139/internal
  - https://oeis.org/A103139/b103139.txt
  - https://arxiv.org/abs/math/0608140
  - https://www.jstor.org/stable/27642610
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html
  - https://cs.uwaterloo.ca/journals/JIS/VOL17/Eroh/eroh4.html
  - https://arxiv.org/abs/1201.4624
<!-- VERIFYHASH_PRIOR_ART_END -->
