# Equilateral-triangle-free point sets in side-21 and side-22 hexagonal sections of the triangular lattice (A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242202.svg)](https://doi.org/10.5281/zenodo.25242202)

## Problem

A hexagonal section of side `n` of the triangular (hexagonal) lattice is the set
of lattice points with cube coordinates `(a,b,c)`, `a+b+c = 0`,
`max(|a|,|b|,|c|) <= n`. It contains `3n^2+3n+1` points (A003215). `a(n)` (OEIS
[A350547](https://oeis.org/A350547)) is the maximum size of a subset containing
no three points that form an equilateral triangle, in **any** orientation and of
**any** size.

## New result

Verified configurations of **167** points in the side-21 section and **175**
points in the side-22 section, no three points of either forming an equilateral
triangle, hence

```
a(21) >= 167
a(22) >= 175
```

| n  | strongest prior lower bound | this dataset |
|----|-----------------------------|--------------|
| 21 | 158 (monotonicity)          | **167**      |
| 22 | 158 (monotonicity)          | **175**      |

Prior art: OEIS [A350547](https://oeis.org/A350547) (retrieved 2026-12-15) lists
exact values only for `n = 0..6` and published lower bounds `a(7) >= 44`,
`a(8) >= 52`, `a(9) >= 60`. The author's companion table
<https://mathmasterzach.pages.dev/Math/A350547.html> stops at `a(20) >= 142`.
No published value or bound exists for `n >= 21`, so the strongest previously
available lower bound at `n = 21` and `n = 22` was monotonicity from the best
known `a(20) >= 158`, established in the earlier VerifyHash dataset
`hexagonal-equilateral-free-a350547-n12-n15-n18-n20`
(`a(12) >= 85`, `a(15) >= 112`, `a(18) >= 140`, `a(20) >= 158`), DOI
`10.5281/zenodo.PENDING`. Further earlier VerifyHash datasets for the same
sequence: `hexagonal-equilateral-free-a350547-n10-n11-n14-n16`
(`a(10) >= 67`, `a(11) >= 75`, `a(14) >= 100`, `a(16) >= 120`),
`hexagonal-equilateral-free-a350547-n17` (`a(17) >= 128`) and
`hexagonal-equilateral-free-a350547-n19` (`a(19) >= 148`), all DOI
`10.5281/zenodo.PENDING`.

No upper bound is claimed here.

## Data

- `sets/hex_n21_167.txt` — 167 points, cube coordinates `a b c` (one per line,
  `a+b+c = 0`, `max(|a|,|b|,|c|) <= 21`).
- `sets/hex_n22_175.txt` — 175 points, cube coordinates `a b c` (one per line,
  `a+b+c = 0`, `max(|a|,|b|,|c|) <= 22`).

## Verification

```
python3 verify_a350547_hex.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every file, all points lie in the
hexagonal section of the stated side, are pairwise distinct, match the stated
count, and no triple among them is equilateral — checked exhaustively over all
`C(k,3)` triples using exact integer squared distances
(`|p-q|^2 = (da^2+db^2+dc^2)/2` in cube coordinates). Fail-closed mutation tests
are included.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:16:23Z`
- **Strongest Prior Published Record Checked:** No published values or direct bounds exist for n >= 21. Live OEIS A350547 (https://oeis.org/A350547) lists exact values for n = 0..6 and bounds up to a(9) >= 60; Devin Liu (2026-12-11, https://zenodo.org/records/25098600) gives a(9) >= 61; Zachary DeStefano's companion table (https://mathmasterzach.pages.dev/Math/A350547.html) stops at a(20) >= 142; and the strongest prior published bound is monotonicity from VerifyHash's a(20) >= 158 (2026-12-15, https://zenodo.org/records/25239245, DOI 10.5281/zenodo.25239245), giving a(21), a(22) >= 158, strictly beaten by a(21) >= 167 and a(22) >= 175.
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/history?seq=A350547
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://zenodo.org/records/25239245
  - https://zenodo.org/records/25239266
  - https://zenodo.org/records/25239278
  - https://zenodo.org/records/25098600
  - https://oeis.org/A240114
<!-- VERIFYHASH_PRIOR_ART_END -->
