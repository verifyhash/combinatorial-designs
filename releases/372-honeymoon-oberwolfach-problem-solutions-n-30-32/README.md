# Honeymoon Oberwolfach Problem: solutions for n = 30 and n = 32

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25295097.svg)](https://doi.org/10.5281/zenodo.25295097)

## Definition

Let `n = m_1 + ... + m_t` with every `m_i >= 2`, let `K_{2n}` be the complete
graph on `2n` vertices and let `I` be a perfect matching of `K_{2n}` (the `n`
*couples*).  A solution to `HOP(2m_1, ..., 2m_t)` is a decomposition of the
multigraph

    K_{2n} + (2n-3) I

into `2n - 2` spanning 2-regular subgraphs (2-factors), each of which is a
disjoint union of `t` cycles of lengths `2m_1, ..., 2m_t` that are
*I-alternating*: the edges of each cycle alternate between edges of `I` and
edges not in `I`.

Lepine and Sajna (2019) conjectured that `HOP(2m_1, ..., 2m_t)` has a solution
whenever the obvious necessary conditions hold.

## New verified content

This dataset contains **60 explicit, fully verified solutions** of
`HOP(2m_1, ..., 2m_t)`, every one of them with

* `n` even and `n >= 30`,
* `t >= 3` cycles,
* **non-uniform** cycle lengths (the `m_i` are not all equal), and
* **not** all `m_i = 0 (mod 4)`.

| `n` | solutions = distinct cycle types | range of `t` |
|----:|---------------------------------:|-------------:|
| 30  | 7   | 3 - 10 |
| 32  | 53  | 3 - 13 |
| **total** | **60** | |

Every record has a distinct cycle-length multiset, so the dataset settles 60
distinct parameter tuples.  Each record stores the couple matching `I` and all
`2n-2` 2-factors as explicit edge lists, so every solution is checkable on its
own.

Sample new types: `HOP(4,4,4,4,4,4,4,4,14,14)` and `HOP(4,8,8,8,8,8,8,8)` (`n = 30`); `HOP(4,4,4,4,4,4,4,4,4,4,4,10,10)` and `HOP(4,6,6,16,16,16)` (`n = 32`);
the full list is in `designs/`.

## Comparison with the live prior art

Live source: *The Honeymoon Oberwolfach Problem: small cases*, M. R. Jerade and
M. Sajna, [arXiv:2407.00204v1](https://arxiv.org/abs/2407.00204v1) (retrieved
2026-12-16), together with Lepine-Sajna (2019),
[arXiv:2603.05736](https://arxiv.org/abs/2603.05736) and
[arXiv:2607.01130](https://arxiv.org/abs/2607.01130).

| case | prior art | here |
|---|---|---|
| all `m_i = 0 (mod 4)` | solved (Lepine-Sajna) | - |
| `t = 1` (uniform, one table) | solved | - |
| `n` odd, `t = 2` | solved | - |
| `n` odd, `n < 40`, `m_1 >= 3` | solved | - |
| all `m_i >= 2`, `n <= 20` | solved by computer search (Jerade-Sajna, Thm 1.4) | - |
| `n = 30`, `t >= 3`, non-uniform, some `m_i < 4` or not all `= 0 (mod 4)` | open | **7 settled** |
| `n = 32`, `t >= 3`, non-uniform, some `m_i < 4` or not all `= 0 (mod 4)` | open | **53 settled** |

No solution listed here is implied by any published theorem or by the earlier
`n <= 26` datasets: every type has `n` even, `t >= 3`, non-uniform `m_i`, and at
least one `m_i` not divisible by 4.

## Verification

```
python3 verify_hop_n30_n32.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every record, all `2n-2`
2-factors are 2-regular on all `2n` vertices, have exactly the prescribed cycle
type, are `I`-alternating on every cycle, and their union is exactly
`K_{2n} + (2n-3)I` (couple edges with multiplicity `2n-2`, all other edges with
multiplicity exactly 1).  Five fail-closed mutation tests must all be rejected.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T14:10:17Z`
- **Strongest Prior Published Record Checked:** Lepine & Sajna (J. Combin. Des. 27, 2019, pp. 420-447, https://doi.org/10.1002/jcd.21656) solved HOP(2m_1,...,2m_t) for uniform cycle lengths, all m_i == 0 (mod 4), odd n with OP solved or t=2 or (n <= 60, m_1 >= 3 via Salassa et al. 2021), and n <= 9; Jerade & Sajna (arXiv:2407.00204v1, https://arxiv.org/abs/2407.00204v1; JCMCC 128, 2025/2026, https://doi.org/10.61091/jcmcc128-06) extended complete small cases to all n <= 20; Akbari (https://arxiv.org/abs/2603.05736 and https://arxiv.org/abs/2607.01130) solved generalized HOP cases only for t=1, restricted t=2, or odd n with m <= 10; and an earlier Zenodo dataset (https://zenodo.org/records/25294390) covered n = 22, 24, 26. Non-uniform even n in {30, 32} with t >= 3 and not all m_i == 0 (mod 4) remained open.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2407.00204v1
  - https://arxiv.org/pdf/2407.00204v1
  - https://arxiv.org/abs/2603.05736
  - https://arxiv.org/pdf/2603.05736v1
  - https://arxiv.org/abs/2607.01130
  - https://arxiv.org/pdf/2607.01130v1
  - https://doi.org/10.1002/jcd.21656
  - https://doi.org/10.61091/jcmcc128-06
<!-- VERIFYHASH_PRIOR_ART_END -->
