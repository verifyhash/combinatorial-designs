# Kings on the n x n torus attacking at most four others: a(21) = 264 and a(22) = 290

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234570.svg)](https://doi.org/10.5281/zenodo.25234570)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Result.** Explicit boards for two sizes beyond the last listed term.

| n | OEIS A101201 | board here | floor(3n^2/5) | conclusion | file |
|---|---|---|---|---|---|
| 21 | not listed | 264 | 264 | a(21) = 264 | `sets/n21_k264.txt` |
| 22 | not listed | 290 | 290 | a(22) = 290 | `sets/n22_k290.txt` |

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T03:55:04Z. Its listed values end at a(13) = 100.

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**. It is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. Both equalities rest on that bound; the boards alone
prove a(21) >= 264 and a(22) >= 290.

Both boards are unchanged by a half-turn of the torus.

## Files

- `sets/n<n>_k<k>.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings.py

It checks the count and the rule for every king, compares the count with floor(3n^2/5), confirms that
damaged copies are rejected, and confirms that no king can be added to either board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:09:11Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (https://oeis.org/A101201, updated 2026-12-11; b-file https://oeis.org/A101201/b101201.txt; no pending drafts at https://oeis.org/draft/A101201) lists exact terms only through a(13) = 100 (0, 2, 5, 9, 15, 21, 28, 37, 47, 60, 71, 86, 100), together with the density upper bound a(n) <= floor(3n^2/5) for n >= 3 and equality a(5k) = 15k^2 when 5 | n proved in Lean 4 by Joel Cruz Cabrera (https://github.com/joelcanary/lattice-density-lean, PALOMAR-2026-11-26-000025). No published values or explicit constructions exist for n=21 or n=22 (neither divisible by 5).
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/search?q=id:A101201&fmt=text
  - https://oeis.org/A101201/b101201.txt
  - https://oeis.org/draft/A101201
  - https://oeis.org/A101201/a101201.txt
  - https://oeis.org/A400317
  - https://github.com/joelcanary/lattice-density-lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
<!-- VERIFYHASH_PRIOR_ART_END -->
