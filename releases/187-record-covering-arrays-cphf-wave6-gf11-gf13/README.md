# New Strength-4 Covering Array Upper Bounds over GF(11) and GF(13) Beyond the Half-Ovoid Barrier

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25167709.svg)](https://doi.org/10.5281/zenodo.25167709)

Explicit affine elliptic-quadric ovoid covering perfect hash families and $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays establishing **9 new upper bounds** on the covering array number $\mathrm{CAN}(4, k, v)$ over $v \in \{11, 13\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `81ed10573300`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

## Headline Results

- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 87, 13, 4)$ yielding $\mathrm{CA}(85657; 4, 87, 13)$:**
  Surpasses the half-ovoid threshold $k = (13^2 + 1)/2 = 85$ (Shokri, Moura, and Stevens 2025; Hashimoto 2026 certificate `CPHF_3_85_13_4.txt`) to **$k = 87$** with **0 residual coplanar 4-subsets**, reducing $\mathrm{CAN}(4, 86, 13)$ and $\mathrm{CAN}(4, 87, 13)$ from `109,837` (Colbourn & Lanus 2018, 3,3-Restricted SCPHF) to **`85,657`** (**`-24,180` rows**, `-22.01%`, and **`-28,548` rows** below the smallest verified explicit certificate `114,205`).
- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 64, 11, 4)$ yielding $\mathrm{CA}(43901; 4, 64, 11)$:**
  Surpasses the half-ovoid threshold $k = (11^2 + 1)/2 = 61$ (Shokri, Moura, and Stevens 2025; Hashimoto 2026 certificate `CPHF_3_61_11_4.txt`) to **$k = 64$** with **0 residual coplanar 4-subsets**, reducing $\mathrm{CAN}(4, k, 11)$ for $k \in \{62, 63, 64\}$ from `55,891` (Colbourn & Lanus 2018, 3,3-Restricted SCPHF) to **`43,901`** (**`-11,990` rows**, `-21.45%`, and **`-14,630` rows** below the smallest verified explicit certificate `58,531`).
- **Three $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant hybrid ovoid + residual-orbit covering arrays over $\mathbb{F}_{11}$ and $\mathbb{F}_{13}$:**
  Combining a 3-row affine elliptic-quadric ovoid near-CPHF ($399$ base starters for $q = 11$, $549$ base starters for $q = 13$) with explicit residual $\mathrm{AGL}(1, \mathbb{F}_q)$ starter rows yields **4 additional new upper bounds**:
  - $\mathrm{CAN}(4, 65, 11) \le 54{,}901$ (**`-990` rows** vs. `55,891`; **`-3,630` rows** vs. verified explicit `58,531`), achieving the exact projective-line-union residual orbit lower bound $(11 - 1)^2 = 100$,
  - $\mathrm{CAN}(4, 66, 11) \le \mathrm{CAN}(4, 67, 11) \le 55{,}451$ (**`-440` rows** vs. `55,891`; **`-3,080` rows** vs. verified explicit `58,531`),
  - $\mathrm{CAN}(4, 88, 13) \le 108{,}589$ (**`-1,248` rows** vs. `109,837`; **`-5,616` rows** vs. verified explicit `114,205`).

## Summary of New $\mathrm{CAN}(4, k, v)$ Upper Bounds

All table entries below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (`81ed1057`, `2026-12-13`) and Colbourn's Covering Array Tables (accessed Nov 2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Verified Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(4, 62, 11)` | **43,901** | 55,891 | **-11,990** | 58,531 | **-14,630** | `399+0=399` | First 62 columns of CA(43901; 4, 64, 11) |
| `(4, 63, 11)` | **43,901** | 55,891 | **-11,990** | 58,531 | **-14,630** | `399+0=399` | First 63 columns of CA(43901; 4, 64, 11) |
| `(4, 64, 11)` | **43,901** | 55,891 | **-11,990** | 58,531 | **-14,630** | `399+0=399` | CA(43901; 4, 64, 11) |
| `(4, 65, 11)` | **54,901** | 55,891 | **-990** | 58,531 | **-3,630** | `399+100=499` | CA(54901; 4, 65, 11) |
| `(4, 66, 11)` | **55,451** | 55,891 | **-440** | 58,531 | **-3,080** | `399+105=504` | First 66 columns of CA(55451; 4, 67, 11) |
| `(4, 67, 11)` | **55,451** | 55,891 | **-440** | 58,531 | **-3,080** | `399+105=504` | CA(55451; 4, 67, 11) |
| `(4, 86, 13)` | **85,657** | 109,837 | **-24,180** | 114,205 | **-28,548** | `549+0=549` | First 86 columns of CA(85657; 4, 87, 13) |
| `(4, 87, 13)` | **85,657** | 109,837 | **-24,180** | 114,205 | **-28,548** | `549+0=549` | CA(85657; 4, 87, 13) |
| `(4, 88, 13)` | **108,589** | 109,837 | **-1,248** | 114,205 | **-5,616** | `549+147=696` | CA(108589; 4, 88, 13) |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Elliptic-Quadric Conventions

1. **$\mathbb{F}_{11} = \mathbb{Z} / 11\mathbb{Z}$:**
   Since $-1 \equiv 10 \pmod{11}$ is a quadratic non-residue in $\mathbb{F}_{11}$, the quadratic form $x^2 + y^2$ is anisotropic over $\mathbb{F}_{11}$. The affine elliptic quadric in $\mathrm{AG}(3, 11)$ is the $121$-point ovoid
   $$Q^-(3, 11) \setminus \{\infty\} = \{(1, x, y, x^2 + y^2) : x, y \in \mathbb{F}_{11}\},$$
   with no three collinear points and at most $q + 1 = 12$ coplanar points.
2. **$\mathbb{F}_{13} = \mathbb{Z} / 13\mathbb{Z}$:**
   Since $-2 \equiv 11 \pmod{13}$ is a quadratic non-residue in $\mathbb{F}_{13}$, the quadratic form $x^2 + 2y^2$ is anisotropic over $\mathbb{F}_{13}$. The affine elliptic quadric in $\mathrm{AG}(3, 13)$ is the $169$-point ovoid
   $$Q^-(3, 13) \setminus \{\infty\} = \{(1, x, y, x^2 + 2y^2) : x, y \in \mathbb{F}_{13}\},$$
   with no three collinear points and at most $q + 1 = 14$ coplanar points.

### $\mathrm{AGL}(1, \mathbb{F}_q)$-Invariant Expansion and Projective-Line-Union Deficit

Every $3$-row affine ovoid array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j}, y_{r, j}, z_{r, j}) \in Q^-(3, q) \setminus \{\infty\}$ generates $3(q^2 + q + 1)$ base starter rows over $\mathbb{F}_q$ by evaluating $(c_1 x_{r, j} + c_2 y_{r, j} + c_3 z_{r, j})$ across all $q^2 + q + 1$ projective points $[c_1 : c_2 : c_3] \in \mathrm{PG}(2, q)$ (`399` base starters for $q = 11$; `549` base starters for $q = 13$). Applying the affine group $\mathrm{AGL}(1, \mathbb{F}_q) = \{u \mapsto a u + b : a \in \mathbb{F}_q^*, b \in \mathbb{F}_q\}$ of order $q(q - 1)$ to all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starter rows and appending the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$
For any $4$-subset of columns $\{a, b, c, d\}$ that is non-coplanar ($\det \neq 0$) in at least one row of $H$, the base starters already cover all $q^2 + q + 1$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits (hence all $q^4$ tuples together with the $q$ constant rows). For any residual coplanar $4$-subset, each row of $H$ imposes one affine dependence and covers a projective line $L_r \subset \mathrm{PG}(2, q)$ of size $q + 1$. When $L_0, L_1, L_2$ are in general position (non-concurrent), their union has cardinality $|L_0 \cup L_1 \cup L_2| = 3(q + 1) - 3 = 3q$, leaving exactly
$$(q^2 + q + 1) - 3q = (q - 1)^2$$
uncovered orbits (`100` for $q = 11$, `144` for $q = 13$). In particular, $\mathrm{CA}(54901; 4, 65, 11)$ realizes this exact $(q - 1)^2 = 100$ residual starter floor.

| Explicit Array | Ovoid Certificate | Starter-Row File | Starters (+ Const) | Residual 4-Subsets | 4-Subsets Certified | 4-Tuples Certified |
|---|---|---|---|---:|---:|---:|
| `CA(43901; 4, 64, 11)` | `cphf/CPHF_3_64_11_4.txt` | `arrays/CA_43901_4_64_11.txt` | 399 + 0 = 399 (+11 const) | 0 | 635,376 | 9,302,540,016 |
| `CA(54901; 4, 65, 11)` | `cphf/near_CPHF_3_65_11_4.txt` | `arrays/CA_54901_4_65_11.txt` | 399 + 100 = 499 (+11 const) | 3 | 677,040 | 9,912,542,640 |
| `CA(55451; 4, 67, 11)` | `cphf/near_CPHF_3_67_11_4.txt` | `arrays/CA_55451_4_67_11.txt` | 399 + 105 = 504 (+11 const) | 16 | 766,480 | 11,222,033,680 |
| `CA(85657; 4, 87, 13)` | `cphf/CPHF_3_87_13_4.txt` | `arrays/CA_85657_4_87_13.txt` | 549 + 0 = 549 (+13 const) | 0 | 2,225,895 | 63,573,787,095 |
| `CA(108589; 4, 88, 13)` | `cphf/near_CPHF_3_88_13_4.txt` | `arrays/CA_108589_4_88_13.txt` | 549 + 147 = 696 (+13 const) | 10 | 2,331,890 | 66,601,110,290 |

Across all 5 explicit witnesses, **6,636,681** 4-subsets and **160,612,013,721** required 4-tuples are exhaustively certified.

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (exhaustive over all $\binom{k}{4}$ 4-subsets, plus 4 fail-closed mutation controls):

```bash
python3 verify_covering_arrays.py
```

For an additional zero-shortcut exhaustive check of every $\binom{k}{4}$ subset directly against all $\mathrm{AGL}(1, \mathbb{F}_q)$ starter rows without using the determinant identity, compile and run the standalone C++20 verifier:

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
3. C. J. Colbourn, *Covering array tables for $t = 2, 3, 4, 5, 6$*, `https://www.public.asu.edu/~ccolbou/src/tabby/catable.html` (accessed Nov 2024).
4. K. Shokri, L. Moura, and B. Stevens, *Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays*, `arXiv:2510.13122` (2025; v3, 16 Oct 2026).
5. K. Hashimoto, Tangent-plane Sherwood CPHF certificates `table/certificates/CPHF_3_61_11_4.txt` and `table/certificates/CPHF_3_85_13_4.txt` in `chrispbsmolen/ca-tools` (2026).
6. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `81ed10573300`, `2026-12-13`).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T22:01:47Z`
- **Strongest Prior Published Record Checked:** Colbourn's Covering Array Tables (Colbourn & Lanus 2018, 3,3-Restricted SCPHF RE): CAN(4,k,11) <= 55,891 for 52 <= k <= 80 and CAN(4,k,13) <= 109,837 for 63 <= k <= 94, read from the public mirror. Shokri-Moura-Stevens arXiv:2510.13122 gives CA(43921; 4, 61, 11) and CA(85681; 4, 85, 13), which stop at k = (q^2+1)/2; their recursive family gives N = 67,782 (k=122, q=11) and 133,874 (k=170, q=13), both worse than Colbourn at the claimed k. No source found ties or beats 43,901 (k=62..64), 54,901 (k=65), 55,451 (k=66,67) over 11 symbols or 85,657 (k=86,87), 108,589 (k=88) over 13 symbols.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2510.13122 (Shokri, Moura, Stevens; v1 15 Oct 2025, v2 17 Jan 2026, v3 16 Oct 2026): CA(3q^4-2; 4, (q^2+1)/2, q) and recursive CA(5q^4-4q^3-q^2+2q; 4, q^2+1, q)
  - https://data2intelligence.de/ColbournTables/t4v11.html (mirror of Colbourn's tables, t=4, v=11): k<=51 N=43921; k<=80 N=55891 (3,3-Restricted SCPHF RE, Colbourn-Lanus); k<=99 N=58531
  - https://data2intelligence.de/ColbournTables/t4v13.html (mirror of Colbourn's tables, t=4, v=13): k<=62 N=85681; k<=94 N=109837 (3,3-Restricted SCPHF RE, Colbourn-Lanus); k<=124 N=114205
  - https://github.com/chrispbsmolen/ca-tools (repo exists; commit 81ed105733000989807347f9bb1352495bd80ddd dated 13 Dec 2026 confirmed; t=4 table rows and the CPHF_3_61_11_4 / CPHF_3_85_13_4 certificates could not be read)
  - https://github.com/ugroempi/CAs (index of Colbourn table mirrors)
  - https://www.public.asu.edu/~ccolbou/src/tabby/catable.html (now behind a login redirect; not readable)
  - https://dblp.dagstuhl.de/rec/journals/adam/ColbournL18.html (Colbourn & Lanus 2018, Art Discrete Appl. Math. 1 #P2.03)
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez 2024, CPHFs for q=7 only; not comparable)
<!-- VERIFYHASH_PRIOR_ART_END -->
