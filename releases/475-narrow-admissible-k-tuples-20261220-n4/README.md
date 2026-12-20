# New Narrowest Admissible k-Tuple Records H(k) (4 MIT/Polymath8 OEIS A008407 Improvements, k=3059..3473)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25450004.svg)](https://doi.org/10.5281/zenodo.25450004)

## Summary

This release provides **4** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3059` | `27,232` | **`27,226`** | **`-6`** | `b048b9faab31d807...` |
| `3060` | `27,240` | **`27,234`** | **`-6`** | `6ff881700d083f55...` |
| `3472` | `31,286` | **`31,278`** | **`-8`** | `de0e1b7f90220035...` |
| `3473` | `31,298` | **`31,290`** | **`-8`** | `c466d3b2da02ad19...` |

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
