# New Narrowest Admissible k-Tuple Records H(k) (12 MIT/Polymath8 OEIS A008407 Improvements, k=3416..4112)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25444987.svg)](https://doi.org/10.5281/zenodo.25444987)

## Summary

This release provides **12** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3416` | `30,714` | **`30,710`** | **`-4`** | `76ad33944f728565...` |
| `3417` | `30,726` | **`30,714`** | **`-12`** | `b04dd3eb6d250770...` |
| `3420` | `30,750` | **`30,744`** | **`-6`** | `71886f72aa63a163...` |
| `3421` | `30,754` | **`30,750`** | **`-4`** | `9ead217597ccd72a...` |
| `3422` | `30,762` | **`30,754`** | **`-8`** | `cf7cf312797ff18c...` |
| `3423` | `30,774` | **`30,762`** | **`-12`** | `0bcc8debc08f9cf4...` |
| `3425` | `30,792` | **`30,788`** | **`-4`** | `8d975fa532feded1...` |
| `3426` | `30,810` | **`30,792`** | **`-18`** | `5adf0c2c3e13af52...` |
| `3427` | `30,814` | **`30,810`** | **`-4`** | `e5b1c12cd2d5b9e5...` |
| `3428` | `30,822` | **`30,814`** | **`-8`** | `a564da2b639266b8...` |
| `3429` | `30,826` | **`30,822`** | **`-4`** | `982973a29826b581...` |
| `4112` | `37,726` | **`37,724`** | **`-2`** | `47199d3e2f7d0fb9...` |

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
