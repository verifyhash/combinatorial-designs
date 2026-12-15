# Longest induced cycle in the n x n torus grid graph: n = 15 and n = 16

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235715.svg)](https://doi.org/10.5281/zenodo.25235715)

## Problem

The *n x n torus grid graph* is the Cartesian product C_n [] C_n of two cycles:
vertices are the cells of an n x n grid and each cell (i,j) is adjacent to
(i+-1 mod n, j) and (i, j+-1 mod n). An **induced cycle** (chordless cycle) is a
vertex subset S whose induced subgraph is a single cycle. The quantity studied
is the maximum number of vertices of such a cycle (OEIS A357358).

## New verified configurations

| n  | this dataset (lower bound, verified witness) | OEIS A357358 (retrieved 2026-12-15) |
|----|----------------------------------------------|-------------------------------------|
| 15 | **135**                                      | not listed (open)                   |
| 16 | **144**                                      | not listed (open)                    |

The live sequence lists only a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88,
104, 126 (keywords `nonn,more`, offset 3), so a(15) is the first open term.
Both witnesses are explicit vertex sets in `graphs/`, given as n lines of n
characters (`X` = chosen, `.` = not chosen), and therefore establish

* a(15) >= 135
* a(16) >= 144

For orientation, the elementary edge count gives a(n) <= floor(2n^2/3), i.e.
a(15) <= 150 and a(16) <= 170; no upper bound is claimed here.

## Verification

```
python3 verify_torus_induced_cycle.py
```

prints `[VERIFY PASS]` and exits 0 only if, for each n in {15, 16}, the stored
grid satisfies all of: every chosen cell has exactly two chosen torus
neighbours (so the induced subgraph is 2-regular and thus a disjoint union of
chordless cycles), the chosen cells form exactly one connected component (so it
is a single induced cycle), and the number of chosen cells equals the claimed
length. The script additionally runs fail-closed mutation tests (a single cell
flip, an overstated length, and a 2-regular but disconnected configuration of
two disjoint 4-cycles), each of which must be rejected.

The verifier uses only the Python standard library.

## Live source

OEIS A357358, <https://oeis.org/A357358>, retrieved 2026-12-15.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:35:08Z`
- **Strongest Prior Published Record Checked:** Live OEIS A357358 (https://oeis.org/A357358, last revised 2022-12-14, retrieved 2026-12-15) lists only exact terms a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126 with no listed terms or lower bounds for n=15 or n=16. The strongest live implied prior-art lower bounds come from embedding the planar grid induced cycles of OEIS A357357 (https://oeis.org/A357357, a(14)=120, a(15)=140, Andrew Howroyd 2023) into C_n [] C_n via P_{n-1} [] P_{n-1} (one empty row and column), yielding A357358(15) >= 120 and A357358(16) >= 140; both are strictly beaten by the bundle's non-contractible torus cycles of lengths 135 and 144. Asymptotically, Beluhov (2023, https://arxiv.org/abs/2301.01152, Proposition 3) proves 2mn/3 + O(m+n) for P_m [] P_n without explicit finite-n torus bounds.
- **Live External Sources Checked:**
  - https://oeis.org/A357358
  - https://oeis.org/history?seq=A357358
  - https://oeis.org/A357358/b357358.txt
  - https://oeis.org/A357357
  - https://oeis.org/A357357/b357357.txt
  - https://oeis.org/A357359
  - https://oeis.org/A360915
  - https://oeis.org/A331968
<!-- VERIFYHASH_PRIOR_ART_END -->
