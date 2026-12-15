# Equilateral-triangle-free point sets in hexagonal sections of the triangular lattice of sides 31, 41, 45 and 49 (OEIS A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242398.svg)](https://doi.org/10.5281/zenodo.25242398)

## Problem

Let the hexagonal section of side `n` of the triangular (hexagonal) lattice be

```
H(n) = { (x,y,z) in Z^3 : x + y + z = 0, max(|x|,|y|,|z|) <= n },
```

the set of `A003215(n) = 3n^2 + 3n + 1` lattice points of a regular hexagon with
`n+1` points along each edge. `a(n)` ([OEIS A350547](https://oeis.org/A350547)) is
the maximum size of a subset of `H(n)` containing no three points that are the
vertices of an equilateral triangle. **All** equilateral triangles count, of every
size and every orientation (not only the lattice-axis-aligned ones).

In cube coordinates, three distinct points `p, q, r` form an equilateral triangle
exactly when `r = p + R(q - p)` for `R` a rotation by `+60` or `-60` degrees,
i.e. `R(v) = (-v_z, -v_x, -v_y)` or `R(v) = (-v_y, -v_z, -v_x)`.

## New verified lower bounds

| n | previously best known lower bound | this dataset | file |
|---|---|---|---|
| 31 | 175 | **201** | `sets/hex_n31_201.txt` |
| 41 | 175 | **335** | `sets/hex_n41_335.txt` |
| 45 | 175 | **375** | `sets/hex_n45_375.txt` |
| 49 | 175 | **425** | `sets/hex_n49_425.txt` |

By monotonicity (`H(n) ⊂ H(n+1)`) these also give `a(n) >= 201` for all `n >= 31`,
`a(n) >= 335` for all `n >= 41`, `a(n) >= 375` for all `n >= 45` and
`a(n) >= 425` for all `n >= 49`.

Each file lists the points in cube coordinates `x y z` (one point per line,
`x + y + z = 0`), with a header line `# n=<side> size=<number of points>`.

## Prior art

[OEIS A350547](https://oeis.org/A350547) (retrieved 2026-12-15) lists exact values
only for `n = 0..6` (`1, 4, 9, 15, 22, 28, 36`) together with the lower bounds
`a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60`. The sequence author's companion table,
<https://mathmasterzach.pages.dev/Math/A350547.html>, extends the lower bounds to
`a(20) >= 142` and stops there. No published value or bound exists for `n >= 21`;
the strongest previously available lower bound for every `n >= 23` is therefore
monotonicity from the best known `a(22) >= 175`, from the earlier VerifyHash dataset
<https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n21-n22>
(which in turn builds on
<https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n10-n11-n14-n16>,
<https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n12-n15-n18-n20>,
<https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n17> and
<https://github.com/verifyhash/hexagonal-equilateral-free-a350547-n19>).

## An accompanying multiplicative theorem

Identify the lattice with the Eisenstein integers `Z[w]`, `w^2 + w + 1 = 0`;
three distinct points are the vertices of an equilateral triangle iff, in some
order, `p + w q + w^2 r = 0`.

**Theorem.** Let `L` in `Z[w]` have norm `q`, a prime with `q = 1 mod 3`, so that
`Z[w]/(L) = F_q` with `w` mapping to a root `t` of `t^2 + t + 1 = 0 mod q`. Let
`R ⊆ F_q` be a set of residues such that the only solutions of
`x + t y + t^2 z = 0 mod q` with `x, y, z in R` are the diagonal ones `x = y = z`,
and let `C` be a set of representatives, one for each residue in `R`. If `S` is
equilateral-triangle-free, then so is

```
T = union over c in C of (L*S + c),      |T| = |R| * |S|.
```

*Proof.* For `p = L s_1 + c_1`, `q' = L s_2 + c_2`, `r = L s_3 + c_3`,
`p + w q' + w^2 r = L (s_1 + w s_2 + w^2 s_3) + (c_1 + w c_2 + w^2 c_3)`. If the
`c_i` are not all equal, then `c_1 + w c_2 + w^2 c_3` reduces mod `L` to a nonzero
element of `F_q` by the hypothesis on `R`, so the sum cannot vanish. If the `c_i`
are all equal, the sum vanishes only when `s_1 + w s_2 + w^2 s_3 = 0`, i.e. when
`s_1, s_2, s_3` are an equilateral triple in `S` (degenerate triples excluded). ∎

Maximal admissible residue sets have `|R| = 3, 5, 6, 9, 10` for
`q = 7, 13, 19, 31, 37`, and the image `L*H(n) + C` lies inside `H(N)` with
`N / n -> |L| * cos(θ - 30°) / cos(30°)` for the rotation angle `θ = arg(L) mod 60°`.
For `q = 31` and `q = 37` this yields the asymptotic density gains `9 / 6.31 = 1.43`
and `10 / 6.90 = 1.45` per application.

## Verification

```
python3 verify_hex_equilateral_free.py
```

The verifier re-reads every file in `sets/`, checks that all points are distinct
cube coordinates summing to zero and lie inside the stated hexagon, and exhaustively
checks every ordered pair of points against both `±60°` rotations, so every
equilateral triangle of every size and orientation is tested. It then runs
fail-closed mutation tests per file (a genuine planted triangle, an out-of-hexagon
point, and a duplicate point must each be detected). It prints `[VERIFY PASS]` and
exits 0 only if all checks pass.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:24:01Z`
- **Strongest Prior Published Record Checked:** OEIS A350547 (https://oeis.org/A350547) lists exact values only for n = 0..6 (up to a(6) = 36) and lower bounds a(7) >= 44, a(8) >= 52, a(9) >= 60; Zachary DeStefano's companion table (https://mathmasterzach.pages.dev/Math/A350547.html) extends lower bounds up to a(20) >= 142 and stops there; Z. Polansky's 2019 thesis (https://www.sas.rochester.edu/mth/undergraduate/honorspaperspdfs/zachpolansky19.pdf, cited on OEIS A240114) constructs 12^2 = 144 equilateral-free points in P_49 (subset of H(49)). No published value or bound exists for A350547 at n >= 21 (the README also conservatively cites VerifyHash's own pending a(22) >= 175 dataset, which gives 175 by monotonicity).
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://oeis.org/A240114
  - https://oeis.org/A008893
  - https://www.sas.rochester.edu/mth/undergraduate/honorspaperspdfs/zachpolansky19.pdf
  - https://arxiv.org/abs/2611.13535
  - https://github.com/verifyhash
<!-- VERIFYHASH_PRIOR_ART_END -->
