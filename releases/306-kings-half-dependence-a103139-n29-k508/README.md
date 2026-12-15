# Half-dependent kings on the 29 x 29 board: 508 kings, an improved lower bound for OEIS A103139

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234697.svg)](https://doi.org/10.5281/zenodo.25234697)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** a(29) >= 508, by an explicit board that is symmetric under both the left-right and the
top-bottom reflection.

| n | lower bound in OEIS A103139 | lower bound here | board |
|---|---|---|---|
| 29 | 504 | 508 | `sets/n29_k508.txt` |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T04:20:02Z. Its exact values end at n = 11, and a comment
lists lower bounds for later terms; the entry for n = 29 is 504. Ionascu, Pritikin and Wright
(arXiv:math/0608140) state a(n) >= (3 n^2 - 7)/5 for all n <= 35, which gives 504 here.
An earlier VerifyHash dataset (kings-half-dependence-a103139-n24-n36-lower-bounds) has a board with 507
kings for n = 29; this board supersedes it.
This is a lower bound only: no upper bound is proved or checked in this dataset.

## Files

- `sets/n29_k508.txt`: the board, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count, the rule for every king and both reflections, and confirms that damaged copies are
rejected. It also confirms that no further king can be added to this board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:13:58Z`
- **Strongest Prior Published Record Checked:** a(29) >= 504 in OEIS A103139 (https://oeis.org/A103139) and Ionascu, Pritikin, and Wright, 'k-Dependence and Domination in Kings Graphs', arXiv:math/0608140 (https://arxiv.org/abs/math/0608140) / Amer. Math. Monthly 115 (2008), 820-836 (a(n) >= (3n^2 - 7)/5 for n <= 35, giving ceil(503.2) = 504 for n = 29); README also notes an earlier internal/VerifyHash dataset with 507 kings for n = 29, which 508 strictly supersedes.
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/A103139/internal
  - https://arxiv.org/abs/math/0608140
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html
  - https://arxiv.org/abs/1201.4624
  - https://zenodo.org/api/records?q=A103139
  - https://api.openalex.org/works?filter=cites:W1849334364
<!-- VERIFYHASH_PRIOR_ART_END -->
