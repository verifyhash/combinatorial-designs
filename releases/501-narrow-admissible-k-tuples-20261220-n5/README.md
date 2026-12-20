# New Narrowest Admissible k-Tuple Records H(k) (5 MIT/Polymath8 OEIS A008407 Improvements, k=4188..4194)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25466661.svg)](https://doi.org/10.5281/zenodo.25466661)

## Summary

This release provides **5** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `4188` | `38,530` | **`38,528`** | **`-2`** | `7f968fd6b18adb61...` |
| `4189` | `38,536` | **`38,534`** | **`-2`** | `df875bd406703159...` |
| `4191` | `38,554` | **`38,550`** | **`-4`** | `28e3047ccf5e4eb5...` |
| `4192` | `38,568` | **`38,562`** | **`-6`** | `1f36ec5c593292e1...` |
| `4194` | `38,584` | **`38,580`** | **`-4`** | `9b5b7efa9da78cf4...` |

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
