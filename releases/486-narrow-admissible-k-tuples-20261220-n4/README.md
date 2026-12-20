# New Narrowest Admissible k-Tuple Records H(k) (4 MIT/Polymath8 OEIS A008407 Improvements, k=2137..2140)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25454947.svg)](https://doi.org/10.5281/zenodo.25454947)

## Summary

This release provides **4** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2137` | `18,264` | **`18,262`** | **`-2`** | `5d08866bc8a73807...` |
| `2138` | `18,270` | **`18,268`** | **`-2`** | `8ee3df9484246d33...` |
| `2139` | `18,284` | **`18,280`** | **`-4`** | `35d7bfafb9782d1a...` |
| `2140` | `18,290` | **`18,286`** | **`-4`** | `8514c6355f2d5b9c...` |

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
