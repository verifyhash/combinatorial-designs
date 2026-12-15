# Half-dependent kings on the 31 x 31 and 36 x 36 boards: 580 and 782 kings, improved lower bounds for OEIS A103139

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234857.svg)](https://doi.org/10.5281/zenodo.25234857)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** a(31) >= 580 and a(36) >= 782, by explicit boards.

| n | lower bound in OEIS A103139 | lower bound here | board |
|---|---|---|---|
| 31 | 576 | 580 | `sets/n31_k580.txt` |
| 36 | 777 | 782 | `sets/n36_k782.txt` |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T05:24:53Z. Its exact values end at n = 11, and a comment
lists lower bounds for later terms; the entries for n = 31 and n = 36 are 576 and 777.
An earlier VerifyHash dataset (kings-half-dependence-a103139-n24-n36-lower-bounds) has boards with 579
and 781 kings; these boards supersede them.
These are lower bounds only: no upper bound is proved or checked in this dataset.

## Files

- `sets/n31_k580.txt`, `sets/n36_k782.txt`: the boards, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count and the rule for every king, and confirms that damaged copies are rejected. It also
confirms that no further king can be added to either board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:17:00Z`
- **Strongest Prior Published Record Checked:** OEIS A103139 (https://oeis.org/A103139, rev. #30, last modified 2021-05-09, fetched live 2026-12-15) lists exact values only through a(11) = 73 and published lower bounds a(31) >= 576 and a(36) >= 777; Howard, Ionascu, and Woolbright (JIS 12 (2009), Art. 09.1.3, https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html) exhibit 777 prisoners on the 36x36 board; Ionascu, Pritikin, and Wright (arXiv:math/0608140, https://arxiv.org/abs/math/0608140) give Theorem 1 lower bound (3/5)n^2 - 4n/30 - C for n = 1 (mod 5). README.md also notes an earlier VerifyHash dataset (kings-half-dependence-a103139-n24-n36-lower-bounds) at 579 and 781, which 580 and 782 strictly supersede.
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/A103139/internal
  - https://oeis.org/history?seq=A103139
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.tex
  - https://arxiv.org/abs/math/0608140
  - https://arxiv.org/html/math/0608140v1
  - https://zenodo.org/api/records?q=A103139
<!-- VERIFYHASH_PRIOR_ART_END -->
