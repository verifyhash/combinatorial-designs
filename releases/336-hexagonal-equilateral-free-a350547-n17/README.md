# A350547: a(17) >= 128 — equilateral-triangle-free point set in the hexagonal section of side 17

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25239266.svg)](https://doi.org/10.5281/zenodo.25239266)

## Problem

Let the *hexagonal section of side n* of the triangular (hexagonal) lattice be the set of
lattice points with cube coordinates `(a,b,c)`, `a+b+c = 0`, `max(|a|,|b|,|c|) <= n`.
It contains `3n^2 + 3n + 1` points (`A003215(n)`).

`A350547(n)` is the maximum number of these points that can be selected so that **no three
selected points are the vertices of an equilateral triangle** — of any size and any
orientation, including triangles whose edges are not parallel to the lattice axes.

## New result

| n  | prior published best | this dataset |
|----|----------------------|--------------|
| 17 | a(17) >= 126         | **a(17) >= 128** |

`sets/sol_n17.txt` lists 128 cube-coordinate points of the hexagonal section of side 17
containing no equilateral triangle. The configuration is invariant under the reflection
`(a,b,c) -> (a,c,b)`.

## Prior art (retrieved 2026-12-15)

* OEIS A350547 — <https://oeis.org/A350547> — exact terms `a(0..6) = 1, 4, 9, 15, 22, 28, 36`;
  published lower bounds `a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60`. Keywords `nonn,hard,more`.
* Z. DeStefano, "A350547: Equilateral Triangle-Free Hexagon Lattices" —
  <https://mathmasterzach.pages.dev/Math/A350547.html> — lower bounds
  `a(7..13) >= 44, 52, 60, 66, 74, 82, 94` and `a(14..20) >= 98, 106, 116, 126, 132, 136, 142`.
  This gives `a(17) >= 126`, the prior best for n = 17.
* Earlier VerifyHash dataset for the same sequence (n = 12, 15, 18, 20):
  `hexagonal-equilateral-free-a350547-n12-n15-n18-n20`,
  <https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n12-n15-n18-n20>,
  DOI <https://doi.org/10.5281/zenodo.PENDING> — `a(12) >= 85`, `a(15) >= 112`,
  `a(18) >= 140`, `a(20) >= 158`. By monotonicity (`a(n) >= a(n-1)`, since the hexagon of
  side n-1 is contained in that of side n) this implies `a(17) >= 112`, which is weaker
  than the 126 above; the value 128 reported here is therefore a strict improvement over
  every bound known for n = 17.

A targeted search of 2024–2026 preprints, repositories and datasets found no other published
bound for n = 17.

## Verification

```
python3 -I verify_a350547.py
```

The verifier checks that every listed point lies in the hexagonal section of side 17, that
the points are distinct, that the stated size matches, and that **no** ordered pair of
selected points together with either of its two 60-degree rotation images yields a third
selected point — which covers every equilateral triangle in the lattice. It also runs four
fail-closed mutation tests (planted triangle, out-of-range point, inflated size, and an
independent O(V^2) triangle counter). It prints `[VERIFY PASS]` and exits 0 only when all
checks succeed.

## License

MIT, Copyright (c) 2026 VerifyHash.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T13:01:16Z`
- **Strongest Prior Published Record Checked:** a(17) >= 126 by Zachary DeStefano, 'A350547: Equilateral Triangle-Free Hexagon Lattices', https://mathmasterzach.pages.dev/Math/A350547.html (OEIS https://oeis.org/A350547 lists exact values a(0..6) = 1, 4, 9, 15, 22, 28, 36 and bounds a(7..9) >= 44, 52, 60; Devin Liu, 2026-12-11, https://zenodo.org/records/25098600 improves only a(9) >= 61).
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/A350547/b350547.txt
  - https://oeis.org/history?seq=A350547
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://zenodo.org/records/25098600
  - https://arxiv.org/ (API query for A350547 and equilateral triangle-free hexagonal grids)
  - https://github.com/ (API search for A350547 and verifyhash repositories)
<!-- VERIFYHASH_PRIOR_ART_END -->
