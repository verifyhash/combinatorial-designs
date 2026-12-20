# New Narrowest Admissible k-Tuple Records H(k) (5 MIT/Polymath8 OEIS A008407 Improvements, k=2527..2531)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25438884.svg)](https://doi.org/10.5281/zenodo.25438884)

## Summary

This release provides **5** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2527` | `22,054` | **`22,050`** | **`-4`** | `a3012a951d2ac683...` |
| `2528` | `22,070` | **`22,066`** | **`-4`** | `41e677eb67d4fe2b...` |
| `2529` | `22,078` | **`22,076`** | **`-2`** | `90a485245a5c54ba...` |
| `2530` | `22,088` | **`22,082`** | **`-6`** | `e6296937c6d179a5...` |
| `2531` | `22,098` | **`22,094`** | **`-4`** | `02ad3eb01a118285...` |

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
