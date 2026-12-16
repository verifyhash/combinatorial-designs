# Proper transposed sesqui arrays (20,15,16), (28,21,8) and (30,24,25)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25279308.svg)](https://doi.org/10.5281/zenodo.25279308)

## Definition

A **row-column design** is an `r x c` array on `v` symbols that is *binary* (no
symbol occurs more than once in any row or in any column) and *equireplicate*
with replication number `e` (every symbol occurs exactly `e` times). Such a
design may satisfy

- **(RR)** any two distinct rows share exactly `lambda_rr` symbols,
- **(CC)** any two distinct columns share exactly `lambda_cc` symbols,
- **(RC)** any row and any column share exactly `lambda_rc` symbols (adjusted orthogonality).

A `(v, e, -, lambda_cc, lambda_rc : r x c)` **transposed sesqui array** is a
row-column design satisfying (CC) and (RC). It is **proper** if (RR) is
expressly forbidden to hold, i.e. the row-pair intersection size is not constant.

## New verified configurations

Explicit proper transposed sesqui arrays for three parameter sets whose
existence was previously undecided:

| (v, r, c) | e | lambda_cc | lambda_rc | row-pair intersection sizes | file |
|---|---|---|---|---|---|
| (20, 15, 16) | 12 | 11 | 12 | {12, 16} | `designs/array_20_15_16.txt` |
| (28, 21, 8)  | 6  | 15 | 6  | {0,1,2,3,4,5,6} | `designs/array_28_21_8.txt` |
| (30, 24, 25) | 20 | 19 | 20 | {20, 25} | `designs/array_30_24_25.txt` |

In each case the row-pair intersection size takes at least two distinct values,
so property (RR) fails and the array is proper.

## Comparison with the live prior art

Live source: *Enumeration of Row-Column Designs*, arXiv:2406.16444v1
(retrieved 2026-12-16 UTC), Table 2, "Existence of proper transposed sesqui
arrays for admissible parameter sets with 15 <= v <= 32". In that table the
entries

| (v, r, c) | Table 2 entry | this work |
|---|---|---|
| (20, 15, 16) | `?` | array exists |
| (28, 21, 8)  | `?` | array exists |
| (30, 24, 25) | `?` | array exists |

are marked `?`, i.e. existence undecided: no example of any kind was known for
them, and no non-existence proof.

The other `?` entries of that table -- (18,9,10), (22,11,12), (24,9,16),
(24,15,16), (26,13,14), (30,10,21), (30,15,16), (30,20,21) -- remain open and
are not addressed here.

## Verification

```
python3 verify_proper_transposed_sesqui_arrays.py
```

Zero dependencies (Python 3 standard library only). The script re-checks, from
the raw array files and from the definition alone, that each array is binary,
equireplicate with the stated `e`, satisfies (CC) with the stated `lambda_cc`,
satisfies (RC) with the stated `lambda_rc`, and fails (RR). It additionally runs
fail-closed mutation tests (cell swaps, cell retagging, row deletion, row
reversal), all of which must be rejected, plus a properness control. It prints
`[VERIFY PASS]` and exits 0 only if every check passes.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T09:06:15Z`
- **Strongest Prior Published Record Checked:** G. Jager, K. Markstrom, D. Shcherbak, and L.-D. Ohman, Enumeration of Row-Column Designs, arXiv:2406.16444v1 (2024), https://arxiv.org/abs/2406.16444 (published as Enumeration and Construction of Row-Column Designs, J. Combin. Des. 33(9) (2025), 357-372, https://doi.org/10.1002/jcd.21991), Table 2: all three parameter sets (20,15,16), (28,21,8), and (30,24,25) are marked '?' (existence of proper transposed sesqui array undecided; no example, triple array, construction, or non-existence proof known).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2406.16444
  - https://arxiv.org/html/2406.16444v1
  - https://doi.org/10.1002/jcd.21991
  - https://www.diva-portal.org/smash/record.jsf?pid=diva2:1978163
  - https://arxiv.org/abs/1706.02930
  - https://arxiv.org/abs/2607.20275
  - https://github.com/Carptopus/MathExplore-Notes/tree/master/research/proper-sesqui-all-powers
  - https://raw.githubusercontent.com/Carptopus/MathExplore-Notes/master/research/proper-sesqui-all-powers/README.md
<!-- VERIFYHASH_PRIOR_ART_END -->
