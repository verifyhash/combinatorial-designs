# Matched integer pairs of length n for all odd n <= 123

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25308776.svg)](https://doi.org/10.5281/zenodo.25308776)

## Definition

Let `n >= 3` be odd. A pair of integer sequences `k_0, k_1, ..., k_{n-1}` and
`k'_1, ..., k'_{n-1}` is a **matched integer pair of length n** if:

- **(I1)** `k_0, ..., k_{n-1}` are distinct modulo `n`, and the cyclic sums
  `k_0+k_1, k_1+k_2, ..., k_{n-1}+k_0` are distinct modulo `n`;
- **(I2)** `k_0 + k_1 + ... + k_{n-1} = 0` (as integers);
- **(I3)** the unique term `k_s` divisible by `n` is equal to `0`;
- **(I4)** `k'_1, ..., k'_{n-1}` is an ordering of the terms `k_r`, `r != s`, with
  `k'_1 = k_0` and `k'_{n-1} = k_{n-1}`;
- **(I5)** as multisets of **integers**,
  `{{ k_r + k_{r+1} : 0 <= r <= n-1 }} = {{0}} u {{ k'_i + k'_{i+1} : 1 <= i <= n-1 }}`,
  where `k_n = k_0` and `k'_n = k'_1`.

Existence of such a pair for every odd `n >= 5` is Conjecture 6.5 of
arXiv:2512.08830v2 ("R-harmonious groups"), where matched integer pairs of
length `n` are used (cyclic lifting) to show that a group with a normal subgroup
of odd order and cyclic quotient of order `n` is harmoniously matched, hence
R-harmonious.

## Prior art (live source, retrieved 2026-12-16 UTC)

arXiv:2512.08830v2, Section 6 and Appendix A: by Theorem 3.4 the conjecture is
open exactly for

- `n == 3 (mod 12)` with `n >= 51`, and
- `n == 33 (mod 36)` with `n >= 69`.

Appendix A of that paper lists explicit matched integer pairs only for
`n = 15, 27, 33, 39`. No pair is given there for any `n >= 51`, so Conjecture 6.5
was verified only for odd `n < 51`.

## New result

This dataset contains explicit, exactly verified matched integer pairs for

```
n = 15, 27, 33, 39, 51, 63, 69, 75, 87, 99, 105, 111, 123
```

The nine lengths `n = 51, 63, 69, 75, 87, 99, 105, 111, 123` are precisely the
lengths left open by Theorem 3.4 in the range `n <= 123`. Together with
Theorem 3.4 of the live source (which covers every other odd `n`), this
establishes:

> **Conjecture 6.5 holds for every odd `n <= 123`.**

| | live prior art | this dataset |
|---|---|---|
| explicit pairs given | `n = 15, 27, 33, 39` | `n = 15, 27, 33, 39, 51, 63, 69, 75, 87, 99, 105, 111, 123` |
| conjecture verified for all odd `n <=` | `49` | `123` |

The pairs for `n = 15, 27, 33, 39` are included as independent reproductions of
the published cases and serve as verification oracles.

## Data

`sequences/matched_integer_pairs.json` — a JSON object keyed by `n`; each value
has `"k"` (the `n` integers `k_0, ..., k_{n-1}`) and `"k_prime"` (the `n-1`
integers `k'_1, ..., k'_{n-1}`).

## Verification

```
python3 verify_matched_integer_pairs.py
```

Exits `0` and prints `[VERIFY PASS]` only if every stored pair satisfies
(I1)-(I5) exactly, using standard-library exact integer arithmetic (no floating
point, no external dependencies). The script also runs fail-closed mutation
tests: five perturbed pairs (shifting two terms by `n`, swapping two terms of
`k`, swapping two terms of `k'`, breaking `(I2)`, reversing `k'`) must all be
rejected.

## Live source

<https://arxiv.org/abs/2512.08830> (v2), retrieved 2026-12-16 UTC.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T23:00:16Z`
- **Strongest Prior Published Record Checked:** Mohammad Javaheri, 'R-harmonious groups' (TeX title: 'On groups with an adjacent product property'), arXiv:2512.08830v2 (revised 2026-11-10), https://arxiv.org/abs/2512.08830 and https://arxiv.org/src/2512.08830 — Theorem 3.4 covers all odd n >= 5 except n == 3 (mod 12) and n == 33 (mod 36), and Appendix A gives explicit matched integer pairs only for n = 15, 27, 33, 39, verifying Conjecture 6.5 only for odd 5 <= n <= 49 (explicitly leaving n == 3 mod 12 with n >= 51 and n == 33 mod 36 with n >= 69 open).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2512.08830
  - https://arxiv.org/abs/2512.08830v2
  - https://arxiv.org/src/2512.08830
  - https://export.arxiv.org/api/query?search_query=au:Javaheri+AND+all:harmonious&sortBy=submittedDate&sortOrder=descending&max_results=10
  - https://export.arxiv.org/api/query?search_query=all:%22R-harmonious%22+OR+all:%22matched+integer+pair%22+OR+all:%22harmoniously+matched%22&sortBy=submittedDate&sortOrder=descending&max_results=20
  - https://api.openalex.org/works?search=2512.08830+R-harmonious
  - https://api.openalex.org/works?search=%22matched+integer+pair%22
<!-- VERIFYHASH_PRIOR_ART_END -->
