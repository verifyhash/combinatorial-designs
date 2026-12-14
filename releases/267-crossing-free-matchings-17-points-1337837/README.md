# A point set of 17 points with 1,337,837 crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25213763.svg)](https://doi.org/10.5281/zenodo.25213763)

OEIS A063550: $a(n)$ is the largest number of crossing-free matchings on a set of $n$ points
in the plane (general position), where a matching consists of $\lfloor n/2 \rfloor$ pairwise
non-intersecting straight-line segments with endpoints in the set and no shared endpoints.

The live entry (<https://oeis.org/A063550>, retrieved 2026-12-14T18:49:36Z) lists exact values
only for $n \le 10$ ($a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311$, derived from the
Aichholzer–Aurenhammer–Krasser order type database [1]) and no value or bound for $n \ge 11$.

This dataset gives an explicit integer point set in general position establishing:

| Configuration ($n = 17$) | Crossing-free 8-matchings | Notes / source |
|---|---|---|
| Convex position | 24,310 | Exact formula $17 \cdot C_8$ |
| Balanced $(8,9)$ double chain [2] | 674,733 | Exact count on canonical $(8,9)$ double-chain order type |
| **This dataset (`sets/points_n17.txt`)** | **1,337,837** | **Explicit general-position witness ($a(17) \ge 1{,}337{,}837$; $1.983\times$ the balanced double chain)** |
| Live OEIS A063550 | not listed | Exact terms published only for $n \le 10$ [1] |

File: `sets/points_n17.txt`, one `x y` integer pair per line.

## Prior Literature Context

- **Small-$n$ exact enumeration:** Aichholzer, Aurenhammer, and Krasser [1] enumerated all
  order types of up to 10 (and later 11) points in the plane, yielding the exact OEIS A063550
  terms for $n \le 10$.
- **Asymptotic lower bounds:** García, Noy, and Tejel [2] introduced the *double chain*,
  giving $\Theta^*(3^n)$ crossing-free perfect matchings (at $n=17$, the canonical balanced
  $(8,9)$ double chain achieves 674,733 crossing-free 8-matchings, whereas `sets/points_n17.txt`
  achieves 1,337,837). Aichholzer, Hackl, Huemer, Hurtado, Krasser, and Vogtenhuber [3]
  introduced the *double zig-zag chain*, and Asinowski and Rote [4] showed that double zig-zag
  chains achieve $\Theta^*(3.0532^n)$ and generalized *double $r$-chains* achieve
  $\Theta^*(3.0930^n)$ crossing-free perfect matchings. These asymptotic families do not publish
  an exact finite-$n$ lower bound at $n=17$ in the literature.
- **Asymptotic upper bounds:** Sharir and Welzl [5] proved an $O(10.05^n)$ upper bound on the
  number of crossing-free perfect matchings on any $n$-point set (with subsequent refinements).

## Verification

    python3 verify_crossing_free_matchings.py

The verifier uses only exact integer arithmetic. It checks that no three points are
collinear and counts every matching with $\lfloor n/2 \rfloor$ segments exactly (lowest free point
left unmatched once for odd $n$ or paired with each admissible partner; partial matchings
with a crossing pair are discarded; completions memoised on the exact state triple of free-point
set, still-allowed segment set, and remaining-skip flag). It then runs fail-closed mutation tests:
a point moved onto a line through two others is rejected, and a shifted coordinate changes the
recount. It prints `[VERIFY PASS]` on success.

## References

1. O. Aichholzer, F. Aurenhammer, and H. Krasser, "Enumerating order types for small point sets
   with applications," *Proceedings of the 17th Annual Symposium on Computational Geometry
   (SoCG 2001)*, pp. 11–18 (order type database:
   <https://publications.ist.tugraz.at/abstracts/aak-eotsp-01/index.html>).
2. A. García, M. Noy, and J. Tejel, "Lower bounds on the number of crossing-free subgraphs of
   $K_n$," *Computational Geometry: Theory and Applications* 16(4), pp. 211–221, 2000.
3. O. Aichholzer, T. Hackl, C. Huemer, F. Hurtado, H. Krasser, and B. Vogtenhuber, "On the
   number of plane graphs," *Graphs and Combinatorics* 23(S1), pp. 67–84, 2007.
4. A. Asinowski and G. Rote, "Point sets with many non-crossing perfect matchings,"
   *Computational Geometry: Theory and Applications* 68, pp. 7–33, 2018
   (<https://arxiv.org/abs/1502.04925>).
5. M. Sharir and E. Welzl, "On the number of crossing-free matchings, cycles, and partitions,"
   *SIAM Journal on Computing* 36(3), pp. 695–720, 2006.

## License

MIT (see LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T22:15:55Z`
- **Strongest Prior Published Record Checked:** No published exact value or explicit witness for n=17 exists. OEIS A063550 lists only n<=10 (from the Aichholzer–Aurenhammer–Krasser order-type database). The best comparable published constructions are asymptotic only: the García–Noy–Tejel double chain (Theta*(3^n); at n=17 the canonical (8,9) double chain gives 674,733, which I reproduced independently) and Asinowski–Rote's double zig-zag and double r-chains (Theta*(3.0532^n) and Theta*(3.0930^n), CGTA 2018, arXiv:1502.04925). None of these papers gives an exact count at n=17.
- **Live External Sources Checked:**
  - https://oeis.org/A063550 (exact terms only for n<=10: 1,1,3,3,14,12,79,56,497,311)
  - https://arxiv.org/abs/1502.04925 (Asinowski & Rote, Point sets with many non-crossing perfect matchings, CGTA 68 (2018) 7-33; asymptotic double zig-zag 3.0532^n, double 8-chain 3.0930^n; no exact n=17 witness)
  - https://page.mi.fu-berlin.de/rote/Papers/abstract/Point+sets+with+many+non-crossing+matchings.html
  - https://link.springer.com/article/10.1007/s00453-023-01147-7 (Aichholzer et al., Perfect matchings with crossings, Algorithmica 2024; small-n tables only up to n=10)
  - https://arxiv.org/pdf/1701.05909 (refinement of Sharir-Welzl upper bound)
  - https://arxiv.org/pdf/1902.09841 (Huemer-Pilz-Silveira, generalized double zig-zag chains, crossing-free graphs)
  - https://publications.ist.tugraz.at/abstracts/aak-eotsp-01/index.html (AAK order type database)
<!-- VERIFYHASH_PRIOR_ART_END -->
