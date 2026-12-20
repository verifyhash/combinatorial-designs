# New Narrowest Admissible k-Tuple Records H(k) (8 MIT/Polymath8 OEIS A008407 Improvements, k=1974..3957)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25440267.svg)](https://doi.org/10.5281/zenodo.25440267)

## Summary

This release provides **8** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `1974` | `16,742` | **`16,740`** | **`-2`** | `c37f77c78a757e25...` |
| `1976` | `16,764` | **`16,760`** | **`-4`** | `055d1735d8854d67...` |
| `3059` | `27,232` | **`27,228`** | **`-4`** | `5c5f3e5350c5c9f1...` |
| `3665` | `33,216` | **`33,204`** | **`-12`** | `fa947c2707603346...` |
| `3954` | `36,158` | **`36,156`** | **`-2`** | `255183cc054de588...` |
| `3955` | `36,168` | **`36,162`** | **`-6`** | `363e154ca8dae479...` |
| `3956` | `36,180` | **`36,170`** | **`-10`** | `adbcf7c3d067f4c9...` |
| `3957` | `36,190` | **`36,180`** | **`-10`** | `cfe51764ca671005...` |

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
