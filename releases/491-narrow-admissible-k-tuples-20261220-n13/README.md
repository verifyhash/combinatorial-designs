# New Narrowest Admissible k-Tuple Records H(k) (13 MIT/Polymath8 OEIS A008407 Improvements, k=3465..4642)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25461119.svg)](https://doi.org/10.5281/zenodo.25461119)

## Summary

This release provides **13** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3465` | `31,218` | **`31,214`** | **`-4`** | `991d3e5c29a3c2c8...` |
| `4629` | `43,026` | **`43,024`** | **`-2`** | `4d94d7143072c7a5...` |
| `4632` | `43,056` | **`43,054`** | **`-2`** | `3dbf5a764521d1c9...` |
| `4633` | `43,064` | **`43,062`** | **`-2`** | `baf713b06254a430...` |
| `4634` | `43,076` | **`43,074`** | **`-2`** | `880ec1fed69d7a12...` |
| `4635` | `43,088` | **`43,080`** | **`-8`** | `7fdc9cbe3e3cea11...` |
| `4636` | `43,100` | **`43,088`** | **`-12`** | `d031ce76306cf6be...` |
| `4637` | `43,112` | **`43,104`** | **`-8`** | `27a94a80b6adb2d1...` |
| `4638` | `43,126` | **`43,112`** | **`-14`** | `0098bb181e7ef191...` |
| `4639` | `43,140` | **`43,134`** | **`-6`** | `223d1aded41749e7...` |
| `4640` | `43,146` | **`43,140`** | **`-6`** | `66b809ae3a228703...` |
| `4641` | `43,158` | **`43,152`** | **`-6`** | `c7ca159be021a1cd...` |
| `4642` | `43,166` | **`43,160`** | **`-6`** | `374dd4fc11706975...` |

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
