# Half-dependent kings: a(17) >= 174, a(19) >= 217, a(20) >= 240, a(22) >= 290, a(23) >= 320, a(25) >= 377

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234503.svg)](https://doi.org/10.5281/zenodo.25234503)

A set of kings on an n x n board is *half-dependent* if every king attacks at most as many kings as
empty squares. Equivalently, a king in a corner, on an edge or in the interior has at most 1, 2 or 4
occupied neighbours. Let a(n) be the largest size of such a set (OEIS A103139).

**Result.** Explicit boards that improve six of the lower bounds listed in the OEIS entry.

| n | lower bound in OEIS A103139 | lower bound here | board |
|---|---|---|---|
| 17 | 173 | 174 | `sets/n17_k174.txt` |
| 19 | 216 | 217 | `sets/n19_k217.txt` |
| 20 | 239 | 240 | `sets/n20_k240.txt` |
| 22 | 289 | 290 | `sets/n22_k290.txt` |
| 23 | 318 | 320 | `sets/n23_k320.txt` |
| 25 | 375 | 377 | `sets/n25_k377.txt` |

Prior art: https://oeis.org/A103139, retrieved 2026-12-15T03:12:07Z. Its exact values end at n = 11, and a
comment lists lower bounds for later terms. Ionascu, Pritikin and Wright (arXiv:math/0608140) state
a(n) >= (3 n^2 - 7)/5 for all n <= 35, which is weaker than the listed bounds at these sizes.
These are lower bounds only: no upper bound is proved or checked in this dataset.

The boards for n = 17, 19, 22, 23 and 25 are symmetric under left-right reflection. In the board for
n = 20, columns 2 to 20 are symmetric under left-right reflection.

## Files

- `sets/n<n>_k<k>.txt`: the boards, `K` = king, `.` = empty.
- `verify_kings_half_dependence.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_kings_half_dependence.py

It checks the count and the rule for every king, and confirms that damaged copies are rejected. It also
confirms that no further king can be added to any of these boards.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:07:12Z`
- **Strongest Prior Published Record Checked:** OEIS A103139 (https://oeis.org/A103139, rev #30, live DB 2026-12-14): exact terms end at a(11) = 73, and the lower-bound comment lists a(17) >= 173, a(19) >= 216, a(20) >= 239, a(22) >= 289, a(23) >= 318, a(25) >= 375. Ionascu, Pritikin & Wright (arXiv:math/0608140 / Amer. Math. Monthly 115 (2008), 820-836, https://arxiv.org/abs/math/0608140) report a(n) >= (3n^2 - 7)/5 for n <= 35 (giving ceilings 172, 216, 239, 289, 316, 374) and h(K[n,n]) >= (3n^2 + 3)/5 = 318 for n = 23. No stronger public bounds for non-toroidal A103139 were found in subsequent literature (Howard-Ionascu-Woolbright JIS 2009, Bullington-Eroh-Winters JIS 2014, arXiv:1201.4624, or Joel Cruz Cabrera's Nov/Dec 2026 toroidal A101201 / Palomar entry PALOMAR-2026-11-26-000025).
- **Live External Sources Checked:**
  - https://oeis.org/A103139
  - https://oeis.org/search?q=id:A103139&fmt=text
  - https://oeis.org/history?seq=A103139
  - https://arxiv.org/abs/math/0608140
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.html
  - https://cs.uwaterloo.ca/journals/JIS/VOL12/Ionascu/ionascu.pdf
  - https://arxiv.org/abs/1201.4624
  - https://cs.uwaterloo.ca/journals/JIS/vol17.html
<!-- VERIFYHASH_PRIOR_ART_END -->
