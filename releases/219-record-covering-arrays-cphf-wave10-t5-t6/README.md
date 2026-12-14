# New Strength-5 and Strength-6 Covering Array Upper Bounds over GF(13) and GF(9)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25177417.svg)](https://doi.org/10.5281/zenodo.25177417)

Explicit $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays constructed from $3$-row affine covering perfect hash families and affine near-CPHFs with residual orbit starters establishing **7 strictly non-dominated new upper bounds** on $\mathrm{CAN}(t, k, v)$ across $(t, v) = (5, 13)$ and $(t, v) = (6, 9)$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024). No global-optimality claim is made; every entry is an explicit verified upper bound.

## Headline Results

- **Strength 5 over $\mathbb{F}_{13}$ ($\mathrm{AG}(4, 13)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 34, 13, 5)$ (0 residual $5$-subsets):** $\mathrm{CAN}(5, 34, 13) \le 1,113,853$ (**`-314,184` rows**, **`-22.00%`** vs. cited `1,428,037` of Colbourn & Lanus 2018 at $k = 44$, and **`-1,113,900` rows** below the smallest verified explicit certificate `2,227,753` in `ca-tools`). Deleting one column also implies $\mathrm{CAN}(5, 33, 13) \le 1,113,853$ (vs. cited `1,113,877`).
  - **Hybrid $3$-row near-CPHF at $k = 36$ (5 residual $5$-subsets):** $\mathrm{CAN}(5, 36, 13) \le 1,406,821$ (**`-21,216` rows**, **`-1.49%`** vs. cited `1,428,037`), using `1,878` residual starters (within **6 starters** of the hyperplane-union residual floor $\Delta_{3,5}(13) = 13(13 - 1)^2 = 1{,}872$). Deleting one column also implies $\mathrm{CAN}(5, 35, 13) \le 1,406,821$.
  - **Hybrid $3$-row near-CPHF at $k = 37$ (10 residual $5$-subsets):** $\mathrm{CAN}(5, 37, 13) \le 1,409,473$ (**`-18,564` rows**, **`-1.30%`** vs. cited `1,428,037`), using `1,895` residual starters (+23 above $\Delta_{3,5}(13)$).
  - **Hybrid $3$-row near-CPHF at $k = 38$ (19 residual $5$-subsets):** $\mathrm{CAN}(5, 38, 13) \le 1,418,833$ (**`-9,204` rows**, **`-0.64%`** vs. cited `1,428,037`), using `1,955` residual starters.
- **Strength 6 over $\mathbb{F}_9$ ($\mathrm{AG}(5, 9)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 21, 9, 6)$ (0 residual $6$-subsets):** $\mathrm{CAN}(6, 21, 9) \le 1,594,305$ (**`-16` rows** vs. cited `1,594,321` of Wagner, Colbourn & Simos 2022 at $k = 21$, and **`-7,971,480` rows** below the smallest verified explicit certificate `9,565,785` in `ca-tools`).
  - **Hybrid $3$-row near-CPHF at $k = 22$ (4 residual $6$-subsets):** $\mathrm{CAN}(6, 22, 9) \le 1,969,857$ (**`-37,800` rows**, **`-1.88%`** vs. cited `2,007,657` of Colbourn & Lanus 2018 at $k = 23$, and **`-7,595,928` rows** below `9,565,785`), using `5,216` residual starters (within **32 starters** of the hyperplane-union residual floor $\Delta_{3,6}(9) = 9^2(9 - 1)^2 = 5{,}184$).
  - **Hybrid $3$-row near-CPHF at $k = 23$ (14 residual $6$-subsets):** $\mathrm{CAN}(6, 23, 9) \le 2,005,425$ (**`-2,232` rows**, **`-0.11%`** vs. cited `2,007,657`), using `5,710` residual starters.

Across all 7 arrays, aggregate row reduction against the live benchmark table is **`-403,216` rows**, and **1,822,911** column $t$-subsets (**713,639,947,875** required $t$-tuples) are exhaustively certified.

## Summary of New $\mathrm{CAN}(t, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(5, 34, 13)` | **1,113,853** | 1,428,037 (cited) | **-314,184** (-22.00%) | 2,227,753 | **-1,113,900** | `7140+0=7140` | `CA(1113853; 5, 34, 13)` |
| `(5, 36, 13)` | **1,406,821** | 1,428,037 (cited) | **-21,216** (-1.49%) | 2,227,753 | **-820,932** | `7140+1878=9018` | `CA(1406821; 5, 36, 13)` |
| `(5, 37, 13)` | **1,409,473** | 1,428,037 (cited) | **-18,564** (-1.30%) | 2,227,753 | **-818,280** | `7140+1895=9035` | `CA(1409473; 5, 37, 13)` |
| `(5, 38, 13)` | **1,418,833** | 1,428,037 (cited) | **-9,204** (-0.64%) | 2,227,753 | **-808,920** | `7140+1955=9095` | `CA(1418833; 5, 38, 13)` |
| `(6, 21, 9)` | **1,594,305** | 1,594,321 (cited) | **-16** (-0.00%) | 9,565,785 | **-7,971,480** | `22143+0=22143` | `CA(1594305; 6, 21, 9)` |
| `(6, 22, 9)` | **1,969,857** | 2,007,657 (cited) | **-37,800** (-1.88%) | 9,565,785 | **-7,595,928** | `22143+5216=27359` | `CA(1969857; 6, 22, 9)` |
| `(6, 23, 9)` | **2,005,425** | 2,007,657 (cited) | **-2,232** (-0.11%) | 9,565,785 | **-7,560,360** | `22143+5710=27853` | `CA(2005425; 6, 23, 9)` |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Affine-Geometry Conventions

1. **$\mathbb{F}_{13} = \mathbb{Z} / 13\mathbb{Z}$ ($t = 5$):**
   Elements are encoded as integers $0 \le u < 13$ with arithmetic modulo $13$. Points of each $3$-row affine CPHF or near-CPHF lie in $\mathrm{AG}(4, 13) = \{(1, x_1, x_2, x_3, x_4) : x_i \in \mathbb{F}_{13}\}$.
2. **$\mathbb{F}_9 = \mathbb{F}_3[x] / (x^2 + 1)$ ($t = 6$):**
   Elements are encoded as integers $0 \le u < 9$ via $u = a_0 + 3 a_1 \leftrightarrow a_0 + a_1 x$ ($a_0, a_1 \in \mathbb{F}_3$). Addition and subtraction are coordinatewise modulo $3$, and multiplication is $(a_0 + a_1 x)(b_0 + b_1 x) = (a_0 b_0 + 2 a_1 b_1 \bmod 3) + (a_0 b_1 + a_1 b_0 \bmod 3)x$ (since $x^2 \equiv 2 \pmod 3$). Points lie in $\mathrm{AG}(5, 9) = \{(1, x_1, \dots, x_5) : x_i \in \mathbb{F}_9\}$.

### Base Starter Expansion and Hyperplane-Union Residual Orbit Floor

For strength $t \in \{5, 6\}$ and prime power $q$, let $P_{t-2}(q) = (q^{t-1} - 1)/(q - 1)$ be the number of projective points in $\mathrm{PG}(t - 2, q)$, which equals the number of non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits in $\mathbb{F}_q^t$. Evaluating a $3$-row affine array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j, 1}, \dots, x_{r, j, t-1}) \in \mathrm{AG}(t - 1, q)$ over all $[c_1 : \dots : c_{t-1}] \in \mathrm{PG}(t - 2, q)$ yields $S_{\mathrm{base}} = 3 P_{t-2}(q)$ base starter rows ($3 \times 2{,}380 = 7{,}140$ for $(5, 13)$ and $3 \times 7{,}381 = 22{,}143$ for $(6, 9)$). Appending $S_{\mathrm{res}}$ explicit residual starter rows, expanding all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starters under $\mathrm{AGL}(1, \mathbb{F}_q)$ (order $q(q - 1)$), and adding the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$

Every $t$-subset of columns that is affinely independent ($\det \ne 0$) in at least one row of $H$ has all $P_{t-2}(q)$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits covered by the base starters alone. Thus an exact $3$-row affine $\mathrm{CPHF}(3; k, q, t)$ (such as `CPHF(3; 34, 13, 5)` and `CPHF(3; 21, 9, 6)`) requires $S_{\mathrm{res}} = 0$ residual starters and yields $N = 3q^t - 2q$. On any residual affinely dependent $t$-subset, each row $r \in \{0, 1, 2\}$ imposes an affine dependence $\ell_r(y) = 0$ defining a hyperplane $H_r \subset \mathrm{PG}(t - 2, q)$. When $\ell_0, \ell_1, \ell_2$ are linearly independent (general position), the map $(\ell_0, \ell_1, \ell_2): \mathbb{F}_q^{t-1} \to \mathbb{F}_q^3$ has kernel size $q^{t-4}$, so $(q - 1)^3 q^{t-4}$ nonzero vectors avoid all three hyperplanes; dividing by $|\mathbb{F}_q^*| = q - 1$ gives the exact residual starter floor
$$\Delta_{3, t}(q) = q^{t - 4}(q - 1)^2,$$
evaluating to $1{,}872$ for $(5, 13)$ and $5{,}184$ for $(6, 9)$.

| Explicit Array | CPHF / Near-CPHF Certificate | Starter-Row File | Starters (+ Const) | Residual $t$-Subsets | $\Delta_{3,t}(q)$ Floor | $t$-Subsets Certified | $t$-Tuples Certified |
|---|---|---|---|---:|---:|---:|---:|
| `CA(1113853; 5, 34, 13)` | `cphf/CPHF_3_34_13_5.txt` | `arrays/CA_1113853_5_34_13.txt` | `7140 + 0 = 7140` (+13 const) | 0 | 0 (exact CPHF) | 278,256 | 103,314,505,008 |
| `CA(1406821; 5, 36, 13)` | `cphf/near_CPHF_3_36_13_5.txt` | `arrays/CA_1406821_5_36_13.txt` | `7140 + 1878 = 9018` (+13 const) | 5 | 1872 | 376,992 | 139,974,490,656 |
| `CA(1409473; 5, 37, 13)` | `cphf/near_CPHF_3_37_13_5.txt` | `arrays/CA_1409473_5_37_13.txt` | `7140 + 1895 = 9035` (+13 const) | 10 | 1872 | 435,897 | 161,845,504,821 |
| `CA(1418833; 5, 38, 13)` | `cphf/near_CPHF_3_38_13_5.txt` | `arrays/CA_1418833_5_38_13.txt` | `7140 + 1955 = 9095` (+13 const) | 19 | 1872 | 501,942 | 186,367,551,006 |
| `CA(1594305; 6, 21, 9)` | `cphf/CPHF_3_21_9_6.txt` | `arrays/CA_1594305_6_21_9.txt` | `22143 + 0 = 22143` (+9 const) | 0 | 0 (exact CPHF) | 54,264 | 28,838,114,424 |
| `CA(1969857; 6, 22, 9)` | `cphf/near_CPHF_3_22_9_6.txt` | `arrays/CA_1969857_6_22_9.txt` | `22143 + 5216 = 27359` (+9 const) | 4 | 5184 | 74,613 | 39,652,407,333 |
| `CA(2005425; 6, 23, 9)` | `cphf/near_CPHF_3_23_9_6.txt` | `arrays/CA_2005425_6_23_9.txt` | `22143 + 5710 = 27853` (+9 const) | 14 | 5184 | 100,947 | 53,647,374,627 |

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (checks finite-field axioms for $\mathbb{F}_{13}$ and $\mathbb{F}_9$, exact base-starter regeneration, exhaustive certification of all 1,822,911 column $t$-subsets, direct $t \times t$ Gaussian-elimination cross-checks, direct explicit $q^t$ tuple-expansion cross-checks, `arrays/index.json` consistency, and 4 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut direct check evaluating full $t \times t$ Gaussian elimination over $\mathbb{F}_q$ on every $t$-subset `0 <= c_0 < ... < c_{t-1} < k` across all 7 arrays, compile and run the standalone C++20 verifier:

```bash
g++ -O3 -std=c++20 verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact && ./verify_covering_arrays_exact
```

Verify file integrity:

```bash
sha256sum -c SHA256SUMS
```

## References

1. G. B. Sherwood, S. S. Martirosyan, and C. J. Colbourn, *Covering arrays of higher strength from permutation vectors*, J. Combin. Des. 14 (2006) 202–213, `doi:10.1002/jcd.20067`.
2. C. J. Colbourn and E. Lanus, *Subspace restrictions and affine composition for covering perfect hash families*, Art Discrete Appl. Math. 1 (2018) #P2.03, `doi:10.26493/2590-9770.1220.3a1`.
3. M. Wagner, C. J. Colbourn, and D. E. Simos, *In-Parameter-Order strategies for covering perfect hash families*, Applied Mathematics and Computation, Vol. 421 (2022).
4. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$* (2024; public mirrors at `https://data2intelligence.de/ColbournTables/` and `https://github.com/ugroempi/CAs`).
5. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T05:23:52Z`
- **Strongest Prior Published Record Checked:** Colbourn tables (mirror https://www.data2intelligence.de/ColbournTables/), t=5, v=13: CAN(5,33,13) ≤ 1,113,877 (CPHF IPO 3, Wagner–Colbourn–Simos 2022), and for k=34..44 the best is 1,428,037 (4,4-Restricted SCPHF RE, Colbourn & Lanus 2018). t=6, v=9: CAN(6,20,9) ≤ 1,594,305 (SCPHF Random Extension, CLS); CAN(6,21,9) ≤ 1,594,321 (CPHF IPO 3, WCS 2022); CAN(6,22..23,9) ≤ 2,007,657 (5,5-Restricted SCPHF RE, Colbourn & Lanus 2018). No table entry ties or beats any of the 7 new bounds.
- **Live External Sources Checked:**
  - https://www.data2intelligence.de/ColbournTables/t5v13.html (Colbourn tables mirror, t=5 v=13: k=33 N=1113877 CPHF IPO 3 (WCS); k=44 N=1428037 4,4-Restricted SCPHF RE (CL); nothing at k>=34 with N<=1113853)
  - https://www.data2intelligence.de/ColbournTables/t6v9.html (Colbourn tables mirror, t=6 v=9: k=20 N=1594305; k=21 N=1594321 CPHF IPO 3 (WCS); k=23 N=2007657 5,5-Restricted SCPHF RE (CL))
  - https://par.nsf.gov/servlets/purl/10358880 (Wagner, Colbourn, Simos, In-Parameter-Order strategies for CPHFs, AMC 421 (2022) 126952)
  - https://par.nsf.gov//servlets/purl/10573250 (Colbourn 2024, CPHFs and covering arrays of higher index)
  - https://keep.lib.asu.edu/system/files/c7/211636/Lanus_asu_0010E_18802.pdf (Lanus dissertation: Sherwood CPHFs and affine composition)
  - https://keep.lib.asu.edu/system/files/c7/220288/Dougherty_asu_0010E_19361.pdf (Dougherty dissertation on hash families)
  - https://math.nist.gov/coveringarrays/ (NIST covering array tables)
  - https://github.com/chrispbsmolen/ca-tools
<!-- VERIFYHASH_PRIOR_ART_END -->
