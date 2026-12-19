# Improved Covering Design Upper Bounds: C(38,16,3)<=25, C(43,18,3)<=26, C(50,21,3)<=25, C(52,23,3)<=22

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25421448.svg)](https://doi.org/10.5281/zenodo.25421448)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(38, 16, 3)` | `[22, 26]` | **`[22, 25]`** (`-1`) | `8,436` | LJCR | `designs/C_38_16_3_M25.txt` |
| `C(43, 18, 3)` | `[22, 27]` | **`[22, 26]`** (`-1`) | `12,341` | LJCR | `designs/C_43_18_3_M26.txt` |
| `C(50, 21, 3)` | `[22, 26]` | **`[22, 25]`** (`-1`) | `19,600` | LJCR | `designs/C_50_21_3_M25.txt` |
| `C(52, 23, 3)` | `[19, 23]` | **`[19, 22]`** (`-1`) | `22,100` | ['23', 'Private tools', 'Jan de Heer and Steve Muir', '2011-10-31 09:26:21'] | `designs/C_52_23_3_M22.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
