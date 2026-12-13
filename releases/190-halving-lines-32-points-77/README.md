# 32 points in the plane with 77 halving lines

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25168218.svg)](https://doi.org/10.5281/zenodo.25168218)

## Statement

A *halving line* of a set of 2n points in general position (no three collinear)
is a line through two of the points that leaves exactly n-1 of the remaining
points strictly on each side. Let h(2n) be the maximum number of halving lines
over all such sets (OEIS A076523 lists h(2n) for 2n <= 26).

This dataset contains an explicit set of **32 points with integer coordinates,
in general position, having 77 halving lines**. Hence

    h(32) >= 77.

## Comparison with prior art

| points | best published lower bound | this dataset | published upper bound |
|-------:|---------------------------:|-------------:|----------------------:|
| 32     | 74                         | **77**       | 79                    |

Sources read for the prior values (all retrieved 2026-12-13, UTC):

* OEIS A076523, https://oeis.org/A076523 (22:15:06Z): terms up to 26 points
  (last term 57); the entry states that the 28-point value is 63 or 64. It has
  no term for 32 points.
* "On <=k-edges, crossings, and halving lines of geometric drawings of K_n",
  arXiv:1102.5065, Table 2, read at https://ar5iv.labs.arxiv.org/html/1102.5065
  (22:16:47Z): 73 <= h(32) <= 79.
* "An Improvement of the Upper Bound for the Number of Halving Lines of Planar
  Sets", Symmetry 16(7):936 (2024), https://www.mdpi.com/2073-8994/16/7/936
  (22:18:10Z): states 73 <= h(32) <= 79 "improved to 74 <= h(32) <= 79" by
  "An improvement of the lower bound on the maximum number of halving lines in
  planar sets with 32 points", Electronic Notes in Discrete Mathematics 68
  (2018) 305-310.
* Axioms 14(1):62 (2025), https://www.mdpi.com/2075-1680/14/1/62 (22:18:56Z):
  refers to the same 2018 article for the best lower bound of h(32).

Scope note: the comparison is for straight lines (point sets in the plane).
Lower bounds for halving *pseudolines* of generalized configurations are a
different (never smaller) quantity; a table of those ("New algorithms and
bounds for halving pseudolines", Discrete Applied Mathematics 319 (2022)
194-206) could not be retrieved and was not compared.

The value 77 is a lower bound only; it does not determine h(32), which now
lies in 77..79.

## Data

`sets/halving_32_points_77_lines.txt`: 32 lines, each `x y` (integers,
absolute value below 2^24).

## Verification

    python3 verify_halving_lines.py

The verifier uses only the python3 standard library and exact integer
arithmetic. It

1. reproduces the known maxima 9, 13, 18 on embedded 8-, 10- and 12-point
   control sets;
2. checks that the 32 points are distinct and that no three are collinear
   (cross product over all triples);
3. for every pair of points counts the points strictly on each side and counts
   the pairs with 15 points on each side; the count must equal 77;
4. runs fail-closed mutation tests, each of which must be rejected: a point
   moved onto the line through two others, a repeated point, the claim raised
   to 78, each point in turn moved far away, and a point removed.

It prints `[VERIFY PASS]` on success.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T22:36:39Z`
- **Strongest Prior Published Record Checked:** h(32) >= 74 for straight-line point sets: J. Rodrigo and M. D. López, 'An improvement of the lower bound on the maximum number of halving lines in planar sets with 32 points', Electronic Notes in Discrete Mathematics 68 (2018) 305-310 (https://oa.upm.es/57576/), with upper bound h(32) <= 79 from Ábrego et al., arXiv:1102.5065. The most recent paper by the same group (Axioms 15(10):771, 15 Oct 2026, https://www.mdpi.com/2075-1680/15/10/771) still cites the 2018 paper as the reference for n = 32 and gives no new 32-point value. No source with a 32-point lower bound of 75 or more was found.
- **Live External Sources Checked:**
  - https://oeis.org/A076523 (cited in README; terms only to 26 points, no 32-point term — not re-fetched by me)
  - https://arxiv.org/pdf/1102.5065 (Ábrego et al., 'On <=k-edges, crossings, and halving lines of geometric drawings of K_n': 73 <= h(32) <= 79 — surfaced in search, table not re-read by me)
  - https://www.mdpi.com/2075-1680/15/10/771 (Rodrigo, Lantarón, López, 'The Maximum Number of Halving Lines for Finite Planar Sets—New Lower Bounds', Axioms 15(10):771, 15 Oct 2026 — fetched and read: improves n = 44, 72, 84, 96, 65, 73 only; for n = 32 it still cites the 2018 ENDM paper)
  - https://www.mdpi.com/2075-1680/14/1/62 (Rodrigo, López, Magistrali, Alonso, Axioms 14(1):62, 2025 — search summary: improves n = 35, 59, 95, 97; refers to the 2018 paper for h(32))
  - https://oa.upm.es/57576/ (Rodrigo & López, 'An improvement of the lower bound on the maximum number of halving lines in planar sets with 32 points', ENDM 68 (2018) 305-310 — search summary: h(32) >= 74, upper bound 79; direct fetch returned 403)
  - https://www.sciencedirect.com/science/article/abs/pii/S0166218X21002249 and https://par.nsf.gov/servlets/purl/10196126 (Bereg & Haghpanah, 'New algorithms and bounds for halving pseudolines', DAM 319 (2022) — abstract only; Table 1 could not be retrieved, fetch timed out)
  - https://www.ist.tugraz.at/staff/aichholzer/research/rp/triangulations/crossing/ (Aichholzer rectilinear crossing number page — fetch timed out, not read)
  - site:eprint.iacr.org / site:github.com search for 'halving lines' 32 points 75/76/77 — no hits
<!-- VERIFYHASH_PRIOR_ART_END -->
