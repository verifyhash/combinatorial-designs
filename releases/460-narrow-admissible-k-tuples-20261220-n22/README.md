# New Narrowest Admissible k-Tuple Records H(k) (22 MIT/Polymath8 OEIS A008407 Improvements, k=2912..4094)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25444040.svg)](https://doi.org/10.5281/zenodo.25444040)

## Summary

This release provides **22** machine-verified explicit narrow admissible `k`-tuples (`OEIS A008407`, `H(k)`) that strictly improve the published upper bounds in the MIT / Polymath8 Narrow Admissible Tuples database (`https://math.mit.edu/~primegaps/`).

A finite set of `k` integers `0 = h_0 < h_1 < ... < h_{k-1} = H` is *admissible* if for every prime `p`, the residues `{h_i mod p}` do not cover all `p` residue classes modulo `p`.

| `k` | Previous MIT Bound | **New Record `H(k) <=`** | **Reduction** | Tuple SHA-256 |
| ---: | ---: | ---: | :---: | --- |
| `2912` | `25,748` | **`25,746`** | **`-2`** | `f991552d63a72c6c...` |
| `2913` | `25,758` | **`25,748`** | **`-10`** | `48fe38e2ad594431...` |
| `2914` | `25,770` | **`25,766`** | **`-4`** | `561ef4e686c6c15b...` |
| `2915` | `25,778` | **`25,772`** | **`-6`** | `2563fea63b29c5c9...` |
| `2916` | `25,788` | **`25,778`** | **`-10`** | `4e4e1f8a6f6c09c8...` |
| `2917` | `25,794` | **`25,788`** | **`-6`** | `760d81fa50446c40...` |
| `2918` | `25,802` | **`25,800`** | **`-2`** | `14a08f206eb755cc...` |
| `2919` | `25,820` | **`25,802`** | **`-18`** | `7886c044a5459b54...` |
| `2920` | `25,832` | **`25,820`** | **`-12`** | `06b8e08990ef9e02...` |
| `2921` | `25,842` | **`25,832`** | **`-10`** | `f38412436160eccd...` |
| `2922` | `25,850` | **`25,848`** | **`-2`** | `f947cc859c3ec834...` |
| `2934` | `25,970` | **`25,962`** | **`-8`** | `e95840589202d2c0...` |
| `2935` | `25,980` | **`25,978`** | **`-2`** | `ef652991128c650a...` |
| `2940` | `26,030` | **`26,028`** | **`-2`** | `95cd2a7d890c4719...` |
| `3831` | `34,872` | **`34,870`** | **`-2`** | `82a2c832da8f8ae7...` |
| `4088` | `37,492` | **`37,490`** | **`-2`** | `bfc84ab710e107c4...` |
| `4089` | `37,510` | **`37,508`** | **`-2`** | `688229c9500eb625...` |
| `4090` | `37,516` | **`37,512`** | **`-4`** | `ea37a741534758a7...` |
| `4091` | `37,528` | **`37,520`** | **`-8`** | `fb9c4ce65b08ccb7...` |
| `4092` | `37,536` | **`37,524`** | **`-12`** | `c80b54447aeeca9c...` |
| `4093` | `37,550` | **`37,544`** | **`-6`** | `3f5acfffb8ae57a5...` |
| `4094` | `37,554` | **`37,548`** | **`-6`** | `f4b79b6c1ed00ca0...` |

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
