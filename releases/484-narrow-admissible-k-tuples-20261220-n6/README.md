# New Narrowest Admissible k-Tuple Records H(k) (6 MIT/Polymath8 OEIS A008407 Improvements, k=2321..3218)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25454265.svg)](https://doi.org/10.5281/zenodo.25454265)

## Summary

This release provides **6** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2321` | `20,050` | **`20,048`** | **`-2`** | `62c3381c887dca1a...` |
| `3096` | `27,566` | **`27,562`** | **`-4`** | `1fefc8ad2e613403...` |
| `3097` | `27,574` | **`27,570`** | **`-4`** | `a1261de20c2b6b58...` |
| `3098` | `27,580` | **`27,574`** | **`-6`** | `7d3ebf0ee4f87dd5...` |
| `3099` | `27,588` | **`27,582`** | **`-6`** | `0401aeb11dfb8a2f...` |
| `3218` | `28,742` | **`28,740`** | **`-2`** | `7572b82d99e006ab...` |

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
