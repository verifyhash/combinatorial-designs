# Improved Covering Design Upper Bounds: C(86,15,2)<=41, C(87,15,2)<=41

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25429355.svg)](https://doi.org/10.5281/zenodo.25429355)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(86, 15, 2)` | `[41, 42]` | **`[41, 41]`** (`-1`) | `3,655` | ['42', 'Private tools', 'Jan de Heer and Steve Muir', '2011-03-16 02:39:51'] | `designs/C_86_15_2_M41.txt` |
| `C(87, 15, 2)` | `[41, 42]` | **`[41, 41]`** (`-1`) | `3,741` | ['42', 'LJCR record', 'Franco Atzeni', '2024-11-12 12:08:01'] | `designs/C_87_15_2_M41.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
