# New Narrowest Admissible k-Tuple Records H(k) (4 MIT/Polymath8 OEIS A008407 Improvements, k=4136..4139)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25462574.svg)](https://doi.org/10.5281/zenodo.25462574)

## Summary

This release provides **4** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `4136` | `37,974` | **`37,970`** | **`-4`** | `b74954bc58acb101...` |
| `4137` | `37,982` | **`37,980`** | **`-2`** | `8b790d99de6f5f55...` |
| `4138` | `37,996` | **`37,982`** | **`-14`** | `f1a5c9fbd0b479f4...` |
| `4139` | `38,006` | **`38,004`** | **`-2`** | `72e1d63cc0fdf83d...` |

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
