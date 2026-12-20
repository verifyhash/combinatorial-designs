# New Narrowest Admissible k-Tuple Records H(k) (4 MIT/Polymath8 OEIS A008407 Improvements, k=3166..3360)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25453118.svg)](https://doi.org/10.5281/zenodo.25453118)

## Summary

This release provides **4** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3166` | `28,238` | **`28,236`** | **`-2`** | `4cc189057e80e719...` |
| `3167` | `28,244` | **`28,242`** | **`-2`** | `72f53cf56f505f47...` |
| `3174` | `28,314` | **`28,312`** | **`-2`** | `f91789a1baa3b6c4...` |
| `3360` | `30,138` | **`30,136`** | **`-2`** | `1f3bcbc560eebe4e...` |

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
