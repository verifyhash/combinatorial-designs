# Isosceles-free point sets: T(5,19), T(9,15), T(11,13) >= 22

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25219808.svg)](https://doi.org/10.5281/zenodo.25219808)

OEIS A271914: T(n,k) is the maximum number of points of the n x k grid such that no three
distinct chosen points form an isosceles triangle of nonzero area (collinear triples are allowed).

The live b-file (https://oeis.org/A271914, b-file https://oeis.org/A271914/b271914.txt,
retrieved 2026-12-14T21:40:48Z) lists T through antidiagonal n + k = 23. The cells below lie on
the first unlisted antidiagonal n + k = 24. The best bound implied by the listed values
(T(n,k) >= max(T(n-1,k), T(n,k-1))) is 20 for each of them.

| cell | implied prior bound | new lower bound |
|------|---------------------|-----------------|
| T(5,19) = T(19,5) | 20 | 22 |
| T(9,15) = T(15,9) | 20 | 22 |
| T(11,13) = T(13,11) | 20 | 22 |

Witnesses: `sets/grid_NxK_22.txt` (first line `n k`, then n rows of 0/1; 1 = chosen point).
The 5 x 19 witness is symmetric under the left-right mirror, the 9 x 15 witness under the
top-bottom mirror, and the 11 x 13 witness under the half-turn.

Verification (exhaustive over all triples of chosen points, with fail-closed mutation tests):

    python3 verify_isosceles_free.py

prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T02:55:33Z`
- **Strongest Prior Published Record Checked:** OEIS A271914 b-file (Azmi C. Özgen, terms 1..253; terms 1..178 from Chai Wah Wu), https://oeis.org/A271914/b271914.txt, complete only through n+k=23. The neighbours T(4,19)=T(5,18)=20, T(8,15)=T(9,14)=20 and T(10,13)=T(11,12)=20 give, by monotonicity (Wu, arXiv:1605.00180, Lemma 4), a lower bound of 20 for each of T(5,19), T(9,15), T(11,13). No source found states a bound of 21 or more for these cells. The only n+k=24 value found is T(12,12)=20 (A271907), which implies nothing for them.
- **Live External Sources Checked:**
  - https://oeis.org/A271914 (entry, last modified 2026-11-29; full text read)
  - https://oeis.org/A271914/b271914.txt (downloaded; 253 terms, through n+k=23)
  - https://oeis.org/A271914/a271914_2.txt (Özgen witnesses and method; coverage ends at n+k=23)
  - https://oeis.org/A271907 and https://oeis.org/A271907/a271907.txt (square diagonal, T(12,12)=20)
  - https://arxiv.org/abs/1605.00180 (C. W. Wu; Section 6, Lemma 4 on T(n,k) read)
  - https://arxiv.org/abs/2611.35008 (Korsky, square grids; text keyword-searched)
  - https://arxiv.org/abs/2601.14465 (survey on avoiding configurations in the square grid; text keyword-searched)
  - https://arxiv.org/abs/2610.04194 (Song, isosceles-free grids; text keyword-searched)
<!-- VERIFYHASH_PRIOR_ART_END -->
