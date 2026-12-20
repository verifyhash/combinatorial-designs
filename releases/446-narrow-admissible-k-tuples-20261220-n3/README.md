# New Narrowest Admissible k-Tuple Records H(k) (3 MIT/Polymath8 OEIS A008407 Improvements, k=2850..2964)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25441058.svg)](https://doi.org/10.5281/zenodo.25441058)

## Summary

This release provides **3** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2850` | `25,156` | **`25,154`** | **`-2`** | `4eb4303d104f10ff...` |
| `2852` | `25,176` | **`25,170`** | **`-6`** | `d1cca17a49d8148f...` |
| `2964` | `26,258` | **`26,250`** | **`-8`** | `65bec02977d7e0c1...` |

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
