# Exact lower matching numbers of the n X n torus grid graph for n = 17, 19, 20, 22

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235552.svg)](https://doi.org/10.5281/zenodo.25235552)

Let a(n) be the smallest number of edges in a maximal matching of the n X n torus
grid graph (OEIS A378763). **Result: a(17) = 98, a(19) = 122, a(20) = 135, a(22) = 163.**

| n | live table | general bound ceil(n^2/3) | here |
|---|---|---|---|
| 17 | no term | a(17) >= 97 | **98** |
| 19 | no term | a(19) >= 121 | **122** |
| 20 | no term | a(20) >= 134 | **135** |
| 22 | no term | a(22) >= 162 | **163** |

Live table: https://oeis.org/A378763, retrieved 2026-12-15T09:51:11Z. It lists a(3)..a(16)
and a(18) = 108, and the formula a(n) = n^2/3 when 3 divides n (so a(21) = 147). With the
values above, a(n) is now known for every n <= 22. All four new values equal ceil(n^2/3) + 1,
as at n = 11, 13, 14, 16. No claim is made for n > 22.

## Upper bounds

`graphs/n<n>_m<m>.txt` lists the edges: `h i j` joins (i, j) to (i, j+1) and `v i j` joins
(i, j) to (i+1, j), indices mod n. The verifier checks that the edges are disjoint, that their
number is m, and that no two unmatched cells are adjacent.

## Lower bounds

A matching edge has six outer neighbours. Each of its two long sides is a pair of adjacent
cells, so at least one cell of the pair is matched. Define the excess of the edge as (number of
matched outer neighbours) - 2 >= 0. Counting the edges between matched and unmatched cells in
two ways (the argument given in the OEIS entry) gives total excess K = 12m - 4n^2.
For m = ceil(n^2/3) and these n, K = 8.

Book each excess unit on the row and column of the first cell of its edge. By the cycle lemma
the torus can be translated so that, for every g, the first g rows carry at most floor(gK/n)
units, and independently the same holds for the columns. The resulting propositional formula is
contradictory. `graphs/n<n>_lower.xz.hex` holds the refutation as an
xz stream written in hexadecimal text. After unpacking, each line is a clause, then `0`,
then the earlier clauses it follows from by unit propagation (positive = input clause number,
negative = offset to an earlier line). The verifier builds the formula itself and checks every
line down to the empty clause. Smaller m only lowers K, so those cases are covered too.

## Verify

    python3 -I verify_torus_matching.py

Standard library only, under a minute. It also checks that altered edge lists and altered
refutations are rejected, and prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:31:13Z`
- **Strongest Prior Published Record Checked:** OEIS A378763 (https://oeis.org/A378763, rev #25) lists exact terms only for n=3..16 (3,6,9,12,17,22,27,34,42,48,58,67,75,87), comment a(18)=108, and formula a(n)=n^2/3 when 3|n (giving a(21)=147) with general lower bound a(n) >= ceil(n^2/3) (97, 121, 134, 162 for n=17, 19, 20, 22) and no published exact values for n=17, 19, 20, 22.
- **Live External Sources Checked:**
  - https://oeis.org/A378763
  - https://oeis.org/A378763/b378763.txt
  - https://oeis.org/history?seq=A378763
  - https://oeis.org/A280984
  - https://mathworld.wolfram.com/LowerMatchingNumber.html
  - https://mathworld.wolfram.com/TorusGridGraph.html
  - https://www.bjmc.lu.lv/fileadmin/user_upload/lu_portal/projekti/bjmc/Contents/8_4_02_Cibulis.pdf
<!-- VERIFYHASH_PRIOR_ART_END -->
