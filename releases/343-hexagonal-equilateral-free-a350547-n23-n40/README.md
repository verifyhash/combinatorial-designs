# Equilateral-triangle-free point sets in hexagonal sections of the triangular lattice: n = 23, 24, 26, 28, 30, 32, 34, 36, 38, 40

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242911.svg)](https://doi.org/10.5281/zenodo.25242911)

## Problem

Let `H(n)` be the hexagonal section of side `n` of the triangular (hexagonal) lattice:
it has `n+1` points along each edge and `A003215(n) = 3n^2 + 3n + 1` points in total.
`a(n)` (OEIS [A350547](https://oeis.org/A350547)) is the maximum number of points that
can be selected from `H(n)` so that **no three selected points are the vertices of an
equilateral triangle**. All equilateral triangles count, of every size and every
orientation (including those whose edges are not parallel to the lattice axes).

Lattice model used in the data files: a point `(a, b)` denotes the Eisenstein integer
`z = a + b·ω` with `ω = exp(2πi/3)`, `ω² = −ω − 1`. Rotation by 60° about the origin is
`R60(x, y) = (x − y, x)`, and
`H(n) = { (a,b) : max(|a|, |b|, |a−b|) ≤ n }`.
Three points `p, q, r` form an equilateral triangle iff `r = p + R60(q − p)` for some labelling.

## New verified lower bounds

| n | points in H(n) | prior best lower bound | **this dataset** |
|---|---|---|---|
| 23 | 1657 | 175 | **179** |
| 24 | 1801 | 175 | **189** |
| 26 | 2107 | 175 | **206** |
| 28 | 2437 | 175 | **228** |
| 30 | 2791 | 175 | **250** |
| 32 | 3169 | 201 | **264** |
| 34 | 3571 | 201 | **288** |
| 36 | 3997 | 201 | **312** |
| 38 | 4447 | 201 | **335** |
| 40 | 4921 | 201 | **352** |

Each configuration is given explicitly in `sets/hex_n<n>_<size>.txt` as one `a b` pair per line.

By monotonicity (`H(n) ⊆ H(n+1)`) these also give `a(25) ≥ 189`, `a(27) ≥ 206`,
`a(29) ≥ 228`, `a(31) ≥ 250`, `a(33) ≥ 264`, `a(35) ≥ 288`, `a(37) ≥ 312`, `a(39) ≥ 335`
and `a(n) ≥ 352` for all `n ≥ 40`.

## Prior art

* OEIS [A350547](https://oeis.org/A350547) (retrieved 2026-12-15) lists exact terms only for
  `n = 0..6` (`1, 4, 9, 15, 22, 28, 36`) and the lower bounds `a(7) ≥ 44`, `a(8) ≥ 52`,
  `a(9) ≥ 60`; the sequence carries keywords `nonn,hard,more`.
* The companion table <https://mathmasterzach.pages.dev/Math/A350547.html> stops at `a(20) ≥ 142`.
* For `n = 23..30` the strongest previously available lower bound was monotonicity from
  `a(22) ≥ 175`, from the earlier VerifyHash dataset
  <https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n21-n22>.
* For `n = 32..40` the strongest previously available lower bound was monotonicity from
  `a(31) ≥ 201`, from the earlier VerifyHash dataset
  <https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n31-n41-n45-n49>.

No published value or bound for `n` in `23..40` exceeding the figures in the
"prior best lower bound" column was found.

## Verification

```
python3 -I verify_a350547_n23_n40.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every file, the point count and
distinctness match the claimed size, every point lies inside `H(n)`, an exhaustive scan over
all ordered pairs finds no equilateral triangle, and the size strictly exceeds the prior
bound. The script also runs fail-closed mutation tests (axis-aligned and tilted triangle
detection, single-insertion maximality, region membership).

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:38:27Z`
- **Strongest Prior Published Record Checked:** Live OEIS A350547 (https://oeis.org/A350547) lists exact terms only for n = 0..6 and lower bounds up to a(9) >= 60; Devin Liu (https://zenodo.org/records/25098600) gives a(9) >= 61; Zachary DeStefano's companion table (https://mathmasterzach.pages.dev/Math/A350547.html) stops at a(20) >= 142; Polansky's 2019 thesis (https://www.sas.rochester.edu/mth/undergraduate/honorspaperspdfs/zachpolansky19.pdf) gives 144 points at scale 49. The strongest live prior bounds for n = 23..40 come from monotonicity via VerifyHash's published releases in verifyhash/combinatorial-designs: a(22) >= 175 (v1.69.0, https://github.com/verifyhash/combinatorial-designs/releases/tag/v1.69.0, https://zenodo.org/records/25242202) giving >= 175 for n = 23..30, and a(31) >= 201 (v1.71.0, https://github.com/verifyhash/combinatorial-designs/releases/tag/v1.71.0, https://zenodo.org/records/25242398; also a(41) >= 335, a(45) >= 375, a(49) >= 425) giving >= 201 for n = 32..40. All 10 new bounds (179, 189, 206, 228, 250, 264, 288, 312, 335, 352) strictly improve upon these.
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/history?seq=A350547
  - https://oeis.org/A240114
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://zenodo.org/records/25098600
  - https://zenodo.org/records/25242202
  - https://zenodo.org/records/25242398
  - https://github.com/verifyhash/combinatorial-designs/releases/tag/v1.69.0
<!-- VERIFYHASH_PRIOR_ART_END -->
