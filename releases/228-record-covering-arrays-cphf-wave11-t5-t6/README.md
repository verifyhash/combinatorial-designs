# New Strength-5 and Strength-6 Covering Array Upper Bounds over GF(11), GF(13), GF(16), GF(17), and GF(19)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25181354.svg)](https://doi.org/10.5281/zenodo.25181354)

Explicit $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays constructed from $3$-row affine covering perfect hash families and affine near-CPHFs with residual orbit starters establishing **11 new upper bounds** on $\mathrm{CAN}(t, k, v)$ across strengths $t \in \{5, 6\}$ and five finite-field alphabets $v \in \{11, 13, 16, 17, 19\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024). No global-optimality claim is made; every entry is an explicit verified upper bound.

## Headline Results

- **Strength 5 over $\mathbb{F}_{16}$ ($\mathrm{AG}(4, 16)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 39, 16, 5)$ (0 residual $5$-subsets):** $\mathrm{CAN}(5, 39, 16) \le 3,145,696$ (**`-30` rows**, **`-0.00%`** vs. cited `3,145,726` of Wagner, Colbourn & Simos (2022), CPHF IPO 3 (k=39), and **`-3,145,680` rows** below the smallest verified explicit certificate `6,291,376` in `ca-tools`).
  - **Hybrid $3$-row near-CPHF at $k = 40$ (1 residual $5$-subset):** $\mathrm{CAN}(5, 40, 16) \le 4,009,696$ (**`-53,520` rows**, **`-1.32%`** vs. cited `4,063,216` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=53), and **`-2,281,680` rows** below the smallest verified explicit certificate `6,291,376` in `ca-tools`), using `3,600` residual starters (attaining the exact hyperplane-union residual floor $\Delta_{3,5}(16) = 3,600$).
  - **Hybrid $3$-row near-CPHF at $k = 42$ (9 residual $5$-subsets):** $\mathrm{CAN}(5, 42, 16) \le 4,017,376$ (**`-45,840` rows**, **`-1.13%`** vs. cited `4,063,216` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=53), and **`-2,274,000` rows** below the smallest verified explicit certificate `6,291,376` in `ca-tools`), using `3,632` residual starters (vs. hyperplane-union residual floor $\Delta_{3,5}(16) = 3,600$).
- **Strength 5 over $\mathbb{F}_{17}$ ($\mathrm{AG}(4, 17)$):**
  - **Hybrid $3$-row near-CPHF at $k = 43$ (3 residual $5$-subsets):** $\mathrm{CAN}(5, 43, 17) \le 5,443,281$ (**`-69,088` rows**, **`-1.25%`** vs. cited `5,512,369` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=56), and **`-4,495,616` rows** below the smallest verified explicit certificate `9,938,897` in `ca-tools`), using `4,352` residual starters (attaining the exact hyperplane-union residual floor $\Delta_{3,5}(17) = 4,352$) (3 pairwise-disjoint residual $5$-subsets; column deletion also implies $\mathrm{CAN}(5, 42, 17) \le 5{,}443{,}281$).
  - **Hybrid $3$-row near-CPHF at $k = 44$ (7 residual $5$-subsets):** $\mathrm{CAN}(5, 44, 17) \le 5,448,721$ (**`-63,648` rows**, **`-1.15%`** vs. cited `5,512,369` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=56), and **`-4,490,176` rows** below the smallest verified explicit certificate `9,938,897` in `ca-tools`), using `4,372` residual starters (vs. hyperplane-union residual floor $\Delta_{3,5}(17) = 4,352$).
- **Strength 5 over $\mathbb{F}_{19}$ ($\mathrm{AG}(4, 19)$):**
  - **Hybrid $3$-row near-CPHF at $k = 46$ (4 residual $5$-subsets):** $\mathrm{CAN}(5, 46, 19) \le 9,536,005$ (**`-107,730` rows**, **`-1.12%`** vs. cited `9,643,735` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=60), and **`-7,796,574` rows** below the smallest verified explicit certificate `17,332,579` in `ca-tools`), using `6,163` residual starters (vs. hyperplane-union residual floor $\Delta_{3,5}(19) = 6,156$).
  - **Hybrid $3$-row near-CPHF at $k = 47$ (8 residual $5$-subsets):** $\mathrm{CAN}(5, 47, 19) \le 9,540,109$ (**`-103,626` rows**, **`-1.07%`** vs. cited `9,643,735` of Colbourn & Lanus (2018), 4,4-Restricted SCPHF RE (k=60), and **`-7,792,470` rows** below the smallest verified explicit certificate `17,332,579` in `ca-tools`), using `6,175` residual starters (vs. hyperplane-union residual floor $\Delta_{3,5}(19) = 6,156$).
- **Strength 6 over $\mathbb{F}_{11}$ ($\mathrm{AG}(5, 11)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 23, 11, 6)$ (0 residual $6$-subsets):** $\mathrm{CAN}(6, 23, 11) \le 5,314,661$ (**`-20` rows**, **`-0.00%`** vs. cited `5,314,681` of Wagner, Colbourn & Simos (2022), CPHF IPO 3 (k=23), and **`-23,030,150` rows** below the smallest verified explicit certificate `28,344,811` in `ca-tools`).
  - **Hybrid $3$-row near-CPHF at $k = 24$ (2 residual $6$-subsets):** $\mathrm{CAN}(6, 24, 11) \le 6,648,411$ (**`-115,720` rows**, **`-1.71%`** vs. cited `6,764,131` of Colbourn & Lanus (2018), 5,5-Restricted SCPHF RE (k=26), and **`-21,696,400` rows** below the smallest verified explicit certificate `28,344,811` in `ca-tools`), using `12,125` residual starters (vs. hyperplane-union residual floor $\Delta_{3,6}(11) = 12,100$).
- **Strength 6 over $\mathbb{F}_{13}$ ($\mathrm{AG}(5, 13)$):**
  - **Exact $3$-row affine $\mathrm{CPHF}(3; 25, 13, 6)$ (0 residual $6$-subsets):** $\mathrm{CAN}(6, 25, 13) \le 14,480,401$ (**`-24` rows**, **`-0.00%`** vs. cited `14,480,425` of Wagner, Colbourn & Simos (2022), CPHF IPO 3 (k=25), and **`-57,921,552` rows** below the smallest verified explicit certificate `72,401,953` in `ca-tools`).
  - **Hybrid $3$-row near-CPHF at $k = 26$ (1 residual $6$-subset):** $\mathrm{CAN}(6, 26, 13) \le 18,276,817$ (**`-287,820` rows**, **`-1.55%`** vs. cited `18,564,637` of Colbourn & Lanus (2018), 5,5-Restricted SCPHF RE (k=29), and **`-54,125,136` rows** below the smallest verified explicit certificate `72,401,953` in `ca-tools`), using `24,336` residual starters (attaining the exact hyperplane-union residual floor $\Delta_{3,6}(13) = 24,336$).

Across all 11 arrays, aggregate row reduction against the live benchmark table is **`-847,066` rows** (**`-189,049,434` rows** against the smallest verified explicit certificates in `ca-tools`), and **7,680,605** column $t$-subsets (**14,670,104,321,950** required $t$-tuples) are exhaustively certified.

## Summary of New $\mathrm{CAN}(t, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(5, 39, 16)` | **3,145,696** | 3,145,726 (cited) | **-30** (-0.00%) | 6,291,376 | **-3,145,680** | `13107+0=13107` | `CA(3145696; 5, 39, 16)` |
| `(5, 40, 16)` | **4,009,696** | 4,063,216 (cited) | **-53,520** (-1.32%) | 6,291,376 | **-2,281,680** | `13107+3600=16707` | `CA(4009696; 5, 40, 16)` |
| `(5, 42, 16)` | **4,017,376** | 4,063,216 (cited) | **-45,840** (-1.13%) | 6,291,376 | **-2,274,000** | `13107+3632=16739` | `CA(4017376; 5, 42, 16)` |
| `(5, 43, 17)` | **5,443,281** | 5,512,369 (cited) | **-69,088** (-1.25%) | 9,938,897 | **-4,495,616** | `15660+4352=20012` | `CA(5443281; 5, 43, 17)` |
| `(5, 44, 17)` | **5,448,721** | 5,512,369 (cited) | **-63,648** (-1.15%) | 9,938,897 | **-4,490,176** | `15660+4372=20032` | `CA(5448721; 5, 44, 17)` |
| `(5, 46, 19)` | **9,536,005** | 9,643,735 (cited) | **-107,730** (-1.12%) | 17,332,579 | **-7,796,574** | `21720+6163=27883` | `CA(9536005; 5, 46, 19)` |
| `(5, 47, 19)` | **9,540,109** | 9,643,735 (cited) | **-103,626** (-1.07%) | 17,332,579 | **-7,792,470** | `21720+6175=27895` | `CA(9540109; 5, 47, 19)` |
| `(6, 23, 11)` | **5,314,661** | 5,314,681 (cited) | **-20** (-0.00%) | 28,344,811 | **-23,030,150** | `48315+0=48315` | `CA(5314661; 6, 23, 11)` |
| `(6, 24, 11)` | **6,648,411** | 6,764,131 (cited) | **-115,720** (-1.71%) | 28,344,811 | **-21,696,400** | `48315+12125=60440` | `CA(6648411; 6, 24, 11)` |
| `(6, 25, 13)` | **14,480,401** | 14,480,425 (cited) | **-24** (-0.00%) | 72,401,953 | **-57,921,552** | `92823+0=92823` | `CA(14480401; 6, 25, 13)` |
| `(6, 26, 13)` | **18,276,817** | 18,564,637 (cited) | **-287,820** (-1.55%) | 72,401,953 | **-54,125,136** | `92823+24336=117159` | `CA(18276817; 6, 26, 13)` |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Affine-Geometry Conventions

1. **Prime fields $\mathbb{F}_{11} = \mathbb{Z}/11\mathbb{Z}$ ($t = 6$), $\mathbb{F}_{13} = \mathbb{Z}/13\mathbb{Z}$ ($t = 6$), $\mathbb{F}_{17} = \mathbb{Z}/17\mathbb{Z}$ ($t = 5$), and $\mathbb{F}_{19} = \mathbb{Z}/19\mathbb{Z}$ ($t = 5$):**
   Points of each $3$-row affine CPHF or near-CPHF lie in $\mathrm{AG}(t - 1, q) = \{(1, x_1, \dots, x_{t-1}) : x_i \in \mathbb{F}_q\}$ with standard arithmetic modulo $q$.
2. **Binary extension field $\mathbb{F}_{16} = \mathbb{F}_2[x] / (x^4 + x + 1)$ ($t = 5$):**
   Field elements are encoded as integers $0 \le u < 16$ via $u = a_0 + 2 a_1 + 4 a_2 + 8 a_3 \leftrightarrow a_0 + a_1 x + a_2 x^2 + a_3 x^3$ ($a_i \in \mathbb{F}_2$). Addition and subtraction are bitwise XOR, and multiplication is polynomial multiplication modulo $x^4 + x + 1$ (`0b10011`). Points lie in $\mathrm{AG}(4, 16) = \{(1, x_1, x_2, x_3, x_4) : x_i \in \mathbb{F}_{16}\}$.

### Base Starter Expansion and Hyperplane-Union Residual Orbit Floor

For strength $t \in \{5, 6\}$ and prime power $q$, let $P_{t-2}(q) = (q^{t-1} - 1)/(q - 1)$ be the number of projective points in $\mathrm{PG}(t - 2, q)$, which equals the number of non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits in $\mathbb{F}_q^t$. Evaluating a $3$-row affine array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j, 1}, \dots, x_{r, j, t-1}) \in \mathrm{AG}(t - 1, q)$ over all $[c_1 : \dots : c_{t-1}] \in \mathrm{PG}(t - 2, q)$ yields $S_{\mathrm{base}} = 3 P_{t-2}(q)$ base starter rows ($13{,}107$ for $(5, 16)$, $15{,}660$ for $(5, 17)$, $21{,}720$ for $(5, 19)$, $48{,}315$ for $(6, 11)$, and $92{,}823$ for $(6, 13)$). Appending $S_{\mathrm{res}}$ explicit residual starter rows, expanding all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starters under $\mathrm{AGL}(1, \mathbb{F}_q)$ (order $q(q - 1)$), and adding the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$

Every $t$-subset of columns that is affinely independent ($\det \ne 0$) in at least one row of $H$ has all $P_{t-2}(q)$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits covered by the base starters alone. Thus an exact $3$-row affine $\mathrm{CPHF}(3; k, q, t)$ (`CPHF(3; 39, 16, 5)`, `CPHF(3; 23, 11, 6)`, and `CPHF(3; 25, 13, 6)`) requires $S_{\mathrm{res}} = 0$ residual starters and yields $N = 3q^t - 2q$. On any residual affinely dependent $t$-subset, each row $r \in \{0, 1, 2\}$ imposes an affine dependence $\ell_r(y) = 0$ defining a hyperplane $H_r \subset \mathrm{PG}(t - 2, q)$. When $\ell_0, \ell_1, \ell_2$ are linearly independent (general position), the map $(\ell_0, \ell_1, \ell_2) : \mathbb{F}_q^{t-1} \to \mathbb{F}_q^3$ has kernel size $q^{t-4}$, so $(q - 1)^3 q^{t-4}$ nonzero vectors avoid all three hyperplanes; dividing by $|\mathbb{F}_q^*| = q - 1$ gives the exact hyperplane-union residual starter floor
$$\Delta_{3, t}(q) = q^{t - 4}(q - 1)^2,$$
evaluating to $3{,}600$ for $(5, 16)$, $4{,}352$ for $(5, 17)$, $6{,}156$ for $(5, 19)$, $12{,}100$ for $(6, 11)$, and $24{,}336$ for $(6, 13)$. Three of the hybrid witnesses (`CA(4009696; 5, 40, 16)`, `CA(5443281; 5, 43, 17)` with three pairwise-disjoint residual $5$-subsets, and `CA(18276817; 6, 26, 13)`) attain this exact residual starter floor with zero overhead.

| Explicit Array | CPHF / Near-CPHF Certificate | Starter-Row File | Starters (+ Const) | Residual $t$-Subsets | $\Delta_{3,t}(q)$ Floor | $t$-Subsets Certified | $t$-Tuples Certified |
|---|---|---|---|---:|---:|---:|---:|
| `CA(3145696; 5, 39, 16)` | `cphf/CPHF_3_39_16_5.txt` | `arrays/CA_3145696_5_39_16.txt` | `13107 + 0 = 13107` (+16 const) | 0 | 0 (exact CPHF) | 575,757 | 603,724,972,032 |
| `CA(4009696; 5, 40, 16)` | `cphf/near_CPHF_3_40_16_5.txt` | `arrays/CA_4009696_5_40_16.txt` | `13107 + 3600 = 16707` (+16 const) | 1 | 3,600 | 658,008 | 689,971,396,608 |
| `CA(4017376; 5, 42, 16)` | `cphf/near_CPHF_3_42_16_5.txt` | `arrays/CA_4017376_5_42_16.txt` | `13107 + 3632 = 16739` (+16 const) | 9 | 3,600 | 850,668 | 891,990,048,768 |
| `CA(5443281; 5, 43, 17)` | `cphf/near_CPHF_3_43_17_5.txt` | `arrays/CA_5443281_5_43_17.txt` | `15660 + 4352 = 20012` (+17 const) | 3 | 4,352 | 962,598 | 1,366,751,508,486 |
| `CA(5448721; 5, 44, 17)` | `cphf/near_CPHF_3_44_17_5.txt` | `arrays/CA_5448721_5_44_17.txt` | `15660 + 4372 = 20032` (+17 const) | 7 | 4,352 | 1,086,008 | 1,541,976,060,856 |
| `CA(9536005; 5, 46, 19)` | `cphf/near_CPHF_3_46_19_5.txt` | `arrays/CA_9536005_5_46_19.txt` | `21720 + 6163 = 27883` (+19 const) | 4 | 6,156 | 1,370,754 | 3,394,122,608,646 |
| `CA(9540109; 5, 47, 19)` | `cphf/near_CPHF_3_47_19_5.txt` | `arrays/CA_9540109_5_47_19.txt` | `21720 + 6175 = 27895` (+19 const) | 8 | 6,156 | 1,533,939 | 3,798,184,823,961 |
| `CA(5314661; 6, 23, 11)` | `cphf/CPHF_3_23_11_6.txt` | `arrays/CA_5314661_6_23_11.txt` | `48315 + 0 = 48315` (+11 const) | 0 | 0 (exact CPHF) | 100,947 | 178,833,768,267 |
| `CA(6648411; 6, 24, 11)` | `cphf/near_CPHF_3_24_11_6.txt` | `arrays/CA_6648411_6_24_11.txt` | `48315 + 12125 = 60440` (+11 const) | 2 | 12,100 | 134,596 | 238,445,024,356 |
| `CA(14480401; 6, 25, 13)` | `cphf/CPHF_3_25_13_6.txt` | `arrays/CA_14480401_6_25_13.txt` | `92823 + 0 = 92823` (+13 const) | 0 | 0 (exact CPHF) | 177,100 | 854,827,873,900 |
| `CA(18276817; 6, 26, 13)` | `cphf/near_CPHF_3_26_13_6.txt` | `arrays/CA_18276817_6_26_13.txt` | `92823 + 24336 = 117159` (+13 const) | 1 | 24,336 | 230,230 | 1,111,276,236,070 |

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (checks finite-field axioms for all five fields, exact base-starter regeneration, exhaustive certification of all 7,680,605 column $t$-subsets, direct $q^t$ tuple-expansion cross-checks, `arrays/index.json` consistency, and 5 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut direct check evaluating full $t \times t$ Gaussian elimination over $\mathbb{F}_q$ on every $t$-subset `0 <= c_0 < ... < c_{t-1} < k` across all 11 arrays, compile and run the standalone C++20 verifier:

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
3. M. Wagner, K. Kampel, D. E. Simos, and C. J. Colbourn, *In-parameter-order strategies for covering perfect hash families* / CPHF IPO tables recorded in `chrispbsmolen/ca-tools` and Colbourn's Covering Array Tables (2022–2024).
4. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$* (2024; public mirrors at `https://data2intelligence.de/ColbournTables/` and `https://github.com/ugroempi/CAs`).
5. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T07:30:49Z`
- **Strongest Prior Published Record Checked:** Live ca-tools table (commit 81ed105, which takes its CITED rows from the Colbourn tables of Nov 2024). The best entry covering each target k is: (5,39,16) 3,145,726 CPHF IPO 3 [Wagner–Colbourn–Simos 2022]; (5,40/42,16) 4,063,216 4,4-Restricted SCPHF RE [Colbourn–Lanus 2018, k=53]; (5,43/44,17) 5,512,369 [CL 2018, k=56]; (5,46/47,19) 9,643,735 [CL 2018, k=60]; (6,23,11) 5,314,681 CPHF IPO 3 [WCS 2022]; (6,24,11) 6,764,131 [CL 2018, k=26]; (6,25,13) 14,480,425 CPHF IPO 3 [WCS 2022]; (6,26,13) 18,564,637 [CL 2018, k=29]. Each new N is strictly smaller. Note: (6,23,13) already has N=14,480,401 (SCPHF Random Extension, CLS), the same N as the new (6,25,13) array but with 2 fewer columns.
- **Live External Sources Checked:**
  - https://github.com/chrispbsmolen/ca-tools (table/ca_table.csv at commit 81ed105733000989807347f9bb1352495bd80ddd, 2026-12-13)
  - https://www.data2intelligence.de/ColbournTables/t5v16.html (also t5v17, t5v19, t6v11, t6v13 – Colbourn tables Nov 2024 mirror)
  - https://github.com/ugroempi/CAs (ColbournTables.md, frozen Colbourn tables)
  - https://par.nsf.gov/servlets/purl/10358880 (Wagner, Colbourn, Simos, In-Parameter-Order strategies for CPHFs, Appl. Math. Comput. 421 (2022) 126952)
  - https://dblp.dagstuhl.de/rec/journals/adam/ColbournL18.html (Colbourn & Lanus 2018, Subspace restrictions and affine composition for CPHFs)
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez 2024, CPHFs of order 7 – v=7 only, not comparable)
  - https://keep.lib.asu.edu/system/files/c7/220288/Dougherty_asu_0010E_19361.pdf (Dougherty thesis, hash families)
  - https://math.nist.gov/coveringarrays/ (NIST tables)
<!-- VERIFYHASH_PRIOR_ART_END -->
