# New Narrowest Admissible k-Tuple Records H(k) (5 MIT/Polymath8 OEIS A008407 Improvements, k=2969..3459)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25444727.svg)](https://doi.org/10.5281/zenodo.25444727)

## Summary

This release provides **5** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2969` | `26,314` | **`26,312`** | **`-2`** | `b4faf54b2d058f00...` |
| `2970` | `26,322` | **`26,316`** | **`-6`** | `da8ba4f4942e2d33...` |
| `3452` | `31,068` | **`31,062`** | **`-6`** | `75d66b6fdd1c7b5a...` |
| `3453` | `31,080` | **`31,070`** | **`-10`** | `5abd89177d64da40...` |
| `3459` | `31,162` | **`31,160`** | **`-2`** | `9e61593026c71355...` |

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
