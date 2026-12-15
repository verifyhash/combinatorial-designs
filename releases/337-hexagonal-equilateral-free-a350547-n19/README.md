# Equilateral-triangle-free point sets in a side-19 hexagonal section of the triangular lattice (A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25239278.svg)](https://doi.org/10.5281/zenodo.25239278)

## Problem

A hexagonal section of side `n` of the triangular (hexagonal) lattice is the set
of lattice points with cube coordinates `(a,b,c)`, `a+b+c=0`, `max(|a|,|b|,|c|) <= n`.
It contains `3n^2+3n+1` points (A003215). `a(n)` (OEIS
[A350547](https://oeis.org/A350547)) is the maximum size of a subset containing
no three points that form an equilateral triangle, in **any** orientation.

## New result

A verified configuration of **148** points inside the side-19 hexagonal section
with no three points forming an equilateral triangle, hence

```
a(19) >= 148
```

| n  | prior published lower bound | this dataset |
|----|-----------------------------|--------------|
| 19 | 136                         | **148**      |

Prior art: OEIS [A350547](https://oeis.org/A350547) (retrieved 2026-12-15,
"Last modified December 15 07:28 EST 2026") lists exact values only for
`n = 0..6` and published lower bounds `a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60`;
the author's companion table
<https://mathmasterzach.pages.dev/Math/A350547.html> lists `a(19) >= 136`.

Related earlier VerifyHash datasets for the same sequence:
`hexagonal-equilateral-free-a350547-n12-n15-n18-n20`
(`a(12) >= 85`, `a(15) >= 112`, `a(18) >= 140`, `a(20) >= 158`) and
`hexagonal-equilateral-free-a350547-n17` (`a(17) >= 128`),
DOI `10.5281/zenodo.PENDING`.

No upper bound is claimed here.

## Data

`sets/hex_n19_148.txt` — one point per line as cube coordinates `a b c`
(`a+b+c = 0`, `max(|a|,|b|,|c|) <= 19`); 148 lines after the header comment.

## Verification

```
python3 verify_a350547.py
```

Prints `[VERIFY PASS]` and exits 0 only if every point lies in the side-19
hexagon, the points are distinct and counted correctly, and an exhaustive check
over all ordered pairs (using the exact 60-degree lattice rotation) finds no
equilateral triangle. Fail-closed mutation tests are included.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T13:01:39Z`
- **Strongest Prior Published Record Checked:** a(19) >= 136 on Zachary DeStefano's companion table (https://mathmasterzach.pages.dev/Math/A350547.html); OEIS A350547 (https://oeis.org/A350547, rev #27, Jan 21, 2022) lists only exact values for n=0..6 and lower bounds through a(9) >= 60.
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/search?q=id:A350547&fmt=text
  - https://oeis.org/history?seq=A350547
  - https://oeis.org/search?q=A350547+-id:A350547&fmt=text
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://oeis.org/search?q=id:A240114&fmt=text
  - https://oeis.org/search?q=id:A008893&fmt=text
  - https://arxiv.org/abs/2405.12321
<!-- VERIFYHASH_PRIOR_ART_END -->
