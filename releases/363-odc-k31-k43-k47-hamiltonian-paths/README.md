# Orthogonal double covers of K_31, K_43 and K_47 by Hamiltonian paths

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25267562.svg)](https://doi.org/10.5281/zenodo.25267562)

## Definition
An **orthogonal double cover (ODC)** of the complete graph `K_n` by Hamiltonian paths is a
family of `n` spanning subgraphs `P_0,...,P_{n-1}` of `K_n`, each a Hamiltonian path, such that

1. every edge of `K_n` belongs to exactly two of the paths, and
2. every pair of distinct paths shares exactly one edge.

## New verified results

| n | ODC of K_n by Hamiltonian paths | status in live prior art |
|---|---|---|
| 31 | **EXISTS** (this dataset) | open |
| 43 | **EXISTS** (this dataset) | open |
| 47 | **EXISTS** (this dataset) | open |

Live prior art: R. A. Bailey / M. A. Ollis, *A Discrete Logarithm Construction for Orthogonal
Double Covers of the Complete Graph by Hamiltonian Paths*, arXiv:2512.23802v1 (retrieved
2026-12-16). Theorem 1.1 of that note lists the odd orders `n = ab` for which such an ODC was
known (`a = (k^2+1)/2`, `k^2`, `k^2+1`, or `a` in {3,7,11,15,19,21,33,57,69,77,93}; `b = 1` or a
product of prime powers `q = 1 mod 4`) and states that this "covers all odd values n for which
ODCs of K_n by Hamiltonian paths are known"; Theorem 1.2 adds the odd `n` with `2n+1` prime.

Enumerating the union of those families, the smallest odd orders left open are
`31, 43, 47, 59, 67, 71, 79, 103, ...`
(`31`, `43`, `47` are prime, are not of any listed form `a`, and `2n+1 = 63, 87, 95` are all
composite). The three smallest open odd orders are settled here, permanently, by explicit data.

## Data

`graphs/odc_K31_hamiltonian_paths.txt`, `graphs/odc_K43_hamiltonian_paths.txt`,
`graphs/odc_K47_hamiltonian_paths.txt`.

Each file contains `n` lines; line `i` lists the `n` vertices of path `P_i` in order along the
path, as integers `0..n-1`.

## Verification

```
python3 -I verify_odc_hampaths.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every data file, all `n` rows are Hamiltonian
vertex sequences, every edge of `K_n` is covered exactly twice, and every one of the
`n(n-1)/2` path pairs shares exactly one edge. The script additionally runs fail-closed
mutation tests (a transposition inside one path and a duplicated path must both be rejected;
reversing a path, which leaves the edge set unchanged, must still be accepted).

## License
MIT, Copyright (c) 2026 VerifyHash

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T04:20:16Z`
- **Strongest Prior Published Record Checked:** M. A. Ollis, 'A Discrete Logarithm Construction for Orthogonal Double Covers of the Complete Graph by Hamiltonian Paths', arXiv:2512.23802v1 (submitted 2025-12-29, https://arxiv.org/abs/2512.23802v1). Theorem 1.1 (compiling Gronau et al. 2002 and Hartmann, U. Leck & V. Leck 2008, DOI:10.1016/j.disc.2007.05.026) covers odd n=ab with a in {(k^2+1)/2, k^2, k^2+1} U {3,7,11,15,19,21,33,57,69,77,93} and b a product of 2-colorable prime powers q_i = 1 (mod 4); Theorem 1.2 adds odd n with 2n+1 prime. Enumerating both families leaves n = 31, 43, 47 as the three smallest open odd orders (each is prime = 3 mod 4 with 2n+1 = 63, 87, 95 composite).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2512.23802v1
  - https://arxiv.org/html/2512.23802v1
  - https://export.arxiv.org/api/query?search_query=all:%22orthogonal+double+cover%22+OR+all:%22orthogonal+double+covers%22&sortBy=submittedDate&sortOrder=descending&max_results=30
  - https://export.arxiv.org/api/query?search_query=au:Ollis&sortBy=submittedDate&sortOrder=descending&max_results=20
  - https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS10
  - https://api.crossref.org/works?query=orthogonal+double+covers+hamiltonian+paths&rows=15
  - https://doi.org/10.1016/j.disc.2007.05.026
<!-- VERIFYHASH_PRIOR_ART_END -->
