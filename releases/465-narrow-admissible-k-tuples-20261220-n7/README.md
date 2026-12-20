# New Narrowest Admissible k-Tuple Records H(k) (7 MIT/Polymath8 OEIS A008407 Improvements, k=4002..4162)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25446056.svg)](https://doi.org/10.5281/zenodo.25446056)

## Summary

This release provides **7** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `4002` | `36,644` | **`36,642`** | **`-2`** | `5bb5b9bca81d31a3...` |
| `4003` | `36,652` | **`36,648`** | **`-4`** | `f9d6305034371718...` |
| `4006` | `36,672` | **`36,670`** | **`-2`** | `06295df680c67db7...` |
| `4007` | `36,682` | **`36,676`** | **`-6`** | `3b4f3dcee58d5afb...` |
| `4008` | `36,694` | **`36,682`** | **`-12`** | `037d9cd58f4044d1...` |
| `4161` | `38,250` | **`38,248`** | **`-2`** | `2e9db498328c96c8...` |
| `4162` | `38,264` | **`38,256`** | **`-8`** | `94d663ed937e7c92...` |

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
