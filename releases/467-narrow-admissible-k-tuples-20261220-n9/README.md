# New Narrowest Admissible k-Tuple Records H(k) (9 MIT/Polymath8 OEIS A008407 Improvements, k=4093..4875)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25446772.svg)](https://doi.org/10.5281/zenodo.25446772)

## Summary

This release provides **9** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `4093` | `37,550` | **`37,542`** | **`-8`** | `0777dc2894a291f2...` |
| `4861` | `45,376` | **`45,372`** | **`-4`** | `4731f471ebc3dc62...` |
| `4862` | `45,386` | **`45,382`** | **`-4`** | `11618ede21752c58...` |
| `4868` | `45,458` | **`45,456`** | **`-2`** | `bce6148782d2a1a8...` |
| `4870` | `45,478` | **`45,476`** | **`-2`** | `7c04e63823f5a290...` |
| `4871` | `45,486` | **`45,480`** | **`-6`** | `a9319d41e55ec1b3...` |
| `4872` | `45,490` | **`45,486`** | **`-4`** | `bc1686af42a641ec...` |
| `4873` | `45,496` | **`45,492`** | **`-4`** | `8b84b46fef0273cb...` |
| `4875` | `45,516` | **`45,512`** | **`-4`** | `ef2d281055603e3c...` |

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
