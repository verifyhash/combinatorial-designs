# Kings on the 23 x 23 torus attacking at most four others: a(23) = 317

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234735.svg)](https://doi.org/10.5281/zenodo.25234735)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Result.** An explicit board for a size beyond the last listed term.

| n | OEIS A101201 | board here | floor(3n^2/5) | conclusion | file |
|---|---|---|---|---|---|
| 23 | not listed | 317 | 317 | a(23) = 317 | `sets/n23_k317.txt` |

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T04:33:48Z. Its listed values end at a(13) = 100.

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**. It is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. The equality rests on that bound; the board alone
proves a(23) >= 317.

## Files

- `sets/n23_k317.txt`: the board, `K` = king, `.` = empty.
- `verify_torus_kings.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings.py

It checks the count and the rule for every king, compares the count with floor(3n^2/5), confirms that
damaged copies are rejected, and confirms that no king can be added to the board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:14:56Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (rev #39, Dec 11 2026, https://oeis.org/A101201) lists exact values only through a(13) = 100 (a(12) = 86 corrected Nov 26 2026 and a(13) = 100 added Dec 11 2026 by Joel Cruz Cabrera) together with a(n) <= floor(3n^2/5) for n >= 3 and equality a(5k) = 15k^2 when 5 | n (from the Lean 4 density bound delta(4) = 3/5 in https://github.com/joelcanary/lattice-density-lean / PALOMAR-2026-11-26-000025); no value or construction for a(23) (prime, 5 does not divide 23) is listed or published.
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/A101201/b101201.txt
  - https://oeis.org/history?seq=A101201
  - https://oeis.org/A400317
  - https://oeis.org/A103139
  - https://github.com/joelcanary/lattice-density-lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
  - https://data.palomar-registry.org/entries/PALOMAR-2026-11-26-000025-v1.json
<!-- VERIFYHASH_PRIOR_ART_END -->
