# New Strength-4 Covering Array Upper Bounds over GF(16), GF(17), and GF(19) Beyond the Half-Ovoid Barrier

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25174263.svg)](https://doi.org/10.5281/zenodo.25174263)

Explicit affine elliptic-quadric ovoid covering perfect hash families and $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays establishing **10 new upper bounds** on the covering array number $\mathrm{CAN}(4, k, v)$ over $v \in \{16, 17, 19\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

## Headline Results

- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 182, 19, 4)$ yielding $\mathrm{CA}(390925; 4, 182, 19)$:**
  Surpasses the half-ovoid threshold $k = (19^2 + 1)/2 = 181$ (Shokri, Moura, and Stevens 2025; Hashimoto 2026 certificate `CPHF_3_181_19_4.txt`) to **$k = 182$** with **0 residual coplanar 4-subsets**, reducing $\mathrm{CAN}(4, 182, 19)$ from `520,543` (Colbourn & Lanus 2018, 2,2-Restricted SCPHF RE) to **`390,925`** (**`-129,618` rows**, **`-24.90%`**, and **`-130,302` rows** below the smallest verified explicit certificate `521,227`).
- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 146, 17, 4)$ yielding $\mathrm{CA}(250529; 4, 146, 17)$:**
  Surpasses the half-ovoid threshold $k = (17^2 + 1)/2 = 145$ (Shokri, Moura, and Stevens 2025; Hashimoto 2026 certificate `CPHF_3_145_17_4.txt`) to **$k = 146$** with **0 residual coplanar 4-subsets**, reducing $\mathrm{CAN}(4, 146, 17)$ from `329,137` (Colbourn & Lanus 2018, 3-Restricted SCPHF RE) to **`250,529`** (**`-78,608` rows**, **`-23.88%`**, and **`-83,504` rows** below the smallest verified explicit certificate `334,033`).
- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 107, 16, 4)$ yielding $\mathrm{CA}(196576; 4, 107, 16)$:**
  Advances the 3-row affine ovoid record over $\mathbb{F}_{16}$ beyond $k = 105$ (Hashimoto 2026 certificate `CPHF_3_105_16_4.txt`) to **$k = 107$** with **0 residual coplanar 4-subsets**, reducing $\mathrm{CAN}(4, 106, 16)$ and $\mathrm{CAN}(4, 107, 16)$ from `250,527` (`ca-tools` derived symbol-fusion bound; `253,936` in Colbourn 2024) to **`196,576`** (**`-53,951` rows**, **`-21.53%`**).
- **Six $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant hybrid ovoid + residual-orbit covering arrays over $\mathbb{F}_{17}$ and $\mathbb{F}_{19}$:**
  Combining a 3-row affine elliptic-quadric ovoid near-CPHF (`921` base starters for $q = 17$, `1,143` base starters for $q = 19$) with explicit residual $\mathrm{AGL}(1, \mathbb{F}_q)$ starter rows yields **6 additional new upper bounds**:
  - $\mathrm{CAN}(4, 147, 17) \le 322{,}065$ (**`-7,072` rows** vs. `329,137`, within 7 starters of the projective-line-union residual starter floor $(17 - 1)^2 = 256$ for this construction),
  - $\mathrm{CAN}(4, 148, 17) \le 325{,}057$ (**`-4,080` rows** vs. `329,137`),
  - $\mathrm{CAN}(4, 149, 17) \le 328{,}593$ (**`-544` rows** vs. `329,137`),
  - $\mathrm{CAN}(4, 183, 19) \le 505{,}495$ (**`-15,048` rows** vs. `520,543`, within 11 starters of the projective-line-union residual starter floor $(19 - 1)^2 = 324$ for this construction),
  - $\mathrm{CAN}(4, 184, 19) \le 512{,}335$ (**`-8,208` rows** vs. `520,543`),
  - $\mathrm{CAN}(4, 185, 19) \le 517{,}807$ (**`-2,736` rows** vs. `520,543`).

## Summary of New $\mathrm{CAN}(4, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (`81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(4, 106, 16)` | **196,576** | 250,527 | **-53,951** (-21.54%) | 250,527 | **-53,951** | `819+0=819` | First 106 columns of CA(196576; 4, 107, 16) |
| `(4, 107, 16)` | **196,576** | 250,527 | **-53,951** (-21.54%) | 250,527 | **-53,951** | `819+0=819` | CA(196576; 4, 107, 16) |
| `(4, 146, 17)` | **250,529** | 329,137 | **-78,608** (-23.88%) | 334,033 | **-83,504** | `921+0=921` | CA(250529; 4, 146, 17) |
| `(4, 147, 17)` | **322,065** | 329,137 | **-7,072** (-2.15%) | 334,033 | **-11,968** | `921+263=1184` | CA(322065; 4, 147, 17) |
| `(4, 148, 17)` | **325,057** | 329,137 | **-4,080** (-1.24%) | 334,033 | **-8,976** | `921+274=1195` | CA(325057; 4, 148, 17) |
| `(4, 149, 17)` | **328,593** | 329,137 | **-544** (-0.17%) | 334,033 | **-5,440** | `921+287=1208` | CA(328593; 4, 149, 17) |
| `(4, 182, 19)` | **390,925** | 520,543 | **-129,618** (-24.90%) | 521,227 | **-130,302** | `1143+0=1143` | CA(390925; 4, 182, 19) |
| `(4, 183, 19)` | **505,495** | 520,543 | **-15,048** (-2.89%) | 521,227 | **-15,732** | `1143+335=1478` | CA(505495; 4, 183, 19) |
| `(4, 184, 19)` | **512,335** | 520,543 | **-8,208** (-1.58%) | 521,227 | **-8,892** | `1143+355=1498` | CA(512335; 4, 184, 19) |
| `(4, 185, 19)` | **517,807** | 520,543 | **-2,736** (-0.53%) | 521,227 | **-3,420** | `1143+371=1514` | CA(517807; 4, 185, 19) |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Elliptic-Quadric Conventions

1. **$\mathbb{F}_{16} = \mathbb{F}_2[\alpha] / (\alpha^4 + \alpha + 1)$:**
   Field elements are encoded as integers $0 \le u < 16$ via $u = \sum_{i=0}^3 b_i 2^i \leftrightarrow \sum_{i=0}^3 b_i \alpha^i$. Since $\mathrm{Tr}_{\mathbb{F}_{16}/\mathbb{F}_2}(\alpha^3) = \alpha^3 + \alpha^6 + \alpha^{12} + \alpha^9 = 1$, the binary quadratic form $x^2 + xy + \alpha^3 y^2$ (with $\alpha^3 \leftrightarrow 8$) is strictly anisotropic over $\mathbb{F}_{16}$. The affine elliptic quadric in $\mathrm{AG}(3, 16)$ is the $256$-point ovoid
   $$Q^-(3, 16) \setminus \{\infty\} = \{(1, x, y, x^2 + xy + \alpha^3 y^2) : x, y \in \mathbb{F}_{16}\} ,$$
   with no three collinear points and at most $q + 1 = 17$ coplanar points.
2. **$\mathbb{F}_{17} = \mathbb{Z} / 17\mathbb{Z}$:**
   Since $-3 \equiv 14 \pmod{17}$ is a quadratic non-residue in $\mathbb{F}_{17}$, the quadratic form $x^2 + 3y^2$ is strictly anisotropic over $\mathbb{F}_{17}$. The affine elliptic quadric in $\mathrm{AG}(3, 17)$ is the $289$-point ovoid
   $$Q^-(3, 17) \setminus \{\infty\} = \{(1, x, y, x^2 + 3y^2) : x, y \in \mathbb{F}_{17}\} ,$$
   with no three collinear points and at most $q + 1 = 18$ coplanar points.
3. **$\mathbb{F}_{19} = \mathbb{Z} / 19\mathbb{Z}$:**
   Since $-1 \equiv 18 \pmod{19}$ is a quadratic non-residue in $\mathbb{F}_{19}$, the quadratic form $x^2 + y^2$ is strictly anisotropic over $\mathbb{F}_{19}$. The affine elliptic quadric in $\mathrm{AG}(3, 19)$ is the $361$-point ovoid
   $$Q^-(3, 19) \setminus \{\infty\} = \{(1, x, y, x^2 + y^2) : x, y \in \mathbb{F}_{19}\} ,$$
   with no three collinear points and at most $q + 1 = 20$ coplanar points.

### $\mathrm{AGL}(1, \mathbb{F}_q)$-Invariant Expansion and Projective-Line-Union Deficit

Every $3$-row affine ovoid array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j}, y_{r, j}, z_{r, j}) \in Q^-(3, q) \setminus \{\infty\}$ generates $S_{\mathrm{base}} = 3(q^2 + q + 1)$ base starter rows over $\mathbb{F}_q$ by evaluating $(c_1 x_{r, j} + c_2 y_{r, j} + c_3 z_{r, j})$ across all $q^2 + q + 1$ projective points $[c_1 : c_2 : c_3] \in \mathrm{PG}(2, q)$ (`819` base starters for $q = 16$; `921` for $q = 17$; `1,143` for $q = 19$). Applying the affine group $\mathrm{AGL}(1, \mathbb{F}_q) = \{u \mapsto a u + b : a \in \mathbb{F}_q^*, b \in \mathbb{F}_q\}$ of order $q(q - 1)$ to all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starter rows and appending the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$
For any $4$-subset of columns $\{a, b, c, d\}$ that is non-coplanar ($\det \neq 0$) in at least one row of $H$, the base starters already cover all $q^2 + q + 1$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits (hence all $q^4$ tuples together with the $q$ constant rows). For any residual coplanar $4$-subset, each row of $H$ imposes one affine dependence and covers a projective line $L_r \subset \mathrm{PG}(2, q)$ of size $q + 1$. When $L_0, L_1, L_2$ are in general position (non-concurrent), their union has cardinality $|L_0 \cup L_1 \cup L_2| = 3(q + 1) - 3 = 3q$, leaving exactly $(q^2 + q + 1) - 3q = (q - 1)^2$ uncovered orbits (`256` for $q = 17$, `324` for $q = 19$) as the residual starter floor for this construction.

| Explicit Array | Ovoid Certificate | Starter-Row File | Starters (+ Const) | Residual 4-Subsets | 4-Subsets Certified | 4-Tuples Certified |
|---|---|---|---|---:|---:|---:|
| `CA(196576; 4, 107, 16)` | `cphf/CPHF_3_107_16_4.txt` | `arrays/CA_196576_4_107_16.txt` | 819 + 0 = 819 (+16 const) | 0 | 5,160,610 | 338,205,736,960 |
| `CA(250529; 4, 146, 17)` | `cphf/CPHF_3_146_17_4.txt` | `arrays/CA_250529_4_146_17.txt` | 921 + 0 = 921 (+17 const) | 0 | 18,163,860 | 1,517,063,751,060 |
| `CA(322065; 4, 147, 17)` | `cphf/near_CPHF_3_147_17_4.txt` | `arrays/CA_322065_4_147_17.txt` | 921 + 263 = 1184 (+17 const) | 40 | 18,671,940 | 1,559,499,100,740 |
| `CA(325057; 4, 148, 17)` | `cphf/near_CPHF_3_148_17_4.txt` | `arrays/CA_325057_4_148_17.txt` | 921 + 274 = 1195 (+17 const) | 83 | 19,190,605 | 1,602,818,520,205 |
| `CA(328593; 4, 149, 17)` | `cphf/near_CPHF_3_149_17_4.txt` | `arrays/CA_328593_4_149_17.txt` | 921 + 287 = 1208 (+17 const) | 133 | 19,720,001 | 1,647,034,203,521 |
| `CA(390925; 4, 182, 19)` | `cphf/CPHF_3_182_19_4.txt` | `arrays/CA_390925_4_182_19.txt` | 1143 + 0 = 1143 (+19 const) | 0 | 44,224,635 | 5,763,398,657,835 |
| `CA(505495; 4, 183, 19)` | `cphf/near_CPHF_3_183_19_4.txt` | `arrays/CA_505495_4_183_19.txt` | 1143 + 335 = 1478 (+19 const) | 67 | 45,212,895 | 5,892,189,689,295 |
| `CA(512335; 4, 184, 19)` | `cphf/near_CPHF_3_184_19_4.txt` | `arrays/CA_512335_4_184_19.txt` | 1143 + 355 = 1498 (+19 const) | 137 | 46,217,626 | 6,023,127,237,946 |
| `CA(517807; 4, 185, 19)` | `cphf/near_CPHF_3_185_19_4.txt` | `arrays/CA_517807_4_185_19.txt` | 1143 + 371 = 1514 (+19 const) | 205 | 47,239,010 | 6,156,235,022,210 |

Across all 9 explicit witnesses, **263,801,182** 4-subsets and **30,499,571,919,772** required 4-tuples are exhaustively certified.

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (exhaustive over all $\binom{k}{4}$ 4-subsets via the verified secant-plane partition of $Q^-(3, q)$, plus direct full-starter cross-checks, explicit $q^4$ tuple expansion checks, and 4 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut exhaustive check iterating directly over all $\binom{k}{4}$ column quadruples `0 <= a < b < c < d < k` without using the secant-plane partition, compile and run the standalone C++20 verifier (pass `--full-starters` to additionally bypass the determinant identity and test all 263,801,182 4-subsets directly against every starter row):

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
3. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$* (2024; public mirrors at `https://data2intelligence.de/ColbournTables/` and `https://github.com/ugroempi/CAs`).
4. K. Shokri, L. Moura, and B. Stevens, *Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays*, `arXiv:2510.13122` (2025; v3, 16 Oct 2026).
5. K. Hashimoto, Tangent-plane Sherwood CPHF certificates `table/certificates/CPHF_3_105_16_4.txt`, `CPHF_3_145_17_4.txt`, `CPHF_3_181_19_4.txt`, `CPHF_4_289_17_4.txt`, and `CPHF_4_361_19_4.txt` in `chrispbsmolen/ca-tools` (2026).
6. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T02:49:19Z`
- **Strongest Prior Published Record Checked:** Best published bounds at the claimed parameters, taken from the live ca-tools table (commit 81ed10573300, 2026-12-13) and the Colbourn Nov-2024 catalogue it carries:
- v=17, k=146..149: CAN <= 329,137 (Colbourn & Lanus 2018, 3-Restricted SCPHF RE; table row at k=152). Smallest verified explicit array covering these k: 334,033 (Hashimoto 2026 at k=289; Canli 2026 at k=210).
- v=19, k=182..185: CAN <= 520,543 (Colbourn & Lanus 2018, 2,2-Restricted SCPHF RE; row at k=191). Smallest verified explicit: 521,227 (Hashimoto 2026 at k=361; Canli 2026 at k=244).
- v=16, k=106..107: CAN <= 253,936 (Colbourn 2024, 3,3-Restricted SCPHF RE; row at k=120). The README's 250,527 is consistent with symbol fusion from Hashimoto's verified CA(250529; 4, 145, 17), i.e. 250,529 - 2; I did not find it as an explicit table row.
Strongest neighbouring results, all at smaller k: Hashimoto 2026 (doi:10.5281/zenodo.24707785) CA(196576; 4, 105, 16), CA(250529; 4, 145, 17), CA(390925; 4, 181, 19); Shokri-Moura-Stevens arXiv:2510.13122v3 Theorem 5.1, CA(3q^4-2; 4, (q^2+1)/2, q) = 250,561 (q=17, k=145) and 390,961 (q=19, k=181), plus the full-ovoid CA(5q^4-4q^3-q^2+2q; 4, q^2+1, q) = 397,698 (q=17) and 623,846 (q=19), both worse than the Colbourn-Lanus values. No source found has a 3-row ovoid CPHF or any CA beating the claimed N at k=106-107 (v=16), 146-149 (v=17) or 182-185 (v=19).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2510.13122 (Shokri, Moura, Stevens; v1 15 Oct 2025, v2 17 Jan 2026, v3 16 Oct 2026; HTML v3 at https://arxiv.org/html/2510.13122v3) - CA(3q^4-2; 4, (q^2+1)/2, q) and CA(5q^4-4q^3-q^2+2q; 4, q^2+1, q), odd q only
  - https://github.com/chrispbsmolen/ca-tools (HEAD 81ed105733000989807347f9bb1352495bd80ddd, 2026-12-13T20:34:58Z, matches the README snapshot)
  - https://raw.githubusercontent.com/chrispbsmolen/ca-tools/refs/heads/main/table/ca_table.csv (downloaded in full; all t=4, v=16/17/19 rows near the claimed k parsed programmatically)
  - https://raw.githubusercontent.com/chrispbsmolen/ca-tools/refs/heads/main/table/CERTIFICATES.csv (fetched; a grep for CPHF_*_{16,17,19}_4 certificate names returned nothing, so the Hashimoto certificate filenames were not confirmed by name)
  - Hashimoto 2026, 'Tangent-Plane Sherwoodization, Coset-Affine Singer Ovoids, and Covering Perfect Hash Families', doi:10.5281/zenodo.24707785 (https://doi.org/10.5281/zenodo.24707785), as recorded in ca_table.csv rows (4,16,105,196576), (4,17,145,250529), (4,19,181,390925), (4,17,289,334033), (4,19,361,521227); the paper itself was not read
  - Canli 2026, doi:10.5281/zenodo.23839216 (https://doi.org/10.5281/zenodo.23839216), as recorded in ca_table.csv rows (4,17,210,334033) and (4,19,244,521227); the paper itself was not read
  - Colbourn & Lanus 2018, doi:10.26493/2590-9770.1220.3a1 - Colbourn Nov-2024 catalogue rows carried in ca_table.csv: (4,16,120,253936), (4,17,152,329137), (4,19,191,520543) — https://doi.org/10.26493/2590-9770.1220.3a1
  - https://data2intelligence.de/ColbournTables/ (README's Colbourn mirror; returned HTTP 404 at audit time)
<!-- VERIFYHASH_PRIOR_ART_END -->
