# Honeymoon Oberwolfach Problem: solutions for n = 22, 24, 26

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25294390.svg)](https://doi.org/10.5281/zenodo.25294390)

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

Lepine and Sajna (2019) conjectured that `HOP(2m_1, ..., 2m_t)` has a
solution whenever the obvious necessary conditions hold.

## New verified content

This dataset contains **151 explicit, fully verified solutions** of
`HOP(2m_1, ..., 2m_t)`, every one of them with

* `n` even and `n >= 22`,
* `t >= 3` cycles, and
* **non-uniform** cycle lengths (the `m_i` are not all equal).

| `n` | solutions | distinct cycle types | of those, types with at least two `m_i = 2` | range of `t` |
|----:|----------:|---------------------:|--------------------------------------------:|-------------:|
| 22  | 12  | 12  | 12 | 3 - 5 |
| 24  | 38  | 38  | 10 | 3 - 6 |
| 26  | 101 | 101 | 11 | 3 - 5 |
| **total** | **151** | **151** | **33** | |

Every record has a distinct cycle-length multiset, so the dataset settles 151
distinct parameter tuples.  Each record stores the couple matching `I` and all
`2n-2` 2-factors as explicit edge lists, so every solution is checkable on its
own.

## Comparison with the live prior art

Live source: *The Honeymoon Oberwolfach Problem: small cases*, M. R. Jerade
and M. Sajna, [arXiv:2407.00204v1](https://arxiv.org/abs/2407.00204v1)
(retrieved 2026-12-16), together with Lepine-Sajna (2019),
[arXiv:2603.05736](https://arxiv.org/abs/2603.05736) and
[arXiv:2607.01130](https://arxiv.org/abs/2607.01130).

| case | prior art |
|---|---|
| uniform `m_1 = ... = m_t`, any `n` | solved (Lepine-Sajna) |
| non-uniform, `n` **odd**, `OP(m_1,...,m_t)` solvable | solved (Lepine-Sajna) |
| `t = 1`, any `n` | solved (arXiv:2607.01130) |
| `t = 2`, any `n` | solved (arXiv:2603.05736) |
| any cycle lengths, `n <= 20` | solved by computer search (arXiv:2407.00204v1) |
| `t >= 3`, `n` **even**, `n >= 21`, non-uniform | **no explicit solutions published** |

Every solution in this dataset lies in the last row: `n` even with `n >= 22`,
`t >= 3`, non-uniform cycle lengths.  No explicit solution for any of these
151 parameter tuples appears in the prior art above, and none of them is
covered by the uniform, odd-`n`, `t <= 2`, or `n <= 20` results.  The dataset
is therefore a strict addition to what is on record.

Each solution settles its parameter tuple permanently: a solution, once
verified, cannot be invalidated.

## Verification

```
python3 verify_hop_even_n.py
```

Prints `verified 151 HOP solutions; 5/5 mutation tests rejected` followed by
`[VERIFY PASS]` and exits 0.  The script is zero-dependency Python 3 and
checks, for every record, with no shortcuts:

1. the couples form a perfect matching of `K_{2n}`;
2. there are exactly `2n-2` 2-factors;
3. every vertex has degree exactly 2 in every 2-factor;
4. every 2-factor is a disjoint union of cycles whose length multiset is
   exactly `(2m_1, ..., 2m_t)`;
5. every cycle strictly alternates between `I`-edges and non-`I`-edges;
6. the union of all `2n-2` 2-factors is exactly `K_{2n} + (2n-3)I`, i.e.
   each couple edge occurs with multiplicity exactly `2n-2` and every other
   edge with multiplicity exactly 1.

It also runs five fail-closed mutation tests (endpoint swap, dropped factor,
duplicated factor, perturbed cycle type, broken couple matching); each
mutated record must be rejected or the script exits non-zero.

## Data format

`designs/hop_n<N>.json` is a JSON array of records:

* `n` - number of couples;
* `cycle_lengths` - the multiset `[2m_1, ..., 2m_t]`;
* `couples` - the `n` edges of `I`, on vertex set `{0, ..., 2n-1}`;
* `factors` - the `2n-2` 2-factors, each a list of `2n` edges `[u, v]`.

## License

MIT, see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T13:50:17Z`
- **Strongest Prior Published Record Checked:** M. R. Jerade & M. Sajna, 'The Honeymoon Oberwolfach Problem: small cases', arXiv:2407.00204v1 (published in J. Combin. Math. Combin. Comput. 128 (2026), 97-118, https://arxiv.org/abs/2407.00204v1), which solves all HOP(2m_1,...,2m_t) with n <= 20; together with D. Lepine & M. Sajna, J. Combin. Des. 27 (2019), 420-447 (https://doi.org/10.1002/jcd.21656), solving uniform m_1=...=m_t, all m_i == 0 (mod 4), and odd-n families, and M. Akbari (https://arxiv.org/abs/2603.05736 and https://arxiv.org/abs/2607.01130) solving generalized HOP for t=1, specific t=2 congruences, and odd-n small-m cases.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2407.00204v1
  - https://arxiv.org/html/2407.00204v1
  - https://arxiv.org/abs/2603.05736
  - https://arxiv.org/html/2603.05736v1
  - https://arxiv.org/abs/2607.01130
  - https://arxiv.org/html/2607.01130v1
  - https://doi.org/10.1002/jcd.21656
<!-- VERIFYHASH_PRIOR_ART_END -->
