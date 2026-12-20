# New Narrowest Admissible k-Tuple Records H(k) (5 MIT/Polymath8 OEIS A008407 Improvements, k=3457..3461)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25447143.svg)](https://doi.org/10.5281/zenodo.25447143)

## Summary

This release provides **5** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3457` | `31,140` | **`31,132`** | **`-8`** | `f1d9c960b63286e6...` |
| `3458` | `31,148` | **`31,146`** | **`-2`** | `4386af24eb586ce0...` |
| `3459` | `31,162` | **`31,150`** | **`-12`** | `f8312fc07d6b3872...` |
| `3460` | `31,172` | **`31,164`** | **`-8`** | `8af8c16552b46a86...` |
| `3461` | `31,180` | **`31,174`** | **`-6`** | `ecb4966dafb48889...` |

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
