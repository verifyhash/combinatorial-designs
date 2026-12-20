# New Narrowest Admissible k-Tuple Records H(k) (5 MIT/Polymath8 OEIS A008407 Improvements, k=3368..4958)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25457609.svg)](https://doi.org/10.5281/zenodo.25457609)

## Summary

This release provides **5** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `3368` | `30,226` | **`30,224`** | **`-2`** | `f00cefe569db9f96...` |
| `3369` | `30,240` | **`30,236`** | **`-4`** | `cf9ca5db0e55775f...` |
| `3370` | `30,252` | **`30,246`** | **`-6`** | `71bbf427a4caddd9...` |
| `3371` | `30,264` | **`30,262`** | **`-2`** | `af10130d1c34898f...` |
| `4958` | `46,366` | **`46,364`** | **`-2`** | `c93f267c77c8c18e...` |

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
