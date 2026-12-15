# Kings on the n x n torus attacking at most four others: a(24) = 345, a(26) = 405, a(32) = 614, a(36) = 777 and a(19) >= 215

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234604.svg)](https://doi.org/10.5281/zenodo.25234604)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Result.** Explicit boards for five sizes beyond the last listed term.

| n | OEIS A101201 | board here | floor(3n^2/5) | conclusion | file |
|---|---|---|---|---|---|
| 19 | not listed | 215 | 216 | 215 <= a(19) <= 216 | `sets/n19_k215.txt` |
| 24 | not listed | 345 | 345 | a(24) = 345 | `sets/n24_k345.txt` |
| 26 | not listed | 405 | 405 | a(26) = 405 | `sets/n26_k405.txt` |
| 32 | not listed | 614 | 614 | a(32) = 614 | `sets/n32_k614.txt` |
| 36 | not listed | 777 | 777 | a(36) = 777 | `sets/n36_k777.txt` |

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T04:08:10Z. Its listed values end at a(13) = 100.

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**. It is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. The four equalities rest on that bound; the boards
alone prove only a(n) >= k. For n = 19 the board is one below the bound, and whether a(19) is 215 or 216
is not decided here.

None of the boards is a tiling by a smaller torus board in both directions: two copies each way of the
best boards for n = 13, 16 and 18 (100, 153 and 194 kings) would give only 400, 612 and 776 kings for
n = 26, 32 and 36. Every board is unchanged by a reflection in a column axis; those for n = 26, 32 and 36
are also unchanged by a reflection in a row axis.

## Files

- `sets/n<n>_k<k>.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings.py

It checks the count and the rule for every king, compares the count with floor(3n^2/5), confirms that
damaged copies are rejected, and confirms that no king can be added to any board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:10:34Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (rev #39, Dec 11 2026, https://oeis.org/A101201) lists exact terms only through a(13) = 100 (a(12) = 86 and a(13) = 100 by Joel Cruz Cabrera) together with a(n) <= floor(3n^2/5) for n >= 3 and equality a(5k) = 15k^2 when 5 | n, backed by Joel Cruz Cabrera's Lean 4 proof of delta(4) = 3/5 (https://github.com/joelcanary/lattice-density-lean; https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025). No published exact values or matching toroidal lower bounds exist for n = 19, 24, 26, 32, or 36 (2x2 tilings of smaller boards yield at most 344, 400, 612, and 776 for n = 24, 26, 32, 36 respectively).
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/A101201/b101201.txt
  - https://github.com/joelcanary/lattice-density-lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
  - https://data.palomar-registry.org/entries/PALOMAR-2026-11-26-000025-v1.json
  - https://oeis.org/A400317
  - https://oeis.org/A103139
  - https://arxiv.org/abs/math/0608140
<!-- VERIFYHASH_PRIOR_ART_END -->
