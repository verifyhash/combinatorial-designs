# Equilateral-triangle-free point sets in hexagonal sections of the triangular lattice, side lengths n = 44 to 50 (OEIS A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25243209.svg)](https://doi.org/10.5281/zenodo.25243209)

## Problem

Identify lattice points of the triangular (hexagonal) lattice with Eisenstein integers
`z = x + y*w`, where `w = exp(2*pi*i/3)` satisfies `w^2 + w + 1 = 0` and `x, y` are integers.

The **hexagonal section of side length `n`** is

```
H_n = { (x, y) in Z^2 : |x| <= n, |y| <= n, |x - y| <= n },    |H_n| = 3n^2 + 3n + 1.
```

Three distinct points `z1, z2, z3` form an **equilateral triangle** exactly when

```
z1 + w*z2 + w^2*z3 = 0      (equivalently, all three squared side lengths are equal),
```

where the squared length of `x + y*w` is the integer `x^2 - x*y + y^2`. All equilateral
triangles count, in every orientation, not only those aligned with the lattice axes.

`a(n)` (OEIS [A350547](https://oeis.org/A350547)) is the maximum size of a subset of `H_n`
containing no equilateral triangle.

## New verified lower bounds

Each configuration below is supplied explicitly in `sets/` and is verified exactly.

| n | \|H_n\| = 3n²+3n+1 | previous best lower bound | **new lower bound** |
|---|---|---|---|
| 44 | 5941 | 352 | **368** |
| 45 | 6211 | 375 | **384** |
| 46 | 6487 | 375 | **402** |
| 47 | 6769 | 375 | **406** |
| 48 | 7057 | 375 | **414** |
| 49 | 7351 | 425 | **426** |
| 50 | 7651 | 425 | **440** |

## Prior art

* OEIS [A350547](https://oeis.org/A350547) gives exact terms only for `n = 0..6`
  (`1, 4, 9, 15, 22, 28, 36`) together with the lower bounds
  `a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60`.
* The companion table <https://mathmasterzach.pages.dev/Math/A350547.html> extends the
  published lower bounds only to `a(20) >= 142`.
* For `n = 44` the strongest previously available bound was monotonicity from
  `a(40) >= 352`, from the earlier dataset
  <https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n23-n40>.
* For `n = 45..50` the strongest previously available bounds were `a(45) >= 375` and
  `a(49) >= 425` (and monotonicity from them), from the earlier dataset
  <https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n31-n41-n45-n49>.

No published value, bound, or dataset for `n = 44, 46, 47, 48, 50` existed other than
monotonicity from the above.

## Data format

`sets/hex_n<N>.txt` — one point per line as `x y` (coordinates with respect to the basis
`{1, w}`), preceded by comment lines recording the region definition, `n`, and the set size.

## Verification

```
python3 verify_hexagonal_equilateral_free.py
```

The verifier re-reads every file in `sets/`, checks that each point lies in `H_n`, checks
that the points are distinct, and proves admissibility exhaustively: for every unordered
pair of selected points it computes the two exact third vertices that would complete an
equilateral triangle and confirms neither is selected. For `n = 44` it additionally sweeps
all `C(368, 3)` triples and confirms that no triple has three equal exact squared side
lengths. Three fail-closed mutation tests (a point moved outside the region, an injected
equilateral triangle, a size mismatch) confirm the checks reject invalid input. It prints
`[VERIFY PASS]` and exits 0 only when every check passes.

## License

MIT — Copyright (c) 2026 VerifyHash. Contact: hello@verifyhash.com

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:46:27Z`
- **Strongest Prior Published Record Checked:** OEIS A350547 (https://oeis.org/A350547) gives exact values only for n=0..6 (up to a(6)=36) and lower bounds a(7)>=44, a(8)>=52, a(9)>=60; Zachary DeStefano's companion table (https://mathmasterzach.pages.dev/Math/A350547.html) stops at a(20)>=142. The strongest live published prior records for n>=40 are VerifyHash combinatorial-designs v1.71.0 (https://zenodo.org/records/25242398 / https://github.com/verifyhash/combinatorial-designs/tree/main/releases/341-hexagonal-equilateral-free-a350547-n31-n41-n45-n49), establishing a(41)>=335, a(45)>=375, and a(49)>=425 (with monotonicity giving 335 for n=44, 375 for n=46..48, and 425 for n=50; the README also conservatively cites a(40)>=352 from a pending/unlinked n23-n40 dataset).
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/search?q=id:A350547&fmt=text
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://zenodo.org/records/25242398
  - https://github.com/verifyhash/combinatorial-designs/tree/main/releases/341-hexagonal-equilateral-free-a350547-n31-n41-n45-n49
  - https://oeis.org/A240114
  - https://oeis.org/A008893
  - https://arxiv.org/abs/2611.20408
<!-- VERIFYHASH_PRIOR_ART_END -->
