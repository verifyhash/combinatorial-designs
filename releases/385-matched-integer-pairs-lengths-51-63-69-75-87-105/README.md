# Matched integer pairs of lengths 51, 63, 69, 75, 87, 99 and 105

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25308533.svg)](https://doi.org/10.5281/zenodo.25308533)

## Definition

Let `n >= 3` be odd. A pair of integer sequences `k_0, k_1, ..., k_{n-1}` and
`k'_1, ..., k'_{n-1}` is a **matched integer pair of length n** if:

- **(I1)** `k_0, ..., k_{n-1}` are distinct modulo `n`, and the cyclic sums
  `k_0+k_1, k_1+k_2, ..., k_{n-1}+k_0` are distinct modulo `n`;
- **(I2)** `k_0 + k_1 + ... + k_{n-1} = 0` (as integers);
- **(I3)** the unique term `k_s` divisible by `n` is equal to `0`;
- **(I4)** `k'_1, ..., k'_{n-1}` is an ordering of the terms `k_r`, `r != s`, with
  `k'_1 = k_0` and `k'_{n-1} = k_{n-1}`;
- **(I5)** as multisets of integers,
  `{{ k_r + k_{r+1} : 0 <= r <= n-1 }} = {{0}} + {{ k'_i + k'_{i+1} : 1 <= i <= n-1 }}`,
  where `k_n = k_0` and `k'_n = k'_1`.

Existence for length `n` implies that every finite group `G` with a normal subgroup `H`
of odd order and `G/H` cyclic of order `n` is harmoniously matched, hence R-harmonious
whenever the Hall-Paige condition holds. A group of order `N` is **R-harmonious** if its
`N-1` non-identity elements can be ordered `a_1, ..., a_{N-1}` so that the cyclic
consecutive products `a_i a_{i+1}` are again exactly the `N-1` non-identity elements,
each once.

## Live prior art

Live source: https://arxiv.org/abs/2512.08830 (v2, retrieved 2026-12-16).
The source states that existence of matched integer pairs of odd length `n >= 5`
is **open only** for

- `n = 3 (mod 12)` with `n >= 51`, and
- `n = 33 (mod 36)` with `n >= 69`.

So the smallest lengths left open there are `n = 51, 63, 69, 75, 87, 99, 105, 111, ...`.

## New verified values

| n | status in live source | this dataset |
|---|---|---|
| 51 | open | matched integer pair given |
| 63 | open | matched integer pair given |
| 69 | open | matched integer pair given |
| 75 | open | matched integer pair given |
| 87 | open | matched integer pair given |
| 99 | open | matched integer pair given |
| 105 | open | matched integer pair given |

Seven previously open lengths are settled affirmatively. The file also contains matched
integer pairs of lengths `9, 15, 21, 27, 33, 39`, which the live source already records
as existing; these serve as agreement checks.

`sequences/matched_integer_pairs.json` holds, for each `n`, the full integer sequences
`k` (length `n`) and `k_prime` (length `n-1`).

## Verification

```
python3 verify_matched_integer_pairs.py
```

The script re-checks (I1)-(I5) exactly over the integers and over `Z_n` for every pair in
the data file, and additionally runs fail-closed mutation tests (each perturbed pair must
be rejected). It prints `[VERIFY PASS]` and exits 0 only if every check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T22:42:16Z`
- **Strongest Prior Published Record Checked:** Mohammad Javaheri, 'R-harmonious groups' (TeX title: 'On groups with an adjacent product property'), arXiv:2512.08830v2 (submitted 2025-12-09, v2 revised 2026-11-10), https://arxiv.org/abs/2512.08830 (Theorem 3.4 settles odd n >= 5 with 3 not dividing n and n = 9, 21 mod 36; Appendix A settles n = 15, 27, 33, 39; Conjecture 5.4 explicitly leaves open n = 3 mod 12 with n >= 51 and n = 33 mod 36 with n >= 69, i.e. n = 51, 63, 69, 75, 87, 99, 105, 111, ...).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2512.08830
  - https://arxiv.org/abs/2512.08830v2
  - https://arxiv.org/e-print/2512.08830v2
  - https://export.arxiv.org/api/query?search_query=all:%22R-harmonious%22+OR+all:%22matched+integer+pair%22+OR+all:%22harmoniously+matched%22&max_results=20&sortBy=submittedDate&sortOrder=descending
  - https://export.arxiv.org/api/query?search_query=au:Javaheri&max_results=10&sortBy=submittedDate&sortOrder=descending
  - https://export.arxiv.org/api/query?search_query=all:%22harmonious+sequence%22+OR+all:%22harmonious+group%22&max_results=15&sortBy=submittedDate&sortOrder=descending
<!-- VERIFYHASH_PRIOR_ART_END -->
