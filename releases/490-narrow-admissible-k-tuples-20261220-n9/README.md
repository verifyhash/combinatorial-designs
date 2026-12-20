# New Narrowest Admissible k-Tuple Records H(k) (9 MIT/Polymath8 OEIS A008407 Improvements, k=3464..4261)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25460437.svg)](https://doi.org/10.5281/zenodo.25460437)

## Summary

This release provides **9** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3464` | `31,210` | **`31,206`** | **`-4`** | `4e75bd995332c4a2...` |
| `4160` | `38,236` | **`38,234`** | **`-2`** | `6ea8c3abd3724550...` |
| `4161` | `38,250` | **`38,244`** | **`-6`** | `f515d63c8be40d08...` |
| `4165` | `38,304` | **`38,288`** | **`-16`** | `282681b4cf01efc0...` |
| `4166` | `38,318` | **`38,312`** | **`-6`** | `864115d727246f48...` |
| `4176` | `38,414` | **`38,412`** | **`-2`** | `70bd51191364fd0b...` |
| `4254` | `39,198` | **`39,196`** | **`-2`** | `39b67ed2d2481d09...` |
| `4260` | `39,262` | **`39,258`** | **`-4`** | `ab7cd948e2ff93a6...` |
| `4261` | `39,270` | **`39,264`** | **`-6`** | `086edb7ced88e01d...` |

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
