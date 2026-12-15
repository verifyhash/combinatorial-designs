# Kings on the n x n torus attacking at most four others: a(16) = 153 and a(18) = 194

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234539.svg)](https://doi.org/10.5281/zenodo.25234539)

Let a(n) be the largest number of kings on an n x n torus such that each king attacks at most four
others (OEIS A101201).

**Result.** Explicit boards for four sizes beyond the last listed term.

| n | OEIS A101201 | board here | floor(3n^2/5) | conclusion | file |
|---|---|---|---|---|---|
| 14 | not listed | 116 | 117 | a(14) >= 116 | `sets/n14_k116.txt` |
| 16 | not listed | 153 | 153 | a(16) = 153 | `sets/n16_k153.txt` |
| 17 | not listed | 172 | 173 | a(17) >= 172 | `sets/n17_k172.txt` |
| 18 | not listed | 194 | 194 | a(18) = 194 | `sets/n18_k194.txt` |

Prior art: https://oeis.org/A101201, retrieved 2026-12-15T03:18:58Z. Its listed values end at a(13) = 100.

The upper bound a(n) <= floor(3n^2/5) for n >= 3 is **cited, not proved here**. It is stated in the OEIS
entry by Joel Cruz Cabrera, with a Lean 4 formalization of the density bound at
https://github.com/joelcanary/lattice-density-lean. The two equalities rest on that bound.
For n = 14 and n = 17 only lower bounds are claimed.

## Files

- `sets/n<n>_k<k>.txt`: the boards, `K` = king, `.` = empty.
- `verify_torus_kings.py`: the verifier (Python 3 standard library only).

## Verification

    python3 verify_torus_kings.py

It checks the count and the rule for every king, compares the count with floor(3n^2/5), confirms that
damaged copies are rejected, and confirms that no king can be added to any board.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:08:25Z`
- **Strongest Prior Published Record Checked:** OEIS A101201 (rev #39, Dec 11 2026, https://oeis.org/A101201) lists exact values only through a(13) = 100 (0, 2, 5, 9, 15, 21, 28, 37, 47, 60, 71, 86, 100), plus Joel Cruz Cabrera's upper bound a(n) <= floor(3n^2/5) for n >= 3 with exact equality a(5k) = 15k^2 when 5 | n (proved via delta(4) = 3/5 in Lean 4 at https://github.com/joelcanary/lattice-density-lean, Palomar PALOMAR-2026-11-26-000025). No published values or tighter toroidal bounds exist for n = 14, 16, 17, or 18 (trivial tilings of listed smaller tori give at most 112 for n=14, 148 for n=16, none for prime n=17, and 189 for n=18).
- **Live External Sources Checked:**
  - https://oeis.org/A101201
  - https://oeis.org/A101201/internal
  - https://oeis.org/A101201/b101201.txt
  - https://oeis.org/history?seq=A101201
  - https://oeis.org/draft/A101201
  - https://github.com/joelcanary/lattice-density-lean
  - https://raw.githubusercontent.com/joelcanary/lattice-density-lean/main/LatticeDensity/Four.lean
  - https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000025
<!-- VERIFYHASH_PRIOR_ART_END -->
