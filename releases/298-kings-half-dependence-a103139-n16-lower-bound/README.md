# 154 half-dependent kings on the 16 x 16 board: a(16) >= 154

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234470.svg)](https://doi.org/10.5281/zenodo.25234470)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** a(16) >= 154, by an explicit board.

| n | OEIS A103139 | here |
|---|---|---|
| 16 | lower bound 153 | lower bound 154 |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T02:56:40Z. Its exact values end at n = 11, and a
comment lists lower bounds for later terms, with 153 for n = 16. No upper bound is
proved or checked in this dataset.

## Files

- `sets/n16_k154.txt`: the board, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count and the rule for every king, and confirms that damaged copies are rejected. It also
confirms that no further king can be added to this board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:06:51Z`
- **Strongest Prior Published Record Checked:** a(16) >= 153 (lower bound for n=16; exact values end at n=11 with a(11)=73), listed in OEIS A103139 (https://oeis.org/A103139, rev. #30) and consistent with Ionascu, Pritikin & Wright (arXiv:math/0608140 / Amer. Math. Monthly 115, 2008), Howard, Ionascu & Woolbright (JIS 12, 2009), and Bullington, Eroh & Winters (JIS 17, 2014).
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/search?q=id:A103139&fmt=text
  - https://oeis.org/history?seq=A103139
  - https://arxiv.org/abs/math/0608140
  - https://arxiv.org/pdf/math/0608140
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.pdf
  - https://arxiv.org/abs/1201.4624
  - https://cs.uwaterloo.ca/journals/JIS/VOL17/Eroh/eroh4.pdf
<!-- VERIFYHASH_PRIOR_ART_END -->
