# A Prouhet-Tarry-Escott solution in dimension 11 of degree 4 and size 55

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25264240.svg)](https://doi.org/10.5281/zenodo.25264240)

## Problem

For integers `r >= 1`, `m >= 1`, `n >= 1`, a **PTE_r solution of degree `m` and size `n`**
is a pair of disjoint multisets

```
A = {(a_11,...,a_1r), ..., (a_n1,...,a_nr)}  subset Z^r
B = {(b_11,...,b_1r), ..., (b_n1,...,b_nr)}  subset Z^r
```

satisfying the mixed power-sum equalities

```
sum_{i=1}^{n} prod_{j=1}^{r} a_ij^{k_j}  =  sum_{i=1}^{n} prod_{j=1}^{r} b_ij^{k_j}
```

for every vector `(k_1,...,k_r)` of nonnegative integers with `1 <= k_1 + ... + k_r <= m`.
Written `[A] =^n_m [B]`. The solution is **proper** if `rank_Q A = rank_Q B = r`, where
`A` and `B` are read as `n x r` matrices.

Fix `Omega subset Q^r` with `A, B subset Omega`, let `P_t(Omega)` be the space of
polynomial functions on `Omega` of degree at most `t`, and let `N_A = (t_i(a_j))`,
`N_B = (t_i(b_j))` for a basis `{t_i}` of `P_t(Omega)`. A proper solution of degree
`2t` with `rank[N_A N_B] = dim_Q P_t(Omega)` satisfies

```
n >= dim_Q P_t(Omega).
```

For the binary sphere `Omega = S_k^{r-1} = {x in {0,1}^r : sum_j x_j^2 = k}` with
`t <= k <= r - t`, this reads `n >= C(r,t)`. A solution is **tight** when
`n = rank[N_A N_B] = dim_Q P_t(Omega)`, i.e. it meets the bound with equality.

## Result

This record contains an explicit **tight PTE_11 solution of degree 4 and size 55**
on the binary sphere `S_5^10`:

| r | degree `m = 2t` | `Omega` | bound `dim_Q P_2(Omega)` | size `n` | tight |
|---|---|---|---|---|---|
| 11 | 4 | `S_5^10` | `C(11,2) = 55` | **55** | yes |

Both `A` and `B` consist of 55 distinct 0/1 vectors of weight 5 in `Z^11`;
`A` and `B` are disjoint; all `1364` mixed power sums of total degree `1,2,3,4`
agree; `rank_Q A = rank_Q B = 11`; and `rank_Q [N_A N_B] = 55 = C(11,2)`.

The two 55-element multisets are listed in
[`sequences/pte_11_degree4_size55.txt`](sequences/pte_11_degree4_size55.txt).

## Comparison with the live prior art

Live source: [arXiv:2603.11100](https://arxiv.org/abs/2603.11100),
*Combinatorial designs and the Prouhet-Tarry-Escott problem* (retrieved 2026-12-16).

| | degree-4 tight binary-sphere solutions recorded | smallest `r` |
|---|---|---|
| prior art | `r = 23`, `n = 253 = C(23,2)` on `S_7^22` (4-(23,7,1) Witt system) | 23 |
| **this record** | `r = 11`, `n = 55 = C(11,2)` on `S_5^10` | **11** |

No tight degree-4 binary-sphere PTE_r solution was recorded for any `r < 23`.
The present solution is not of block-design type: a 4-`(11,5,lambda)` design would
need `lambda * (11-2)(11-3) = 5*4*3*2/2`, i.e. `72*lambda = 60`, which has no
integral solution, so no 4-design on 11 points with `C(11,2)` blocks exists; the
`t`-wise block counts of `A` and `B` here are non-constant but identical.

## Verification

```
python3 -I verify_pte_11_degree4_size55.py
```

Prints `[VERIFY PASS]` and exits 0 only if all of the following hold in exact
integer / rational arithmetic: both multisets have 55 elements lying on
`S_5^10`; they are disjoint; all 1364 mixed power sums of total degree 1 to 4
agree; `rank_Q A = rank_Q B = 11`; `rank_Q [N_A N_B] = dim_Q P_2(S_5^10) = 55`.
Four fail-closed mutation tests confirm the checker rejects perturbed input.

## License

MIT, Copyright (c) 2026 VerifyHash. Contact: hello@verifyhash.com

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T02:00:16Z`
- **Strongest Prior Published Record Checked:** r = 23, n = 253 = C(23,2) on S_7^22 (from the 4-(23,7,1) Witt system and its reverse), Example 3.8 in M. Inagaki, H. Matsumura, M. Sawa, and Y. Uchida, 'Combinatorial designs and the Prouhet--Tarry--Escott problem', arXiv:2603.11100v2 (March 2026), https://arxiv.org/abs/2603.11100
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2603.11100
  - https://arxiv.org/html/2603.11100v2
  - https://arxiv.org/abs/2611.25516
  - https://arxiv.org/abs/1811.00015
<!-- VERIFYHASH_PRIOR_ART_END -->
