# New Narrowest Admissible k-Tuple Records H(k) (9 MIT/Polymath8 OEIS A008407 Improvements, k=2485..3656)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25450950.svg)](https://doi.org/10.5281/zenodo.25450950)

## Summary

This release provides **9** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2485` | `21,642` | **`21,640`** | **`-2`** | `3318be6e998d358b...` |
| `2664` | `23,342` | **`23,340`** | **`-2`** | `c7b558b55fb01a5f...` |
| `3646` | `33,030` | **`33,024`** | **`-6`** | `c2ae3783667d3122...` |
| `3647` | `33,040` | **`33,036`** | **`-4`** | `d11ca1eac32fda7d...` |
| `3652` | `33,078` | **`33,076`** | **`-2`** | `e5ef890b4df44ba7...` |
| `3653` | `33,096` | **`33,084`** | **`-12`** | `1420418fb60fd4d3...` |
| `3654` | `33,106` | **`33,102`** | **`-4`** | `e68084573313a879...` |
| `3655` | `33,118` | **`33,112`** | **`-6`** | `fb33a94e1524166d...` |
| `3656` | `33,126` | **`33,124`** | **`-2`** | `ad7b70eba77c1e2e...` |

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
