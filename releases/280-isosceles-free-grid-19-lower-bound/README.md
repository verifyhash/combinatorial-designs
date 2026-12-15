# Isosceles-free subsets of the 19 x 19 grid (OEIS A271907)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25223516.svg)](https://doi.org/10.5281/zenodo.25223516)

A271907(n) is the size of the largest subset S of the n x n square grid such that no three
points of S form an isosceles triangle of nonzero area (collinear triples are allowed).

This dataset gives an explicit 34-point witness for the open term $n = 19$ of OEIS A271907:

| n | OEIS A271907 table (retrieved 2026-12-14T21:49:15Z) | Stricter published $f(n)$ lower bound | This dataset |
|---|---|---|---|
| 19 | no term; monotonicity from $a(12) = 20$ gives $a(19) \ge 20$ | $a(19) \ge 28$ from $f(16) = 28$ (PatternBoost Fig. 12; AlphaEvolve Problem 6.59); $a(19) \ge 32$ from plotted $f(18) = 32$ (PatternBoost Fig. 13) | **$a(19) \ge 34$** |

## Prior Art and Convention Difference

- **OEIS A271907** (https://oeis.org/A271907): lists $a(1..12) = 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 20$, forbidding only isosceles triangles of **nonzero area** (equally spaced collinear triples are allowed). Monotonicity from the OEIS table alone implies $a(19) \ge 20$.
- **PatternBoost** — F. Charton, J. S. Ellenberg, A. Z. Wagner, and G. Williamson, *"PatternBoost: Constructions in Mathematics with a Little Help from AI"*, arXiv:2411.00566 (2024), Section 4.1 (https://arxiv.org/abs/2411.00566): studies the stricter function $f(n)$ that forbids all isosceles triples **including flat (collinear equally spaced) triples**. Figure 12 reports explicit optimal constructions with $f(16) = 28$ (and $f(27) = 48$, $f(32) = 56$), and Figure 13 plots computed values including $f(17) = 30$ and $f(18) = 32$.
- **AlphaEvolve** — B. Georgiev, J. Gómez-Serrano, T. Tao, and A. Z. Wagner, *"Mathematical exploration and discovery at scale"*, arXiv:2511.02864 (2025), Problem 6.59 (https://arxiv.org/abs/2511.02864): reproduces the stricter-convention benchmark $C(16) = 28$.

Because any subset valid under the stricter flat-forbidding convention ($f(n)$ / $C(n)$) is also valid under the A271907 nonzero-area convention, $a(n) \ge f(n)$ holds for all $n$. By monotonicity, $f(16) = 28$ immediately implies $a(19) \ge 28$ (and the Figure 13 value $f(18) = 32$ implies $a(19) \ge 32$). This dataset's 34-point witness improves the lower bound on $a(19)$ from 28 (explicitly tabulated prior art; 32 from the Figure 13 plot; 20 from OEIS A271907 alone) to **$a(19) \ge 34$**. (The witness contains 6 equally spaced collinear triples, which are permitted by A271907.)

## Files

- `sets/isosceles_free_19x19_34.txt` - 19 x 19 0/1 grid (`X` = point), 34 points, all
  within the two outermost rings of the grid.

## Verification

```
python3 verify_isosceles_free.py
```

The verifier (zero dependencies) checks every apex and every pair of other points for equal
squared distances with nonzero determinant, and runs fail-closed mutation tests (inserting
an apex equidistant from two chosen points must be rejected; wrong n, wrong k, a removed or
duplicated point must be rejected). It prints `[VERIFY PASS]` on success.

## License

MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T05:29:03Z`
- **Strongest Prior Published Record Checked:** a(19) >= 32. This follows by monotonicity from f(18) = 32, plotted in Figure 13 of PatternBoost (Charton, Ellenberg, Wagner, Williamson, arXiv:2411.00566, Section 4.1) under the stricter convention that also forbids flat isosceles triples. Figure 13 has no point at n=19 or n=20; the next plotted value is f(21) = 36, which gives no lower bound for n=19. The README discloses the 32 bound. No published value of 34 or more for n=19 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A271907 (terms through a(12)=20; no n=19 term or lower bound)
  - https://oeis.org/A271907/a271907.txt (Ozgen witness file; states that collinear triples are allowed)
  - https://oeis.org/A271914 (nonzero-area convention; b-file does not reach T(19,19))
  - https://arxiv.org/abs/2411.00566 (PatternBoost, Section 4.1 and Figures 11-13; the Figure 13 source image was inspected and has no point at n=19 or n=20)
  - https://arxiv.org/abs/2511.02864 (AlphaEvolve, Problem 6.59; values for n=16, 32, 64, 100 only)
  - https://arxiv.org/abs/2503.11061 (Generative Modeling for Mathematical Discovery, Table 5 and Figures 3, 9, 13; no n=19 table entry)
  - https://arxiv.org/abs/2606.26399 (Geometry-Aware MCTS, Figure 6e; ratio about 1.5n near n=19, i.e. about 29 points)
  - https://arxiv.org/abs/2611.35008 (Avoiding Isosceles Triangles in the Integer Grid; asymptotic Omega(n); text searched, not read in full)
<!-- VERIFYHASH_PRIOR_ART_END -->
