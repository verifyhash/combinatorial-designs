# Maximum induced trees in the n x n grid graph, n = 16, 17, 18, 19, 20

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25259398.svg)](https://doi.org/10.5281/zenodo.25259398)

For the n x n grid graph `P_n x P_n`, let `a(n)` be the maximum number of vertices of an
induced subgraph that is a tree (connected and acyclic). This is OEIS
[A360921](https://oeis.org/A360921).

This dataset supplies explicit induced trees attaining the proven upper bound for
n = 16..20, which determines a(n) exactly for those n.

## Results

| n  | a(n) | witness file |
|----|------|--------------|
| 16 | 180  | `graphs/tree_16x16_180.txt` |
| 17 | 203  | `graphs/tree_17x17_203.txt` |
| 18 | 226  | `graphs/tree_18x18_226.txt` |
| 19 | 252  | `graphs/tree_19x19_252.txt` |
| 20 | 278  | `graphs/tree_20x20_278.txt` |

Each file is an n-line, n-character grid; `O` marks a vertex of the induced subgraph and
`.` marks a deleted vertex. Each witness is connected with exactly `|V| - 1` edges, i.e. a tree.

## Prior art (live table)

OEIS A360921, retrieved 2026-12-15, lists exactly 15 terms

```
a(1..15) = 1, 3, 7, 12, 19, 26, 36, 46, 59, 72, 87, 102, 120, 138, 159
```

and carries the keyword `more`: a(16) and all later terms were unpublished. No b-file,
preprint, repository or dataset known to us lists a(n) for n >= 16.

## Optimality

The decycling number (minimum feedback vertex set size) of the n x n grid graph is OEIS
[A354673](https://oeis.org/A354673), with the closed form

```
A354673(n) = ceil(n^2/3 - n/6 + 4/3) - ceil(n/2)    (n >= 3),
```

established in G. Alkauskas, *Maximal subsets of an n x n board without cycles*,
[arXiv:2610.20034](https://arxiv.org/abs/2610.20034). Hence every induced forest, and in
particular every induced tree, of the n x n grid graph has at most
`n^2 - A354673(n)` vertices; for n = 16..20 this upper bound equals
180, 203, 226, 252, 278 respectively. The witnesses here attain it, so

```
a(16) = 180, a(17) = 203, a(18) = 226, a(19) = 252, a(20) = 278,
```

confirming the conjectured identity `a(n) = n^2 - A354673(n)` (A360921, A. Howroyd,
Jul 25 2026) for these n.

## Verification

```
python3 verify_max_induced_tree_grid.py
```

The verifier is dependency-free. It rebuilds each induced subgraph from the raw grid,
checks connectivity and `|E| = |V| - 1`, re-derives the upper bound from the closed form,
reproduces the published terms of A354673 and A360921, and runs fail-closed mutation tests
(perturbed witnesses must be rejected). It prints `[VERIFY PASS]` and exits 0 only when
every check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T23:13:53Z`
- **Strongest Prior Published Record Checked:** OEIS A360921 (https://oeis.org/A360921, last updated 2026-09-28; b-file https://oeis.org/A360921/b360921.txt) lists exactly 15 terms a(1..15) = 1, 3, 7, 12, 19, 26, 36, 46, 59, 72, 87, 102, 120, 138, 159 with keyword 'more' and marks a(n) = n^2 - A354673(n) as a Conjecture (Andrew Howroyd, 2026-07-25); OEIS A360920 (https://oeis.org/A360920) stops on the main diagonal at T(15,15) = 159. The complementary decycling number A354673(n) (induced forests, connectivity not required) is proved for all n >= 3 in G. Alkauskas, 'Maximal subsets of n x n board without cycles', arXiv:2610.20034 (2026-10-14, https://arxiv.org/abs/2610.20034), which does not mention A360921 or claim connectivity of its constructions.
- **Live External Sources Checked:**
  - https://oeis.org/A360921
  - https://oeis.org/A360921/b360921.txt
  - https://oeis.org/A360920
  - https://oeis.org/A360920/b360920.txt
  - https://oeis.org/A360919
  - https://oeis.org/A354673
  - https://oeis.org/A398270
  - https://oeis.org/A398271
<!-- VERIFYHASH_PRIOR_ART_END -->
