# New Narrowest Admissible k-Tuple Records H(k) (6 MIT/Polymath8 OEIS A008407 Improvements, k=2404..2530)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25465952.svg)](https://doi.org/10.5281/zenodo.25465952)

## Summary

This release provides **6** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2404` | `20,852` | **`20,850`** | **`-2`** | `cd09c0919b586a00...` |
| `2405` | `20,866` | **`20,864`** | **`-2`** | `870beca0220ed1aa...` |
| `2526` | `22,042` | **`22,040`** | **`-2`** | `c121d137dc1dd3d1...` |
| `2528` | `22,070` | **`22,064`** | **`-6`** | `4119e4f70e140de6...` |
| `2529` | `22,078` | **`22,074`** | **`-4`** | `d0b9339b77c7c0da...` |
| `2530` | `22,088` | **`22,080`** | **`-8`** | `2a9c09eff25ddda9...` |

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
