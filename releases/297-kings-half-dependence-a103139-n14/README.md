# Half-dependent sets of kings: a(14) = 117

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25223235.svg)](https://doi.org/10.5281/zenodo.25223235)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** a(14) = 117.

| n | status in OEIS A103139 | here |
|---|---|---|
| 11 | a(11) = 73 (last term) | reproduced |
| 14 | lower bound 117 | a(14) = 117, exact |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T02:49:20Z. The lower bound 117 is already
listed in a comment there and is not new. New here is that it cannot be improved. The published table of
exact values (arXiv:math/0608140) also ends at n = 11. The terms a(12) = 86 and a(13) = 102 are treated
in the companion dataset kings-half-dependence-a103139-n12-n13.

## Files

- `sets/n14_k117.txt`: a board attaining the maximum, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It (1) checks the board square by square and confirms that damaged copies are rejected, and
(2) computes the exact maximum over all placements. Squares are filled in reading order. The state is
the occupancy of the last 2n+2 squares, which is enough to test a square once its last neighbour is
filled. For each of the 2^30 states the largest number of kings reaching it is kept. Removing kings never
breaks the rule, so a state whose count is below that of the empty state can be dropped.
The same routine is first required to reproduce a(1), ..., a(11).

Measured with two processes: about 66 seconds in total.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T05:21:58Z`
- **Strongest Prior Published Record Checked:** For n=14, the best published lower bound found is 117 (comment in OEIS A103139, https://oeis.org/A103139). The best finite-board upper bound found is (7n^2+4n)/11, giving a(14) <= 129 (Howard, Ionascu, Woolbright, 'Introduction to the Prisoners and Guards Game', J. Integer Sequences 12 (2009) 09.1.3, https://arxiv.org/abs/0801.0833). Published exact values end at n=11, a(11)=73 (Ionascu, Pritikin, Wright, https://arxiv.org/abs/math/0608140, Table 1). No published exact value or proof of optimality for n=14 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A103139 (read via fetch agent: data ends at a(11)=73; comment lists lower bounds 73, 86, 102, 117, ...; page last modified 2026-12-14)
  - https://arxiv.org/abs/math/0608140 (Ionascu, Pritikin, Wright; Table 1 gives exact values for n=1..11 only; later sections seen only in summary)
  - https://arxiv.org/html/0801.0833v1 (Howard, Ionascu, Woolbright; partially read; Cor. 4.3 P(n) <= (2n^2+n)/3)
  - https://arxiv.org/abs/0801.0833 (search result only; abstract states upper bound (7n^2+4n)/11)
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html (abstract page)
  - https://cs.uwaterloo.ca/journals/JIS/VOL17/Eroh/eroh4.html (Prisoners and Guards on Rectangular Boards; abstract read, PDF body not readable)
  - https://oeis.org/A260090 (different problem: each king attacks at most one other)
  - https://msp.org/involve/2016/9-4/involve-v9-n4-p10-s.pdf (attempted, connection reset, NOT read)
<!-- VERIFYHASH_PRIOR_ART_END -->
