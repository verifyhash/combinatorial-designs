# Equilateral-triangle-free point sets in hexagonal sections of the triangular lattice: a(10) >= 67, a(11) >= 75, a(14) >= 100, a(16) >= 120 (OEIS A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25241052.svg)](https://doi.org/10.5281/zenodo.25241052)

## Problem

In cube coordinates, the hexagonal section of side `n` of the triangular (hexagonal) lattice is

```
H(n) = { (a,b,c) in Z^3 : a + b + c = 0, max(|a|,|b|,|c|) <= n },   |H(n)| = 3n^2 + 3n + 1
```

(`|H(n)| = A003215(n)`; the hexagon has `n+1` lattice points along each edge).

`a(n)` (OEIS **A350547**) is the maximum size of a subset `S` of `H(n)` that contains no three
points forming an equilateral triangle. **All** equilateral triangles count, including those
tilted with respect to the lattice axes: three distinct points `p,q,r` are forbidden iff their
three pairwise squared distances are equal, equivalently iff `r = p + R(q - p)` where
`R(a,b,c) = (-c,-a,-b)` is the rotation by 60 degrees of the Eisenstein lattice.

## New results

| n | \|H(n)\| | prior published best | this dataset | gain |
|---|---|---|---|---|
| 10 | 331 | a(10) >= 66 | **a(10) >= 67** | +1 |
| 11 | 397 | a(11) >= 74 | **a(11) >= 75** | +1 |
| 14 | 631 | a(14) >= 98 | **a(14) >= 100** | +2 |
| 16 | 817 | a(16) >= 116 | **a(16) >= 120** | +4 |

Certificates: `sets/hex_n10_67.txt`, `sets/hex_n11_75.txt`, `sets/hex_n14_100.txt`,
`sets/hex_n16_120.txt`. Each file lists one cube coordinate `a b c` per line after a
`# n=<n> size=<k>` header.

## Live prior art (retrieved 2026-12-15)

* OEIS **A350547** — <https://oeis.org/A350547> — exact terms `a(0..6) = 1, 4, 9, 15, 22, 28, 36`
  and the published lower bounds `a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60` (keywords `nonn,hard,more`).
* Z. DeStefano, *A350547* — <https://mathmasterzach.pages.dev/Math/A350547.html> — published lower
  bounds `a(10) >= 66`, `a(11) >= 74`, `a(12) >= 82`, `a(13) >= 94`, and `98, 106, 116, 126, 132,
  136, 142` for `a(14)` to `a(20)`.
* Earlier VerifyHash datasets for this sequence:
  `a(12) >= 85`, `a(15) >= 112`, `a(18) >= 140`, `a(20) >= 158`
  (<https://doi.org/10.5281/zenodo.PENDING>); `a(17) >= 128` (<https://doi.org/10.5281/zenodo.PENDING>);
  `a(19) >= 148` (<https://doi.org/10.5281/zenodo.PENDING>).

The four values in this dataset strictly exceed every bound listed above for those `n`.
The published exact values `a(6) = 36` and the published bound `a(7) >= 44` are reproduced
as consistency checks but are not claimed as new.

## Verification

```
python3 -I verify_a350547.py
```

Exits 0 and prints `[VERIFY PASS]` only if, for every certificate, all listed points are
distinct members of `H(n)`, the count matches the declared size, no three listed points are
equilateral (exhaustive exact integer test over all ordered pairs via the 60-degree rotation
map, cross-checked by an all-triples equal-squared-distance scan), and every value strictly
beats the prior published bound. Two fail-closed mutation tests confirm that the detector
rejects both an axis-aligned unit equilateral triangle and a tilted one.

## License

MIT (see `LICENSE`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T13:42:26Z`
- **Strongest Prior Published Record Checked:** Z. DeStefano, Notes on A350547 (https://mathmasterzach.pages.dev/Math/A350547.html): a(10) >= 66, a(11) >= 74, a(14) >= 98, a(16) >= 116 (also a(12) >= 82, a(13) >= 94, a(15) >= 106, a(17) >= 126, a(18) >= 132, a(19) >= 136, a(20) >= 142). OEIS A350547 (https://oeis.org/A350547) lists exact a(0..6) = 1,4,9,15,22,28,36 and a(7) >= 44, a(8) >= 52, a(9) >= 60. Zenodo records cover only disjoint n: D. Liu (https://doi.org/10.5281/zenodo.25098600) gives a(9) >= 61; earlier VerifyHash datasets (https://doi.org/10.5281/zenodo.25239245, https://doi.org/10.5281/zenodo.25239266, https://doi.org/10.5281/zenodo.25239278) cover n = 12, 15, 17, 18, 19, 20.
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/search?q=id:A350547&fmt=text
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://oeis.org/A008893
  - https://oeis.org/A240114
  - https://doi.org/10.5281/zenodo.25098600
  - https://doi.org/10.5281/zenodo.25239245
  - https://doi.org/10.5281/zenodo.25239266
<!-- VERIFYHASH_PRIOR_ART_END -->
