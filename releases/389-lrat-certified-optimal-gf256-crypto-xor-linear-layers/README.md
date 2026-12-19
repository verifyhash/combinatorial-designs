# LRAT-Certified Exact Optimal 2-Input XOR Circuits for Five 8x8 Cryptographic GF(2^8) Linear Layers (AES, Grostl, Whirlpool, Twofish)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25412598.svg)](https://doi.org/10.5281/zenodo.25412598)

## Summary

This release provides **five provably optimal 2-input XOR (`s-XOR`) circuits** for standard `8 × 8` cryptographic `GF(2^8)` constant-multiplication linear layers, each accompanied by both:
1. An explicit straight-line program (`.slp`) verified exhaustively over all `256` inputs with mutation control, and
2. A standalone machine-checkable **LRAT UNSAT certificate** (`.cnf.gz` + `.lrat.gz`) formally proving that no `(k - 1)`-gate circuit exists within the stated depth scope.

| Target | Standard Matrix | Proven Optimal XOR Count | Scope | Impossibility Proof (`k - 1`) | Circuit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `aes_gf256_x09` | FIPS 197 §5.3.3 AES InvMixColumns (×0x09 mod 0x11b) | **12 XOR** | depth ≤ 2 | `11` UNSAT (69,771 LRAT steps) | `circuits/aes_gf256_x09_opt12.slp` |
| `grostl_x05` | Grøstl MDS (×0x05 mod 0x11b) | **10 XOR** | unbounded depth | `9` UNSAT (66,348 LRAT steps) | `circuits/grostl_x05_opt10.slp` |
| `whirlpool_x05` | Whirlpool MDS (×0x05 mod 0x11d) | **10 XOR** | depth ≤ 2 | `9` UNSAT (33,613 LRAT steps) | `circuits/whirlpool_x05_opt10.slp` |
| `twofish_x5b` | Twofish MDS (×0x5B mod 0x169) | **10 XOR** | depth ≤ 2 | `9` UNSAT (24,264 LRAT steps) | `circuits/twofish_x5b_opt10.slp` |
| `aes_gf256_x03` | FIPS 197 §5.1.3 AES MixColumns (×0x03 mod 0x11b) | **9 XOR** | unbounded depth | `8` UNSAT (12,986 LRAT steps) | `circuits/aes_gf256_x03_opt9.slp` |

### Highlight: AES InvMixColumns `×0x09` at Depth ≤ 2
For FIPS 197 §5.3.3 `×0x09` over `GF(2^8)/(x^8 + x^4 + x^3 + x + 1)`, this release achieves **12 XOR gates at depth 2** (improving upon previously published `13@2` constructions) and supplies a **69,771-step LRAT UNSAT proof** certifying that `11` XOR gates at depth ≤ 2 is impossible.

## Independent Verification

Run the included zero-dependency Python 3 verifier to check every `.slp` circuit (exhaustive `256/256` truth table + last-gate mutation control) and replay every LRAT UNSAT proof from DIMACS CNF to the empty clause `[]`:

```bash
python3 verify_xor_lrat_opt.py
sha256sum -c SHA256SUMS
```

## License

MIT License. Copyright (c) 2026 VerifyHash.
