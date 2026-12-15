# Equilateral-triangle-free point sets in hexagonal sections of the triangular lattice: a(12) >= 85, a(15) >= 112, a(18) >= 140, a(20) >= 158 (OEIS A350547)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25239245.svg)](https://doi.org/10.5281/zenodo.25239245)

## Problem

Let the hexagonal section of side `n` of the triangular (hexagonal) lattice be, in cube
coordinates,

```
H(n) = { (a,b,c) in Z^3 : a + b + c = 0, max(|a|,|b|,|c|) <= n },      |H(n)| = 3n^2 + 3n + 1
```

(`|H(n)| = A003215(n)`; the hexagon has `n+1` lattice points along each edge).

`a(n)` (OEIS **A350547**) is the maximum size of a subset `S` of `H(n)` containing no three
points that form an equilateral triangle. **All** equilateral triangles count, including
those tilted with respect to the lattice axes: three distinct points `p,q,r` are forbidden
iff their three pairwise squared distances are equal, equivalently iff `r = p + R(q - p)`
for `R` the rotation by 60 degrees, `R(a,b,c) = (-c,-a,-b)`.

## New results

Four explicit equilateral-triangle-free configurations, both verified exactly by brute force
over all triples:

| n | points in H(n) | prior published lower bound | this dataset | gain |
|---|---|---|---|---|
| 12 | 469 | a(12) >= 82 | **a(12) >= 85** | +3 |
| 15 | 721 | a(15) >= 106 | **a(15) >= 112** | +6 |
| 18 | 1027 | a(18) >= 132 | **a(18) >= 140** | +8 |
| 20 | 1261 | a(20) >= 142 | **a(20) >= 158** | +16 |

All four configurations are invariant under a reflection of the hexagon.

## Prior art (retrieved 2026-12-15)

* OEIS A350547, <https://oeis.org/A350547> — exact terms `a(0..6) = 1, 4, 9, 15, 22, 28, 36`;
  the entry records lower bounds only for `a(7) >= 44`, `a(8) >= 52`, `a(9) >= 60`
  (keywords `nonn,hard,more`; no terms beyond `n = 6` in the b-file).
* Z. DeStefano, "A350547", <https://mathmasterzach.pages.dev/Math/A350547.html> — the
  strongest previously published lower bounds: `a(7..13) >= 44, 52, 60, 66, 74, 82, 94`
  and `a(14..20) >= 98, 106, 116, 126, 132, 136, 142`.

The four values in this dataset strictly exceed the best previously published lower
bounds `82`, `106`, `132` and `142` respectively. No exact value of `a(n)` for `n >= 7` is
claimed here; the upper-bound side of the problem remains open.

## Contents

```
sets/hex_n12_85.txt    85 points of H(12),  one "a b c" cube coordinate per line
sets/hex_n15_112.txt  112 points of H(15)
sets/hex_n18_140.txt  140 points of H(18)
sets/hex_n20_158.txt  158 points of H(20)
verify_a350547.py     zero-dependency exact verifier
```

## Verification

```
python3 -I verify_a350547.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for each file: every point lies in `H(n)`, the
points are distinct, the count matches the claim, and **no** triple among all
`C(|S|,3)` triples is equilateral (98770, 227920, 447580 and 644956 triples respectively). The script checks the
metric and the rotation criterion independently and aborts if they ever disagree, runs
self-tests that the criteria fire on genuine equilateral triangles (axis-aligned and
tilted) and not on non-equilateral triples, and runs fail-closed mutation tests (planted
triangle, out-of-hexagon point, wrong claimed size must all be rejected).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T13:00:50Z`
- **Strongest Prior Published Record Checked:** OEIS A350547 (https://oeis.org/A350547) gives exact a(0..6) = 1,4,9,15,22,28,36 and lower bounds a(7)>=44, a(8)>=52, a(9)>=60; Devin Liu (2026-12-11, https://zenodo.org/records/25098600) gives a(9)>=61; Z. DeStefano (https://mathmasterzach.pages.dev/Math/A350547.html) gives the strongest live published lower bounds for n=10..20: a(10)>=66, a(11)>=74, a(12)>=82, a(13)>=94, a(14)>=98, a(15)>=106, a(16)>=116, a(17)>=126, a(18)>=132, a(19)>=136, a(20)>=142.
- **Live External Sources Checked:**
  - https://oeis.org/A350547
  - https://oeis.org/search?q=id:A350547&fmt=text
  - https://oeis.org/A350547/b350547.txt
  - https://mathmasterzach.pages.dev/Math/A350547.html
  - https://zenodo.org/records/25098600
  - https://oeis.org/A240114
  - https://oeis.org/A008893
  - https://arxiv.org/abs/2405.12321
<!-- VERIFYHASH_PRIOR_ART_END -->
