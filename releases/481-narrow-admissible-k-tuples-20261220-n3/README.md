# New Narrowest Admissible k-Tuple Records H(k) (3 MIT/Polymath8 OEIS A008407 Improvements, k=3160..3665)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25452917.svg)](https://doi.org/10.5281/zenodo.25452917)

## Summary

This release provides **3** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3160` | `28,176` | **`28,172`** | **`-4`** | `9de6a2ab6898147f...` |
| `3663` | `33,184` | **`33,180`** | **`-4`** | `72d5736d8dae67d3...` |
| `3665` | `33,216` | **`33,196`** | **`-20`** | `2cc7ba81f0dba77e...` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_admissible_tuples.py
sha256sum -c SHA256SUMS
```

For every tuple `H(k) <= w`, `verify_admissible_tuples.py` deterministically verifies:
1. Exact cardinality `k`, strict monotonicity `0 = h_0 < h_1 < ... < h_{k-1} = w`, and SHA-256 integrity.
2. Exact admissibility modulo **every prime `p <= k`** via a deterministic Sieve of Eratosthenes (every prime `p > k` trivially omits at least `p - k >= 1` residue class).
3. A mandatory negative mutation control confirming inadmissible tuples are rejected.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
