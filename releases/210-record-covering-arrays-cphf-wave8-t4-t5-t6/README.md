# New Strength-4, Strength-5, and Strength-6 Covering Array Upper Bounds over GF(5), GF(7), GF(23), and GF(25)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25190020.svg)](https://doi.org/10.5281/zenodo.25190020)

Explicit $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays constructed from affine near-covering perfect hash families and residual orbit starters establishing **6 new upper bounds** on $\mathrm{CAN}(t, k, v)$ across strengths $t \in \{4, 5, 6\}$ and prime-power alphabets $v \in \{5, 7, 23, 25\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

## Headline Results

- **Strength 4 over $\mathbb{F}_{25}$ beyond the half-ovoid threshold $k = (25^2 + 1)/2 = 313$:**
  - $\mathrm{CAN}(4, 314, 25) \le 1{,}524{,}625$ (**`-37,800` rows**, **`-2.42%`** vs. `1,562,425` from Hashimoto 2026 `CPHF(4; 625, 25, 4)`), using `588` residual starters (within 12 starters of the hyperplane-union residual floor $(25 - 1)^2 = 576$ for this construction).
  - $\mathrm{CAN}(4, 315, 25) \le 1{,}551{,}025$ (**`-11,400` rows**, **`-0.73%`** vs. `1,562,425`).
- **Strength 4 over $\mathbb{F}_{23}$ beyond the half-ovoid threshold $k = (23^2 + 1)/2 = 265$:**
  - $\mathrm{CAN}(4, 266, 23) \le 1{,}085{,}899$ (**`-33,396` rows**, **`-2.98%`** vs. `1,119,295` from Hashimoto 2026 `CPHF(4; 529, 23, 4)`), using `487` residual starters (within **3 starters** of the hyperplane-union residual floor $(23 - 1)^2 = 484$ for this construction).
  - $\mathrm{CAN}(4, 267, 23) \le 1{,}100{,}067$ (**`-19,228` rows**, **`-1.72%`** vs. `1,119,295`).
- **Strength 5 over $\mathbb{F}_7$ (`k = 25`):**
  - $\mathrm{CAN}(5, 25, 7) \le 61{,}663$ (**`-756` rows**, **`-1.21%`** vs. cited `62,419` of Torres-Jimenez & Izquierdo-Marquez 2024, and **`-139,944` rows** below the smallest verified explicit certificate `201,607` in `ca-tools`), using `268` residual starters (within 16 starters of the hyperplane-union residual floor $7(7 - 1)^2 = 252$).
- **Strength 6 over $\mathbb{F}_5$ (`k = 17`):**
  - $\mathrm{CAN}(6, 17, 5) \le 55{,}265$ (**`-980` rows**, **`-1.74%`** vs. cited `56,245` of Torres-Jimenez & Izquierdo-Marquez 2020, and **`-194,720` rows** below the smallest verified explicit certificate `249,985` in `ca-tools`), using `420` residual starters (within 20 starters of the hyperplane-union residual floor $5^2(5 - 1)^2 = 400$).

Across all 6 arrays, total row reduction against the live benchmark table is **`-103,560` rows**, and **1,210,841,122** $t$-subsets (**427,432,884,278,110** required $t$-tuples) are exhaustively certified.

## Summary of New $\mathrm{CAN}(t, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (`81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(4, 266, 23)` | **1,085,899** | 1,119,295 | **-33,396** (-2.98%) | 1,119,295 | **-33,396** | `1659+487=2146` | `CA(1085899; 4, 266, 23)` |
| `(4, 267, 23)` | **1,100,067** | 1,119,295 | **-19,228** (-1.72%) | 1,119,295 | **-19,228** | `1659+515=2174` | `CA(1100067; 4, 267, 23)` |
| `(4, 314, 25)` | **1,524,625** | 1,562,425 | **-37,800** (-2.42%) | 1,562,425 | **-37,800** | `1953+588=2541` | `CA(1524625; 4, 314, 25)` |
| `(4, 315, 25)` | **1,551,025** | 1,562,425 | **-11,400** (-0.73%) | 1,562,425 | **-11,400** | `1953+632=2585` | `CA(1551025; 4, 315, 25)` |
| `(5, 25, 7)` | **61,663** | 62,419 (cited) | **-756** (-1.21%) | 201,607 | **-139,944** | `1200+268=1468` | `CA(61663; 5, 25, 7)` |
| `(6, 17, 5)` | **55,265** | 56,245 (cited) | **-980** (-1.74%) | 249,985 | **-194,720** | `2343+420=2763` | `CA(55265; 6, 17, 5)` |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Affine-Geometry Conventions

1. **$\mathbb{F}_5 = \mathbb{Z} / 5\mathbb{Z}$ ($t = 6$) and $\mathbb{F}_7 = \mathbb{Z} / 7\mathbb{Z}$ ($t = 5$):**
   Points of each $3$-row affine near-CPHF lie in $\mathrm{AG}(t - 1, q) = \{(1, x_1, \dots, x_{t-1}) : x_i \in \mathbb{F}_q\}$.
2. **$\mathbb{F}_{23} = \mathbb{Z} / 23\mathbb{Z}$ ($t = 4$):**
   Since $-1 \equiv 22 \pmod{23}$ is a quadratic non-residue in $\mathbb{F}_{23}$, the binary quadratic form $x^2 + y^2$ is strictly anisotropic over $\mathbb{F}_{23}$. Points of each $3$-row affine ovoid near-CPHF lie on the $529$-point affine elliptic quadric
   $$Q^-(3, 23) \setminus \{\infty\} = \{(1, x, y, x^2 + y^2) : x, y \in \mathbb{F}_{23}\},$$
   with no three collinear points and at most $q + 1 = 24$ coplanar points.
3. **$\mathbb{F}_{25} = \mathbb{F}_5[\alpha] / (\alpha^2 - 2)$ ($t = 4$):**
   Field elements are encoded as integers $0 \le u < 25$ via $u = a_0 + 5 a_1 \leftrightarrow a_0 + a_1 \alpha$ ($a_0, a_1 \in \mathbb{F}_5$). Since $\alpha^{12} = (\alpha^2)^6 = 2^6 \equiv 4 \equiv -1 \pmod 5$, $\alpha \leftrightarrow 5$ is a non-square in $\mathbb{F}_{25}$, so $x^2 - \alpha y^2$ is strictly anisotropic over $\mathbb{F}_{25}$. Points lie on the $625$-point affine elliptic quadric
   $$Q^-(3, 25) \setminus \{\infty\} = \{(1, x, y, x^2 - \alpha y^2) : x, y \in \mathbb{F}_{25}\},$$
   with no three collinear points and at most $q + 1 = 26$ coplanar points.

### Unified Hyperplane-Union Residual Orbit Deficit for $3$-Row Affine Near-CPHFs ($t \ge 4$)

For any strength $t \ge 4$ and prime power $q$, let $P_{t-2}(q) = (q^{t-1} - 1)/(q - 1)$ denote the number of projective points in $\mathrm{PG}(t - 2, q)$, which equals the number of non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits in $\mathbb{F}_q^t$. Evaluating a $3$-row affine array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j, 1}, \dots, x_{r, j, t-1}) \in \mathrm{AG}(t - 1, q)$ over all $[c_1 : \dots : c_{t-1}] \in \mathrm{PG}(t - 2, q)$ yields $S_{\mathrm{base}} = 3 P_{t-2}(q)$ base starter rows. Appending $S_{\mathrm{res}}$ explicit residual starter rows, expanding all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starters under $\mathrm{AGL}(1, \mathbb{F}_q)$ (order $q(q - 1)$), and adding the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$

Every $t$-subset of columns that is affinely independent ($\det \ne 0$) in at least one row of $H$ has all $P_{t-2}(q)$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits covered by the base starters alone. On any residual affinely dependent $t$-subset $T$, each row $r \in \{0, 1, 2\}$ imposes an affine dependence $\ell_r(y) = 0$ and covers a hyperplane $H_r \subset \mathrm{PG}(t - 2, q)$. When $\ell_0, \ell_1, \ell_2$ are linearly independent (general position), the map $(\ell_0, \ell_1, \ell_2): \mathbb{F}_q^{t-1} \to \mathbb{F}_q^3$ is surjective with kernel of size $q^{t-4}$, so $(q - 1)^3 q^{t-4}$ nonzero vectors avoid all three hyperplanes. Dividing by $|\mathbb{F}_q^*| = q - 1$ gives the exact residual starter floor for a general-position residual $t$-subset:
$$\Delta_{3, t}(q) = q^{t - 4}(q - 1)^2,$$
evaluating to $484$ for $(t, q) = (4, 23)$, $576$ for $(4, 25)$, $252$ for $(5, 7)$, and $400$ for $(6, 5)$.

| Explicit Array | Near-CPHF Certificate | Starter-Row File | Starters (+ Const) | Residual $t$-Subsets | $\Delta_{3,t}(q)$ Floor | $t$-Subsets Certified | $t$-Tuples Certified |
|---|---|---|---|---:|---:|---:|---:|
| `CA(1085899; 4, 266, 23)` | `cphf/near_CPHF_3_266_23_4.txt` | `arrays/CA_1085899_4_266_23.txt` | `1659 + 487 = 2146` (+23 const) | 16 | 484 | 203,927,570 | 57,067,295,116,370 |
| `CA(1100067; 4, 267, 23)` | `cphf/near_CPHF_3_267_23_4.txt` | `arrays/CA_1100067_4_267_23.txt` | `1659 + 515 = 2174` (+23 const) | 159 | 484 | 207,029,130 | 57,935,238,768,330 |
| `CA(1524625; 4, 314, 25)` | `cphf/near_CPHF_3_314_25_4.txt` | `arrays/CA_1524625_4_314_25.txt` | `1953 + 588 = 2541` (+25 const) | 54 | 576 | 397,354,126 | 155,216,455,468,750 |
| `CA(1551025; 4, 315, 25)` | `cphf/near_CPHF_3_315_25_4.txt` | `arrays/CA_1551025_4_315_25.txt` | `1953 + 632 = 2585` (+25 const) | 270 | 576 | 402,464,790 | 157,212,808,593,750 |
| `CA(61663; 5, 25, 7)` | `cphf/near_CPHF_3_25_7_5.txt` | `arrays/CA_61663_5_25_7.txt` | `1200 + 268 = 1468` (+7 const) | 14 | 252 | 53,130 | 892,955,910 |
| `CA(55265; 6, 17, 5)` | `cphf/near_CPHF_3_17_5_6.txt` | `arrays/CA_55265_6_17_5.txt` | `2343 + 420 = 2763` (+5 const) | 6 | 400 | 12,376 | 193,375,000 |

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (checks field axioms, ovoid anisotropy, exact base-starter regeneration, exhaustive certification of all 1,210,841,122 $t$-subsets, explicit $q^t$ tuple-expansion cross-checks, `arrays/index.json` consistency, and 4 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut exhaustive check iterating directly over every $t$-subset `0 <= c_0 < ... < c_{t-1} < k` across all 6 arrays without using the secant-plane partition, compile and run the standalone C++20 verifier:

```bash
g++ -O3 -std=c++20 -pthread verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact && ./verify_covering_arrays_exact
```

Verify file integrity:

```bash
sha256sum -c SHA256SUMS
```

## References

1. G. B. Sherwood, S. S. Martirosyan, and C. J. Colbourn, *Covering arrays of higher strength from permutation vectors*, J. Combin. Des. 14 (2006) 202–213, `doi:10.1002/jcd.20067`.
2. C. J. Colbourn and E. Lanus, *Subspace restrictions and affine composition for covering perfect hash families*, Art Discrete Appl. Math. 1 (2018) #P2.03, `doi:10.26493/2590-9770.1220.3a1`.
3. J. Torres-Jimenez and I. Izquierdo-Marquez, *Improved covering arrays using covering perfect hash families with groups of restricted entries*, Appl. Math. Comput. 369 (2020) 124826, `doi:10.1016/j.amc.2019.124826`.
4. J. Torres-Jimenez and I. Izquierdo-Marquez, *New upper bounds for covering arrays of order seven*, Mathematics 12 (2024) 1908, `doi:10.3390/math12121908`.
5. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$* (2024; public mirrors at `https://data2intelligence.de/ColbournTables/` and `https://github.com/ugroempi/CAs`).
6. K. Shokri, L. Moura, and B. Stevens, *Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays*, `arXiv:2510.13122` (2025; v3, 16 Oct 2026).
7. K. Hashimoto, Tangent-plane Sherwood CPHF certificates `table/certificates/CPHF_3_265_23_4.txt`, `CPHF_4_529_23_4.txt`, `CPHF_3_313_25_4.txt`, and `CPHF_4_625_25_4.txt` in `chrispbsmolen/ca-tools` (2026).
8. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T11:41:56Z`
- **Strongest Prior Published Record Checked:** For t=4, v=23, k=266/267, the best prior N is 1,119,295 = 4(23^4-23)+23, from a 4-row Sherwood CPHF(4;529,23,4). The README credits this to Hashimoto/ca-tools. Colbourn's own table gives the weaker 1,119,361 ('CPHF IPO 4 (WCS)'). For t=4, v=25, k=314/315 the best prior is 1,562,425 from CPHF(4;625,25,4); Colbourn's table gives 1,562,497. For CAN(5,25,7) it is 62,419 (Colbourn table, '4,4-Restricted SCPHF RE', Torres-Jimenez & Izquierdo-Marquez). For CAN(6,17,5) it is 56,245 (Colbourn table, Torres-Jimenez & Izquierdo-Marquez 2020, restricted CPHF). Shokri-Moura-Stevens (arXiv:2510.13122) gives 3q^4-2 only for k <= (q^2+1)/2 = 265 or 313. Their full-ovoid bound 5q^4-4q^3-q^2+2q gives 1,350,054 for q=23 and 1,890,050 for q=25, both worse. All six new N are strictly smaller than every one of these.
- **Live External Sources Checked:**
  - https://www.data2intelligence.de/ColbournTables/t4v23.html (Colbourn table t=4,v=23: smallest N for k=266 is 1,119,361 'CPHF IPO 4 (WCS)')
  - https://www.data2intelligence.de/ColbournTables/t4v25.html (t=4,v=25: k=314/315 -> 1,562,497)
  - https://www.data2intelligence.de/ColbournTables/t5v7.html (t=5,v=7: k=25 -> 62,419, '4,4-Restricted SCPHF RE (CL)')
  - https://www.data2intelligence.de/ColbournTables/t6v5.html (t=6,v=5: k=17 -> 56,245, TJ-IM restricted CPHF)
  - https://github.com/ugroempi/CAs/blob/main/ColbournTables.md
  - https://math.nist.gov/coveringarrays/ipof/tables/table.6.5.html (CA(6,17,5)=92,701)
  - https://arxiv.org/abs/2510.13122v2 (Shokri-Moura-Stevens: CA(3q^4-2;4,(q^2+1)/2,q) and CA(5q^4-4q^3-q^2+2q;4,q^2+1,q) -> 1,350,054 for q=23 and 1,890,050 for q=25, both worse than the new N)
  - https://par.nsf.gov/servlets/purl/10358880 (Torres-Jimenez et al. CPHF tables, AMC 2022)
<!-- VERIFYHASH_PRIOR_ART_END -->
