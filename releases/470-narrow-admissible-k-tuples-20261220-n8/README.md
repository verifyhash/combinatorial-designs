# New Narrowest Admissible k-Tuple Records H(k) (8 MIT/Polymath8 OEIS A008407 Improvements, k=3430..4033)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25447188.svg)](https://doi.org/10.5281/zenodo.25447188)

## Summary

This release provides **8** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3430` | `30,832` | **`30,826`** | **`-6`** | `e66cc2a0d0e9824e...` |
| `3431` | `30,846` | **`30,832`** | **`-14`** | `33052bf01fd347f5...` |
| `4026` | `36,866` | **`36,860`** | **`-6`** | `8e610a78b77d0ff2...` |
| `4029` | `36,888` | **`36,882`** | **`-6`** | `e2dc292226e07596...` |
| `4030` | `36,898` | **`36,890`** | **`-8`** | `0f54986c336defc8...` |
| `4031` | `36,916` | **`36,900`** | **`-16`** | `94e08e8055705349...` |
| `4032` | `36,928` | **`36,916`** | **`-12`** | `54edb720a12cc7c6...` |
| `4033` | `36,936` | **`36,928`** | **`-8`** | `26e8a0162d18a5bb...` |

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
