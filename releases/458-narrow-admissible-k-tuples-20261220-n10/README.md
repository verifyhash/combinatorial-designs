# New Narrowest Admissible k-Tuple Records H(k) (10 MIT/Polymath8 OEIS A008407 Improvements, k=2865..4660)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25443137.svg)](https://doi.org/10.5281/zenodo.25443137)

## Summary

This release provides **10** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2865` | `25,300` | **`25,296`** | **`-4`** | `9746919f064b357d...` |
| `3567` | `32,244` | **`32,238`** | **`-6`** | `7130c5186866814c...` |
| `3568` | `32,252` | **`32,250`** | **`-2`** | `9b799196a33d911c...` |
| `3569` | `32,262` | **`32,256`** | **`-6`** | `dfb3ba176b110d65...` |
| `3570` | `32,270` | **`32,268`** | **`-2`** | `20a04d6241f21466...` |
| `4280` | `39,468` | **`39,466`** | **`-2`** | `1567cc0d884461bb...` |
| `4649` | `43,232` | **`43,228`** | **`-4`** | `91ce42faf0eabf69...` |
| `4650` | `43,242` | **`43,236`** | **`-6`** | `4e9716f874d780ca...` |
| `4651` | `43,260` | **`43,246`** | **`-14`** | `b79037dfd0242c77...` |
| `4660` | `43,352` | **`43,350`** | **`-2`** | `b270f7afdb2892b8...` |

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
