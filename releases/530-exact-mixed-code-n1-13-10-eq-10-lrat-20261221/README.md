# Exact Determination N(1, 13, 10) = 10 for Mixed Binary/Ternary Codes (Pure-RUP LRAT Proof)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25508228.svg)](https://doi.org/10.5281/zenodo.25508228)

We permanently resolve the open interval `N(1, 13, 10) in [10, 12]` (Brouwer–Hämäläinen–Östergård–Sloane 1998, `23codes.html`) by proving:

**`N(1, 13, 10) = 10`**

## Proof Structure

1. **Lower bound (`N(1, 13, 10) >= 10`):** Explicit `(1, 13; 10, 10)` equidistant code in `witness_N1_13_10_M10.txt`.
2. **Exact Plotkin equality (`slack = 0` at `M = 11`):** Any `(1, 13; 11, 10)` code must achieve `sum d = 550` with exact binary counts `(6, 5)`, exact ternary column counts `{4, 4, 3}`, exact pairwise distance `10`, and minority-symbol hit counts `h_i = 4` (`b=0`) and `h_j = 3` (`b=1`). Disproving `M = 11` also immediately rules out `M = 12`.
3. **Complete canonical symmetry reduction:** Exactly `74` non-isomorphic binary-`1` submatrices `C_1` yield `4,040` raw `(C_1, mu)` configurations and **`1,164` unique canonical cases** under `S_5 x S_13 x (S_3)^13` (`canonical_cases.json`).
4. **Pure-RUP `LRAT` certification (`1,164 / 1,164`):** `1,140` trimmed pure-RUP `LRAT` proofs (`470,804` verified pure-RUP steps, `0` RAT steps, `0` deletions) plus `24` trivial pigeonhole UNSAT cases, bundled in `proofs_lrat.tar.xz` (`20 MB`).

## Zero-Dependency Independent Verification

Run the standalone Python 3.10+ verifier (stdlib only, ~2.5 min end-to-end):

```bash
python3 verify_n1_13_10.py
```

The verifier independently re-checks the `M = 10` witness, re-enumerates all `1,164` canonical `(C_1, mu)` cases, regenerates every DIMACS CNF (exact `cnf_sha256` match), checks every pure-RUP `LRAT` proof from `proofs_lrat.tar.xz`, and includes a negative mutation control.
