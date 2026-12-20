# New Narrowest Admissible k-Tuple Records H(k) (7 MIT/Polymath8 OEIS A008407 Improvements, k=2321..3622)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25454901.svg)](https://doi.org/10.5281/zenodo.25454901)

## Summary

This release provides **7** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2321` | `20,050` | **`20,046`** | **`-4`** | `1cb6b2cbb2e93cd9...` |
| `2322` | `20,058` | **`20,056`** | **`-2`** | `87728c90221bc3fa...` |
| `3617` | `32,734` | **`32,732`** | **`-2`** | `2fbadda818614541...` |
| `3619` | `32,760` | **`32,748`** | **`-12`** | `02cdcc1f511a6e91...` |
| `3620` | `32,766` | **`32,760`** | **`-6`** | `24b3245cdfb29293...` |
| `3621` | `32,776` | **`32,772`** | **`-4`** | `e90864da941f8dc0...` |
| `3622` | `32,782` | **`32,778`** | **`-4`** | `d74b5f8e7ee8d952...` |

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
