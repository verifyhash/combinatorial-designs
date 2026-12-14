# New Strength-5 and Strength-6 Covering Array Upper Bounds over GF(7), GF(8), and GF(11)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25190190.svg)](https://doi.org/10.5281/zenodo.25190190)

Explicit $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays constructed from $3$-row affine covering perfect hash families and affine near-CPHFs with residual orbit starters establishing **6 new upper bounds** on $\mathrm{CAN}(t, k, v)$ across strengths $t \in \{5, 6\}$ and finite-field alphabets $v \in \{7, 8, 11\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024). No global-optimality claim is made; every entry is an explicit verified upper bound.

## Headline Results

- **Strength 6 over $\mathbb{F}_8$ ($\mathrm{AG}(5, 8)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 20, 8, 6)$ (0 residual $6$-subsets):** $\mathrm{CAN}(6, 20, 8) \le 786{,}416$ (**`-196,616` rows**, **`-20.00%`** vs. cited `983,032` of Colbourn & Lanus 2018 at $k = 22$, and **`-4,194,176` rows** below the smallest verified explicit certificate `4,980,592` in `ca-tools`). Deleting any column also implies $\mathrm{CAN}(6, 19, 8) \le 786{,}416$ (vs. cited `786,430`).
  - **Hybrid $3$-row near-CPHF at $k = 21$ (6 residual $6$-subsets):** $\mathrm{CAN}(6, 21, 8) \le 964{,}104$ (**`-18,928` rows**, **`-1.93%`** vs. cited `983,032`), using `3,173` residual starters (within 37 starters of the hyperplane-union residual floor $\Delta_{3,6}(8) = 8^2(8-1)^2 = 3{,}136$).
- **Strength 5 over $\mathbb{F}_{11}$ ($\mathrm{AG}(4, 11)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 31, 11, 5)$ (0 residual $5$-subsets):** $\mathrm{CAN}(5, 31, 11) \le 483{,}131$ (**`-131,780` rows**, **`-21.43%`** vs. cited `614,911` of Colbourn & Lanus 2018 at $k = 38$, and **`-805,200` rows** below the smallest verified explicit certificate `1,288,331` in `ca-tools`). Deleting any column also implies $\mathrm{CAN}(5, 30, 11) \le 483{,}131$ (vs. cited `483,151`).
  - **Hybrid $3$-row near-CPHF at $k = 32$ (5 residual $5$-subsets):** $\mathrm{CAN}(5, 32, 11) \le 604{,}571$ (**`-10,340` rows**, **`-1.68%`** vs. cited `614,911`), using `1,104` residual starters (within **4 starters** of the hyperplane-union residual floor $\Delta_{3,5}(11) = 11(11-1)^2 = 1{,}100$).
  - **Hybrid $3$-row near-CPHF at $k = 33$ (14 residual $5$-subsets):** $\mathrm{CAN}(5, 33, 11) \le 608{,}201$ (**`-6,710` rows**, **`-1.09%`** vs. cited `614,911`), using `1,137` residual starters.
- **Strength 6 over $\mathbb{F}_7$ ($\mathrm{AG}(5, 7)$):**
  - **Hybrid $3$-row near-CPHF at $k = 20$ (9 residual $6$-subsets):** $\mathrm{CAN}(6, 20, 7) \le 431{,}221$ (**`-5,754` rows**, **`-1.32%`** vs. cited `436,975` of Torres-Jimenez & Izquierdo-Marquez 2024 at $k = 21$, and **`-1,921,626` rows** below the smallest verified explicit certificate `2,352,847` in `ca-tools`), using `1,864` residual starters (above the floor $\Delta_{3,6}(7) = 7^2(7-1)^2 = 1{,}764$).

Across all 6 arrays, total row reduction against the live benchmark table is **`-370,128` rows**, and **740,407** column $t$-subsets (**126,965,101,469** required $t$-tuples) are exhaustively certified.

## Summary of New $\mathrm{CAN}(t, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(5, 31, 11)` | **483,131** | 614,911 (cited) | **-131,780** (-21.43%) | 1,288,331 | **-805,200** | `4392+0=4392` | `CA(483131; 5, 31, 11)` |
| `(5, 32, 11)` | **604,571** | 614,911 (cited) | **-10,340** (-1.68%) | 1,288,331 | **-683,760** | `4392+1104=5496` | `CA(604571; 5, 32, 11)` |
| `(5, 33, 11)` | **608,201** | 614,911 (cited) | **-6,710** (-1.09%) | 1,288,331 | **-680,130** | `4392+1137=5529` | `CA(608201; 5, 33, 11)` |
| `(6, 20, 7)` | **431,221** | 436,975 (cited) | **-5,754** (-1.32%) | 2,352,847 | **-1,921,626** | `8403+1864=10267` | `CA(431221; 6, 20, 7)` |
| `(6, 20, 8)` | **786,416** | 983,032 (cited) | **-196,616** (-20.00%) | 4,980,592 | **-4,194,176** | `14043+0=14043` | `CA(786416; 6, 20, 8)` |
| `(6, 21, 8)` | **964,104** | 983,032 (cited) | **-18,928** (-1.93%) | 4,980,592 | **-4,016,488** | `14043+3173=17216` | `CA(964104; 6, 21, 8)` |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Affine-Geometry Conventions

1. **$\mathbb{F}_7 = \mathbb{Z} / 7\mathbb{Z}$ ($t = 6$) and $\mathbb{F}_{11} = \mathbb{Z} / 11\mathbb{Z}$ ($t = 5$):**
   Points of each $3$-row affine CPHF or near-CPHF lie in $\mathrm{AG}(t - 1, q) = \{(1, x_1, \dots, x_{t-1}) : x_i \in \mathbb{F}_q\}$.
2. **$\mathbb{F}_8 = \mathbb{F}_2[x] / (x^3 + x + 1)$ ($t = 6$):**
   Field elements are encoded as integers $0 \le u < 8$ via $u = a_0 + 2 a_1 + 4 a_2 \leftrightarrow a_0 + a_1 x + a_2 x^2$ ($a_i \in \mathbb{F}_2$). Addition and subtraction are bitwise XOR, and multiplication is polynomial multiplication modulo $x^3 + x + 1$ (`0b1011`). Points lie in $\mathrm{AG}(5, 8) = \{(1, x_1, \dots, x_5) : x_i \in \mathbb{F}_8\}$.

### Base Starter Expansion and Hyperplane-Union Residual Orbit Floor

For strength $t \in \{5, 6\}$ and prime power $q$, let $P_{t-2}(q) = (q^{t-1} - 1)/(q - 1)$ be the number of projective points in $\mathrm{PG}(t - 2, q)$, which equals the number of non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits in $\mathbb{F}_q^t$. Evaluating a $3$-row affine array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j, 1}, \dots, x_{r, j, t-1}) \in \mathrm{AG}(t - 1, q)$ over all $[c_1 : \dots : c_{t-1}] \in \mathrm{PG}(t - 2, q)$ yields $S_{\mathrm{base}} = 3 P_{t-2}(q)$ base starter rows ($4{,}392$ for $(5, 11)$, $8{,}403$ for $(6, 7)$, and $14{,}043$ for $(6, 8)$). Appending $S_{\mathrm{res}}$ explicit residual starter rows, expanding all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starters under $\mathrm{AGL}(1, \mathbb{F}_q)$ (order $q(q - 1)$), and adding the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$

Every $t$-subset of columns that is affinely independent ($\det \ne 0$) in at least one row of $H$ has all $P_{t-2}(q)$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits covered by the base starters alone. Thus an exact $3$-row affine $\mathrm{CPHF}(3; k, q, t)$ (such as `CPHF(3; 31, 11, 5)` and `CPHF(3; 20, 8, 6)`) requires $S_{\mathrm{res}} = 0$ residual starters and yields $N = 3q^t - 2q$. On any residual affinely dependent $t$-subset, each row $r \in \{0, 1, 2\}$ imposes an affine dependence $\ell_r(y) = 0$ defining a hyperplane $H_r \subset \mathrm{PG}(t - 2, q)$. When $\ell_0, \ell_1, \ell_2$ are linearly independent (general position), the map $(\ell_0, \ell_1, \ell_2): \mathbb{F}_q^{t-1} \to \mathbb{F}_q^3$ has kernel size $q^{t-4}$, so $(q - 1)^3 q^{t-4}$ nonzero vectors avoid all three hyperplanes; dividing by $|\mathbb{F}_q^*| = q - 1$ gives the exact residual starter floor
$$\Delta_{3, t}(q) = q^{t - 4}(q - 1)^2,$$
evaluating to $1{,}100$ for $(5, 11)$, $1{,}764$ for $(6, 7)$, and $3{,}136$ for $(6, 8)$.

| Explicit Array | CPHF / Near-CPHF Certificate | Starter-Row File | Starters (+ Const) | Residual $t$-Subsets | $\Delta_{3,t}(q)$ Floor | $t$-Subsets Certified | $t$-Tuples Certified |
|---|---|---|---|---:|---:|---:|---:|
| `CA(483131; 5, 31, 11)` | `cphf/CPHF_3_31_11_5.txt` | `arrays/CA_483131_5_31_11.txt` | `4392 + 0 = 4392` (+11 const) | 0 | 0 (exact CPHF) | 169,911 | 27,364,336,461 |
| `CA(604571; 5, 32, 11)` | `cphf/near_CPHF_3_32_11_5.txt` | `arrays/CA_604571_5_32_11.txt` | `4392 + 1104 = 5496` (+11 const) | 5 | 1100 | 201,376 | 32,431,806,176 |
| `CA(608201; 5, 33, 11)` | `cphf/near_CPHF_3_33_11_5.txt` | `arrays/CA_608201_5_33_11.txt` | `4392 + 1137 = 5529` (+11 const) | 14 | 1100 | 237,336 | 38,223,200,136 |
| `CA(431221; 6, 20, 7)` | `cphf/near_CPHF_3_20_7_6.txt` | `arrays/CA_431221_6_20_7.txt` | `8403 + 1864 = 10267` (+7 const) | 9 | 1764 | 38,760 | 4,560,075,240 |
| `CA(786416; 6, 20, 8)` | `cphf/CPHF_3_20_8_6.txt` | `arrays/CA_786416_6_20_8.txt` | `14043 + 0 = 14043` (+8 const) | 0 | 0 (exact CPHF) | 38,760 | 10,160,701,440 |
| `CA(964104; 6, 21, 8)` | `cphf/near_CPHF_3_21_8_6.txt` | `arrays/CA_964104_6_21_8.txt` | `14043 + 3173 = 17216` (+8 const) | 6 | 3136 | 54,264 | 14,224,982,016 |

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (checks finite-field axioms, exact base-starter regeneration, exhaustive certification of all 740,407 column $t$-subsets, direct $q^t$ tuple-expansion cross-checks, `arrays/index.json` consistency, and 4 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut direct check evaluating full $t \times t$ Gaussian elimination over $\mathbb{F}_q$ on every $t$-subset `0 <= c_0 < ... < c_{t-1} < k` across all 6 arrays, compile and run the standalone C++20 verifier:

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
3. J. Torres-Jimenez and I. Izquierdo-Marquez, *New upper bounds for covering arrays of order seven*, Mathematics 12 (2024) 1908, `doi:10.3390/math12121908`.
4. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$* (2024; public mirrors at `https://data2intelligence.de/ColbournTables/` and `https://github.com/ugroempi/CAs`).
5. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T11:46:01Z`
- **Strongest Prior Published Record Checked:** Colbourn Covering Array Tables (Nov 2024 mirror, data2intelligence.de): CAN(6,20..22,8) ≤ 983032 and CAN(6,19,8) ≤ 786430 (Colbourn & Lanus 2018 restricted SCPHF; Wagner-Colbourn-Simos CPHF IPO 3); CAN(5,31..38,11) ≤ 614911 (Colbourn & Lanus 2018), with CAN(5,30,11) ≤ 483151 and CAN(5,29,11) ≤ 483131; CAN(6,20,7) ≤ 436975 (Colbourn & Lanus 5,5-restricted SCPHF at k=20; README cites the same value via Torres-Jimenez & Izquierdo-Marquez 2024 at k=21). Every new value (483131, 604571, 608201, 431221, 786416, 964104) is strictly below these.
- **Live External Sources Checked:**
  - https://www.data2intelligence.de/ColbournTables/t6v8.html (Colbourn tables mirror, Nov 2024 status): k=19 786430 (CPHF IPO 3, WCS); k=20..22 983032 (5,5-Restricted SCPHF RE, Colbourn-Lanus)
  - https://www.data2intelligence.de/ColbournTables/t5v11.html: k=29 483131 (SCPHF Random Extension, CLS); k=30 483151 (CPHF IPO 3, WCS); no rows k=31..37; k=38 614911 (4,4-Restricted SCPHF RE, CL)
  - https://www.data2intelligence.de/ColbournTables/t6v7.html: k=20 436975 (5,5-Restricted SCPHF RE, CL); k=21 453775
  - https://github.com/ugroempi/CAs/blob/main/ColbournTables.md
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez 2024, New upper bounds for covering arrays of order seven)
  - https://www1.bht-berlin.de/FB_II/reports/Report-2026-001.pdf (Groemping 2026, Implementing uniform covering arrays based on the Colbourn tables): no competing entries
  - https://par.nsf.gov/servlets/purl/10358880 (Wagner-Colbourn-Simos, CPHF constructions)
  - https://arxiv.org/pdf/1711.10040 (New Covering Array Numbers)
<!-- VERIFYHASH_PRIOR_ART_END -->
