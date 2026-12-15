# Record Digital (t, m, s)-Nets, Linear Ordered Orthogonal Arrays, and Dual NRT-Metric Codes over GF(7), GF(8), and GF(9)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234431.svg)](https://doi.org/10.5281/zenodo.25234431)

## Overview

This release provides **five explicit, full-rank digital `(t, m, s)`-nets** over finite fields `GF(7)`, `GF(8)`, and `GF(9)` that strictly improve upon both the **MinT** database (Schürer & Schmid, University of Salzburg) and the **November 2026 Quantavane records** on all five parameter families.

Each construction consists of `s` explicit invertible `m x m` generating matrices `C_1, ..., C_s` over `F_q` of strength `k = m - t = 4`, verified exhaustively across all `C(s + 3, 4)` weak compositions (`198,990` linear-independence checks in total across the five nets). Because every construction attains the published MinT lower bound `t_LB` (valid for both digital and arbitrary nets), taking `s`-reductions permanently determines exact optimal quality parameters `t_opt(m, s', q) = t_LB` (`LB == UB`) for **10 newly settled parameter cells beyond all prior art** (20 cells beyond MinT).

## Headline Record Table

All entries below are generated directly from [`arrays/index.json`](arrays/index.json) and independently verified by [`verify_digital_nets.py`](verify_digital_nets.py).

| Field | Explicit Digital Net `(t, m, s)` | Strength `k = m - t` | MinT Best `s` (dig & arb) | Quantavane (Nov 2026) Best `s` | **New Record `s`** | MinT Upper Bound on `s` | Newly Closed Exact `t_opt` Cells (beyond all prior art) |
|---|---|---:|---:|---:|---|---:|---|
| `GF(7)` | `(1, 5, 17)` | `4` | `13` | `15` | **`17`** (+4 vs MinT, +2 vs Quantavane) | `28` | `t = 1` for `s = 16–17` |
| `GF(8)` | `(1, 5, 19)` | `4` | `14` | `17` | **`19`** (+5 vs MinT, +2 vs Quantavane) | `34` | `t = 1` for `s = 18–19` |
| `GF(9)` | `(1, 5, 20)` | `4` | `16` | `18` | **`20`** (+4 vs MinT, +2 vs Quantavane) | `42` | `t = 1` for `s = 19–20` |
| `GF(7)` | `(2, 6, 34)` | `4` | `30` | `31` | **`34`** (+4 vs MinT, +3 vs Quantavane) | `79` | `t = 2` for `s = 32–34` |
| `GF(8)` | `(2, 6, 39)` | `4` | `36` | `38` | **`39`** (+3 vs MinT, +1 vs Quantavane) | `101` | `t = 2` for `s = 39` |

*Note on optimality scope:* For fixed `(m, s', q)` in the newly closed ranges above, exact optimality `t_opt(m, s', q) = t_LB` is permanently established for both digital and arbitrary `(t, m, s')`-nets because our explicit net gives `t <= t_LB` while MinT's published non-existence bounds prove `t >= t_LB`. The maximum possible dimension `s_max(t, m, q)` remains open between our new lower bound `s` and MinT's upper bound listed in column 7.

## Equivalent Combinatorial and Coding-Theoretic Objects

By the classical equivalences of Lawrence (1996), Mullen & Schmid (1996), and Niederreiter & Pirsic (2001), every digital `(t, m, s)`-net over `F_q` with strength `k = m - t` is equivalent to:
1. A linear **Ordered Orthogonal Array** `OOA(q^m, s, F_q, T = k, k)` of `q^m` runs, `s` blocks of depth `T = k`, and strength `k`.
2. The dual of a linear **Niederreiter–Rosenbloom–Tsfasman (NRT) metric code** in `(F_q^k)^s` of block parameters `(s, k)`, total length `s * k`, dimension `s * k - m`, and exact minimum NRT distance `d_NRT = k + 1` (exactness `d_NRT == 5` follows because `d_NRT >= 6` would yield a `(t - 1, m, s)`-net, excluded by the lower bounds below).

| Digital Net | Equivalent Linear OOA | Dual Linear NRT Code `[(s, T), dim, d_NRT]_q` | Weak Compositions Checked `C(s+3, 4)` | Witness File |
|---|---|---|---:|---|
| `(1, 5, 17)` over `GF(7)` | `OOA(7^5, 17, F_7, T=4, k=4)` | `[(17, 4), 63, 5]_7` | `4,845` | `arrays/net_gf7_t1_m5_s17.json` |
| `(1, 5, 19)` over `GF(8)` | `OOA(8^5, 19, F_8, T=4, k=4)` | `[(19, 4), 71, 5]_8` | `7,315` | `arrays/net_gf8_t1_m5_s19.json` |
| `(1, 5, 20)` over `GF(9)` | `OOA(9^5, 20, F_9, T=4, k=4)` | `[(20, 4), 75, 5]_9` | `8,855` | `arrays/net_gf9_t1_m5_s20.json` |
| `(2, 6, 34)` over `GF(7)` | `OOA(7^6, 34, F_7, T=4, k=4)` | `[(34, 4), 130, 5]_7` | `66,045` | `arrays/net_gf7_t2_m6_s34.json` |
| `(2, 6, 39)` over `GF(8)` | `OOA(8^6, 39, F_8, T=4, k=4)` | `[(39, 4), 150, 5]_8` | `111,930` | `arrays/net_gf8_t2_m6_s39.json` |

## Finite-Field Representations and Matrix Format

Every witness file in `arrays/` stores `s` explicit `m x m` matrices `C_1, ..., C_s` over `F_q` (each having full rank `m` over `F_q`, so every 1D coordinate projection is a bijection on `F_q^m`). The top `k = 4` rows of each `C_i` satisfy the Niederreiter `(t, m, s)`-net linear-independence criterion: for every choice of integers `d_1, ..., d_s >= 0` with `d_1 + ... + d_s = 4`, the `4` rows `{C_i[0], ..., C_i[d_i - 1] : 1 <= i <= s}` in `F_q^m` are linearly independent over `F_q`.

Explicit field encodings used in all witness JSON files and in `verify_digital_nets.py`:
- **`GF(7)`**: Prime field `Z / 7Z`, elements encoded as integers `0..6`.
- **`GF(8)`**: `F_2[x] / (x^3 + x + 1)`, element `a_0 + a_1 x + a_2 x^2` encoded as `a_0 + 2 a_1 + 4 a_2 in 0..7`.
- **`GF(9)`**: `F_3[i] / (i^2 + 1)`, element `a_0 + a_1 i` (`a_0, a_1 in {0, 1, 2}`) encoded as `a_0 + 3 a_1 in 0..8`.

## Exact `LB == UB` Lower-Bound Justifications

Every lower bound below holds for arbitrary (digital and non-digital) `(t, m, s)`-nets in base `q`, as documented in MinT (`http://mint.sbg.ac.at/`):

- **Digital `(1, 5, 17)`-net over `GF(7)`** (MinT prior best `s = 13`, Quantavane Nov 2026 prior best `s = 15`): No (0, 5, s)-net exists in base 7 for s >= 9 (index-unity OA / Bush bound s <= q + 1 = 8). Combined with our explicit net (and its `s`-reductions), this establishes `t_opt(5, s', 7) = 1` for all `s' in {14..17}` (digital and arbitrary nets), of which `s' in {16..17}` (2 cells) are newly settled beyond all prior records.
- **Digital `(1, 5, 19)`-net over `GF(8)`** (MinT prior best `s = 14`, Quantavane Nov 2026 prior best `s = 17`): No (0, 5, s)-net exists in base 8 for s >= 10 (mutually orthogonal hypercube / generalized Rao bound s <= q + 1 = 9). Combined with our explicit net (and its `s`-reductions), this establishes `t_opt(5, s', 8) = 1` for all `s' in {15..19}` (digital and arbitrary nets), of which `s' in {18..19}` (2 cells) are newly settled beyond all prior records.
- **Digital `(1, 5, 20)`-net over `GF(9)`** (MinT prior best `s = 16`, Quantavane Nov 2026 prior best `s = 18`): No (0, 5, s)-net exists in base 9 for s >= 11 (index-unity OA / Bush bound s <= q + 1 = 10). Combined with our explicit net (and its `s`-reductions), this establishes `t_opt(5, s', 9) = 1` for all `s' in {17..20}` (digital and arbitrary nets), of which `s' in {19..20}` (2 cells) are newly settled beyond all prior records.
- **Digital `(2, 6, 34)`-net over `GF(7)`** (MinT prior best `s = 30`, Quantavane Nov 2026 prior best `s = 31`): No (1, 6, s)-net exists in base 7 for s >= 28 (OOA linear programming bound for OOA(7^6, 28, 7, 2, 5): M >= 136119 > 7^6 = 117649). Combined with our explicit net (and its `s`-reductions), this establishes `t_opt(6, s', 7) = 2` for all `s' in {31..34}` (digital and arbitrary nets), of which `s' in {32..34}` (3 cells) are newly settled beyond all prior records.
- **Digital `(2, 6, 39)`-net over `GF(8)`** (MinT prior best `s = 36`, Quantavane Nov 2026 prior best `s = 38`): No (1, 6, s)-net exists in base 8 for s >= 34 (OOA linear programming bound for OOA(8^6, 34, 8, 2, 5): M >= 167247872/625 > 8^6 = 262144). Combined with our explicit net (and its `s`-reductions), this establishes `t_opt(6, s', 8) = 2` for all `s' in {37..39}` (digital and arbitrary nets), of which `s' in {39}` (1 cell) are newly settled beyond all prior records.

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (standard library only):

```bash
python3 verify_digital_nets.py
```

The verifier performs six independent audits on every witness in `arrays/index.json`:
1. Exhaustively verifies all finite-field axioms for `GF(7)`, `GF(8)`, and `GF(9)`.
2. Verifies exact dimensions (`s` matrices of size `m x m` over `F_q`) and confirms every `C_i` has full rank `m`.
3. Verifies that the stacked `m x 4s` parity-check matrix has full rank `m`, confirming exact dual NRT-code dimension `4s - m`.
4. Exhaustively verifies linear independence (exact rank `4` over `F_q`) across all `C(s + 3, 4)` weak compositions `d_1 + ... + d_s = 4` covering all five partition types `(1,1,1,1)`, `(2,1,1)`, `(2,2)`, `(3,1)`, and `(4)`.
5. Cross-checks deterministic samples spanning all five partition types using an independent from-scratch Gaussian elimination routine.
6. Executes a fail-closed mutation control confirming that corrupting a generating matrix drops rank below `4` and triggers immediate rejection.

Verify file integrity with:

```bash
sha256sum -c SHA256SUMS
```

## File Manifest

- `README.md` — Mathematical specification, prior-art comparison, and verification instructions.
- `verify_digital_nets.py` — Standalone zero-dependency exhaustive Python 3 verifier.
- `arrays/index.json` — Machine-readable summary index for all five records.
- `arrays/net_gf7_t1_m5_s17.json` — Explicit digital `(1, 5, 17)`-net over `GF(7)`.
- `arrays/net_gf8_t1_m5_s19.json` — Explicit digital `(1, 5, 19)`-net over `GF(8)`.
- `arrays/net_gf9_t1_m5_s20.json` — Explicit digital `(1, 5, 20)`-net over `GF(9)`.
- `arrays/net_gf7_t2_m6_s34.json` — Explicit digital `(2, 6, 34)`-net over `GF(7)`.
- `arrays/net_gf8_t2_m6_s39.json` — Explicit digital `(2, 6, 39)`-net over `GF(8)`.
- `SHA256SUMS`, `MANIFEST.json`, `.zenodo.json`, `CITATION.cff`, `LICENSE` — Release metadata and checksums.

## References and Prior Art

1. **MinT Database** — R. Schürer and W. Ch. Schmid, *MinT: Database of Optimal `(t, m, s)`-Net, `(t, s)`-Sequence, and Orthogonal Array Parameters*, Department of Mathematics, University of Salzburg, `http://mint.sbg.ac.at/` (queried live 2026-12-15).
2. **Quantavane (2026-11-15)** — *Nets and Orthogonal Arrays Records*, `https://quantavane.com/achievements/nets-and-orthogonal-arrays/`:
   - Digital `(1, 5, 15)`-net over `GF(7)` (`https://quantavane.com/achievements/nets-and-orthogonal-arrays/mint-digital-1-5-s-net-over-f-7/`)
   - Digital `(1, 5, 17)`-net over `GF(8)` (`https://quantavane.com/achievements/nets-and-orthogonal-arrays/mint-digital-1-5-s-net-over-f-8/`)
   - Digital `(1, 5, 18)`-net over `GF(9)` (`https://quantavane.com/achievements/nets-and-orthogonal-arrays/mint-digital-1-5-s-net-over-f-9/`)
   - Digital `(2, 6, 31)`-net over `GF(7)` (`https://quantavane.com/achievements/nets-and-orthogonal-arrays/mint-digital-2-6-s-net-over-f-7/`)
   - Digital `(2, 6, 38)`-net over `GF(8)` (`https://quantavane.com/achievements/nets-and-orthogonal-arrays/mint-digital-2-6-s-net-over-f-8/`)
3. H. Niederreiter, *Point sets and sequences with small discrepancy*, Monatshefte für Mathematik 104 (1987), 273–337.
4. K. M. Lawrence, *A combinatorial characterization of `(t, m, s)`-nets in base `b`*, Journal of Combinatorial Designs 4 (1996), 275–293.
5. G. L. Mullen and W. Ch. Schmid, *An equivalence between `(t, m, s)`-nets and strongly orthogonal hypercubes*, Journal of Combinatorial Theory, Series A 76 (1996), 164–174.
6. H. Niederreiter and G. Pirsic, *Duality for digital nets and its applications*, Acta Arithmetica 97 (2001), 173–182.
7. J. Bierbrauer, Y. Edel, and W. Ch. Schmid, *Coding-theoretic constructions for `(t, m, s)`-nets and ordered orthogonal arrays*, Journal of Combinatorial Designs 10 (2002), 403–418.
8. R. Schürer and W. Ch. Schmid, *MinT — New Features and New Results*, in Monte Carlo and Quasi-Monte Carlo Methods 2008, Springer (2009), 171–189.
9. J. Dick and F. Pillichshammer, *Digital Nets and Sequences: Discrepancy Theory and Quasi-Monte Carlo Integration*, Cambridge University Press (2010).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:05:35Z`
- **Strongest Prior Published Record Checked:** Strongest directly comparable public prior results, per cell (all verified live on MinT, database of 2024-09-05, http://mint.sbg.ac.at/query.php):
• (1,5,s) over F_7: MinT best s = 13 (digital (1,5,13)-net over F_7, 8 times m-reduction of a digital (1,13,13)-net from a shift-net); MinT upper bound s <= 28. Quantavane 2026-11-15 claims s = 15. Artifact: s = 17.
• (1,5,s) over F_8: MinT best s = 14 (net from a digital (1,13)-sequence over F_8, Niederreiter-Xing construction II/III over the van der Geer-van der Vlugt function-field tower); UB 34. Quantavane: s = 17. Artifact: s = 19.
• (1,5,s) over F_9: MinT best s = 16 (net from a digital (1,15)-sequence over F_9, NX II/III over a Garcia-Quoos function field); UB 42. Quantavane: s = 18. Artifact: s = 20.
• (2,6,s) over F_7: MinT best s = 30, non-constructive (net defined by linear OOA(7^6,30,F_7,4,4), dual of [(30,4),114,5]-NRT-code, via Gilbert-Varsamov embedding of an OOA built from a Danev-Olsson code); best *constructive* MinT entry is only s = 21; UB 79. Quantavane: s = 31. Artifact: s = 34, explicit and constructive.
• (2,6,s) over F_8: MinT best s = 36, non-constructive (linear OOA(8^6,36,F_8,4,4), GV embedding, Danev-Olsson code); best constructive MinT entry s = 28; UB 101. Quantavane: s = 38. Artifact: s = 39, explicit and constructive.
Relevant non-netlist/formula prior art checked and found not to reach these values: Bierbrauer-Edel-Schmid 2002 (NRT Gilbert-Varsamov, (u|u+v), concatenation) — this is exactly the layer MinT's 30/36 come from; Bierbrauer-Edel 2005 BCH/low-strength families (binary-focused, no F_7/F_8/F_9 table); Castoldi-Moura-Panario-Stevens LFSR OOAs (s = q+1 at depth 4, the (0,m,s) Bush-bound regime); NRT-MDS length-(q+1)s family (requires s < t, inapplicable). No published or public source ties or beats the artifact in any of the five cells.
- **Live External Sources Checked:**
  - http://mint.sbg.ac.at/ — MinT database, queried live 2026-12-15 via query.php (database/module last update 2024-09-05). Exact cells retrieved: query.php?b=7&t=1&m=5 -> best known (1,5,13)-net over F_7 (shift-net + 8x m-reduction), upper bound s=28; b=8&t=1&m=5 -> (1,5,14) over F_8 (net from digital (1,13)-sequence, Niederreiter-Xing II/III, van der Geer-van der Vlugt tower), UB 34; b=9&t=1&m=5 -> (1,5,16) over F_9 (NX II/III, Garcia-Quoos function field), UB 42; b=7&t=2&m=6 -> (2,6,21) constructive+digital (Danev-Olsson code) and (2,6,30) digital (Gilbert-Varsamov embedding of OOA), UB 79; b=8&t=2&m=6 -> (2,6,28) constructive and (2,6,36) digital (GV embedding), UB 101. Also b=7/8/9&t=0&m=5 (no (0,5,9)_7, no (0,5,10)_8, no (0,5,11)_9) and b=7/8&t=1&m=6 (no (1,6,28)_7, no (1,6,34)_8).
  - https://quantavane.com/achievements/nets-and-orthogonal-arrays/ — plus the five per-record pages (mint-digital-1-5-s-net-over-f-7, -f-8, -f-9, mint-digital-2-6-s-net-over-f-7, -f-8). All HTTP 200. Claimed records 'Found 15 November 2026': (1,5,15)_7, (1,5,17)_8, (1,5,18)_9, (2,6,31)_7, (2,6,38)_8, each citing MinT prior bests 13/14/16/30/36 and upper bounds 28/34/42/79/101.
  - https://zenodo.org/records/7955773 — J. Bierbrauer and Y. Edel, 'Families of Nets of Low and Medium Strength', Integers 5(3) (2005) #A03. BCH-code based linear (t,m,s)-nets / low-depth OOAs with a Gilbert-Varsamov existence theorem; concentrates on the primitive binary case F = F_{2^r}. No parameter table covering strength k=4 over F_7/F_8/F_9, and no row for (t=1,m=5) or (t=2,m=6) in those bases. Does not tie or beat the artifact.
  - https://digitalcommons.mtu.edu/michigantech-p/3704/ — J. Bierbrauer, Y. Edel, W. Ch. Schmid, 'Coding-theoretic constructions for (t,m,s)-nets and ordered orthogonal arrays', J. Combin. Designs 10 (2002) 403-418. Gilbert-Varsamov bound in NRT space, (u | u+v) construction, concatenation; this is the construction layer MinT's (2,6,30)_7 / (2,6,36)_8 entries are built from. Cited in README as ref. 7.
  - https://arxiv.org/abs/2208.00333 — Castoldi, Moura, Panario, Stevens, 'Ordered Orthogonal Array Construction Using LFSR Sequences' (IEEE Trans. Inform. Theory). LFSR construction giving OOAs of strength t with (q+1)t columns; at depth T = k = 4 this corresponds to s = q+1 blocks (the (0,m,s) Bush-bound regime), i.e. far below s=17/19/20 at m=5 and s=34/39 at m=6. Does not compete.
  - https://arxiv.org/pdf/2109.01586 — 'Existence of small ordered orthogonal arrays'; equivalence of (t,t+k,s)-nets with strongly orthogonal hypercubes. Existence-type results, no explicit parameter beating these cells.
  - https://eprint.iacr.org/2026/665 — 'Applications of Bruhat-Chevalley-Renner Decomposition to Metric-Aware Code-Based Cryptography' (NRT / sum-rank metrics). Closest eprint.iacr.org hit for NRT-metric codes; concerns cryptosystems, contains no digital-net or OOA parameter records.
  - https://github.com/QMCSoftware/LDData — 'dnet' generating-matrix repository for low-discrepancy sets; no strength/dimension record tables for bases 7, 8, 9 at these parameters.
<!-- VERIFYHASH_PRIOR_ART_END -->
