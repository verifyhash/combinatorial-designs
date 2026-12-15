# A point set of 21 points with many crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25225177.svg)](https://doi.org/10.5281/zenodo.25225177)

OEIS [A063550](https://oeis.org/A063550): $a(n)$ is the largest number of crossing-free matchings on a set of $n$ points in the plane in general position (no three collinear), where a matching consists of $\lfloor n/2 \rfloor$ pairwise non-intersecting closed line segments with endpoints in the set and no shared endpoints. For odd $n = 21$, each matching is a **near-perfect matching** of $10$ segments leaving one point unmatched.

The live OEIS entry (`https://oeis.org/A063550`, retrieved 2026-12-14T19:40:05Z) lists exact values only for $n \le 10$:
$a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311$, with no value or lower bound listed for $n \ge 11$.

## Result and Prior-Art Comparison ($n = 21$)

| Configuration / Source | Near-perfect crossing-free matchings ($n = 21$) | Notes |
|---|---:|---|
| Convex 21-gon ($21 \cdot C_{10}$) | 352,716 | Exact baseline for convex position |
| Standard $11+10$ double chain (García–Noy–Tejel [1]) | 34,818,960 | Classical $\Theta^*(3^n)$ family, evaluated at $n=21$ |
| OEIS A063550 [4] | not listed | Live table stops at $n = 10$ |
| **This dataset (`sets/points_n21.txt`)** | **81,668,194** | **Establishes $a(21) \ge 81,668,194$** |

Asymptotically, García, Noy, and Tejel [1] introduced the double-chain construction giving $\Theta^*(3^n)$ crossing-free perfect matchings; Asinowski and Rote [2] improved the asymptotic lower bound to $\Theta^*(3.0532^n)$ via the double zigzag chain and to $\Theta^*(3.0930^n)$ via double $r$-chains (neither paper publishes an explicit count at $n = 21$). On the upper-bound side, Sharir and Welzl [3] proved that any $n$-point planar set admits at most $O(10.05^n)$ crossing-free perfect matchings, and You [5] sharpened the underlying recurrence bounds. At $n = 21$, the explicit integer point set in `sets/points_n21.txt` achieves $81,668,194$ crossing-free near-perfect matchings, more than $2.34\times$ the $11+10$ double-chain baseline ($34,818,960$).

File: `sets/points_n21.txt`, one `x y` integer pair per line.

## Verification

```bash
python3 verify_crossing_free_matchings.py
```

The verifier uses only exact integer arithmetic. It checks that all 21 points are distinct and that no three points are collinear via exact orientation determinants, then exhaustively counts every crossing-free matching with $\lfloor n/2 \rfloor = 10$ segments: points are ordered lexicographically, the lowest free point is either left unmatched (at most once, since $n$ is odd) or paired with each admissible partner, partial matchings containing a crossing pair are pruned, and completion counts are memoised on the exact state `(free_points, allowed_segments, skip_remaining)`. It then runs fail-closed mutation tests (a point moved onto the line through two others is rejected; a perturbed coordinate changes the count) and prints `[VERIFY PASS]` on success.

## References

1. A. García, M. Noy, and J. Tejel, "Lower bounds on the number of crossing-free subgraphs of $K_N$", *Computational Geometry: Theory and Applications* 16(4) (2000), 211–221.
2. A. Asinowski and G. Rote, "Point sets with many non-crossing matchings", *Computational Geometry: Theory and Applications* 68 (2018), 7–33, https://arxiv.org/abs/1502.04925.
3. M. Sharir and E. Welzl, "On the number of crossing-free matchings, cycles, and partitions", *SIAM Journal on Computing* 36(3) (2006), DOI: `10.1137/050636036`.
4. OEIS Foundation Inc., Sequence A063550, https://oeis.org/A063550 (retrieved 2026-12-14T19:40:05Z).
5. C. You, "Improving Sharir and Welzl's bound on crossing-free matchings through solving a stronger recurrence", https://arxiv.org/abs/1701.05909.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T06:16:03Z`
- **Strongest Prior Published Record Checked:** No published explicit count or point set for n=21 was found; OEIS A063550 lists only n<=10. Strongest comparable constructions are the Garcia-Noy-Tejel double chain (Comput. Geom. 16 (2000) 211-221), which I computed as 34,818,960 at 11+10, and the Asinowski-Rote double zigzag chain (Comput. Geom. 68 (2018) 7-33, arXiv:1502.04925), which the paper does not evaluate at n=21. My own 11+10 realisation of the zigzag chain gives up to 42,818,494, the best among the with-corner r-chain variants I sampled. Both are below 81,668,194.
- **Live External Sources Checked:**
  - https://oeis.org/A063550 (read via fetch agent: data stops at n=10, no bounds for n>=11)
  - https://arxiv.org/abs/1502.04925 (Asinowski & Rote; PDF text keyword-searched locally and HTML v1 partly read/partly summarised: no explicit matching count at n=21 found)
  - https://arxiv.org/abs/1701.05909 (You; abstract: sharper recurrences for crossing-free matchings)
  - https://people.inf.ethz.ch/emo/PublFiles/CrossFreeMatch_SODA17th_06.pdf (Sharir & Welzl; PDF text confirms O(10.05^n) perfect, O(10.43^n) all matchings)
  - https://research-collection.ethz.ch/handle/20.500.11850/39870?show=full (search result only)
  - https://portal.mardi4nfdi.de/wiki/Publication:1594599 (Garcia-Noy-Tejel record, search result only; paper itself not read)
  - https://link.springer.com/article/10.1007/s00453-023-01147-7 (k-crossing matchings, exact data for n<=10; search result only)
  - https://arxiv.org/abs/1604.05350 (counting crossing-free geometric graphs; search result only)
<!-- VERIFYHASH_PRIOR_ART_END -->
