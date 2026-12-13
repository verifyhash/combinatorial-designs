# New Strength-4 Covering Array Upper Bounds over GF(8) and GF(9) from Affine Elliptic-Quadric Ovoid CPHFs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25160383.svg)](https://doi.org/10.5281/zenodo.25160383)

Explicit affine elliptic-quadric ovoid covering perfect hash families and $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant covering arrays establishing **7 new upper bounds** on the covering array number $\mathrm{CAN}(4, k, v)$ over $v \in \{8, 9\}$ relative to both the live `chrispbsmolen/ca-tools` benchmark table (commit `ca0442503c8f`, `2026-12-13`) and Colbourn's Covering Array Tables (2024).

## Headline Results

- **Exact 3-row affine elliptic-quadric ovoid $\mathrm{CPHF}(3; 47, 9, 4)$ yielding $\mathrm{CA}(19665; 4, 47, 9)$:**
  Extends the 3-row affine elliptic-quadric ovoid threshold over $\mathbb{F}_9$ from $k = 46$ (Hashimoto 2026, Proposition 4.5, `doi:10.5281/zenodo.24707785`) to **$k = 47$** with **0 residual coplanar 4-subsets**, improving $\mathrm{CAN}(4, 47, 9)$ from `24,777` (Colbourn & Lanus 2018, 3,3-Restricted SCPHF) to **`19,665`** (**`-5,112` rows**, `-20.63%`, and **`-6,552` rows** below the smallest archived explicit construction `26,217`).
- **Four $\mathrm{AGL}(1, \mathbb{F}_q)$-invariant hybrid ovoid + residual-orbit covering arrays over $\mathbb{F}_8$ and $\mathbb{F}_9$:**
  Combining a 3-row affine elliptic-quadric ovoid near-CPHF ($219$ base starters for $q = 8$, $273$ base starters for $q = 9$) with exact residual $\mathrm{AGL}(1, \mathbb{F}_q)$ starter rows yields **6 additional new upper bounds**:
  - $\mathrm{CAN}(4, 48, 9) \le \mathrm{CAN}(4, 49, 9) \le 24{,}273$ (**`-504` rows** vs. `24,777`; **`-1,944` rows** vs. explicit `26,217`),
  - $\mathrm{CAN}(4, 43, 8) \le 15{,}016$ (**`-336` rows** vs. `15,352`; **`-1,344` rows** vs. explicit `16,360`),
  - $\mathrm{CAN}(4, 44, 8) \le \mathrm{CAN}(4, 45, 8) \le 15{,}128$ (**`-224` rows** vs. `15,352`; **`-1,232` rows** vs. explicit `16,360`),
  - $\mathrm{CAN}(4, 46, 8) \le 15{,}240$ (**`-112` rows** vs. `15,352`; **`-1,120` rows** vs. explicit `16,360`).

## Summary of New $\mathrm{CAN}(4, k, v)$ Upper Bounds

All numbers below are generated programmatically from [`arrays/index.json`](arrays/index.json). Baselines are the exact published values from `chrispbsmolen/ca-tools` (`ca044250`, 2026-12-13) and Colbourn's Covering Array Tables (accessed Nov 2024).

| $(t, k, v)$ | New $N$ | Live Best (`ca-tools` / Colbourn) | $\Delta$ vs. Live Best | Smallest Archived Explicit (`ca-tools`) | $\Delta$ vs. Explicit | $\mathrm{AGL}(1, \mathbb{F}_q)$ Starters | Explicit Witness |
|---|---:|---:|---:|---:|---:|---|---|
| `(4, 47, 9)` | **19,665** | 24,777 | **-5,112** | 26,217 | **-6,552** | `273+0=273` | CA(19665; 4, 47, 9) |
| `(4, 48, 9)` | **24,273** | 24,777 | **-504** | 26,217 | **-1,944** | `273+64=337` | First 48 columns of CA(24273; 4, 49, 9) |
| `(4, 49, 9)` | **24,273** | 24,777 | **-504** | 26,217 | **-1,944** | `273+64=337` | CA(24273; 4, 49, 9) |
| `(4, 43, 8)` | **15,016** | 15,352 | **-336** | 16,360 | **-1,344** | `219+49=268` | CA(15016; 4, 43, 8) |
| `(4, 44, 8)` | **15,128** | 15,352 | **-224** | 16,360 | **-1,232** | `219+51=270` | First 44 columns of CA(15128; 4, 45, 8) |
| `(4, 45, 8)` | **15,128** | 15,352 | **-224** | 16,360 | **-1,232** | `219+51=270` | CA(15128; 4, 45, 8) |
| `(4, 46, 8)` | **15,240** | 15,352 | **-112** | 16,360 | **-1,120** | `219+53=272` | CA(15240; 4, 46, 8) |

## Explicit Witnesses and Algebraic Structure

### Finite-Field and Elliptic-Quadric Conventions

1. **$\mathbb{F}_8 = \mathbb{F}_2[u] / (u^3 + u + 1)$:**
   Field elements are encoded as integers $0, \dots, 7$ via $c_0 + 2 c_1 + 4 c_2$ ($c_i \in \mathbb{F}_2$). The affine elliptic quadric in $\mathrm{AG}(3, 8)$ is the $64$-point ovoid
   $$Q^-(3, 8) \setminus \{\infty\} = \{(1, x, y, x^2 + xy + y^2) : x, y \in \mathbb{F}_8\},$$
   with no three collinear points and at most $q + 1 = 9$ coplanar points.
2. **$\mathbb{F}_9 = \mathbb{F}_3[i] / (i^2 + 1)$:**
   Field elements are encoded as integers $0, \dots, 8$ via $a_0 + 3 a_1$ ($a_0, a_1 \in \mathbb{F}_3$), so $4 = 1 + i$ is a non-square in $\mathbb{F}_9$. The affine elliptic quadric in $\mathrm{AG}(3, 9)$ is the $81$-point ovoid
   $$Q^-(3, 9) \setminus \{\infty\} = \{(1, x, y, x^2 - (1 + i) y^2) : x, y \in \mathbb{F}_9\},$$
   with no three collinear points and at most $q + 1 = 10$ coplanar points.

### $\mathrm{AGL}(1, \mathbb{F}_q)$-Invariant Expansion

Every $3$-row affine ovoid array $H = (p_{r, j})$ with $p_{r, j} = (1, x_{r, j}, y_{r, j}, z_{r, j}) \in Q^-(3, q) \setminus \{\infty\}$ generates $3(q^2 + q + 1)$ base starter rows over $\mathbb{F}_q$ by evaluating $(c_1 x_{r, j} + c_2 y_{r, j} + c_3 z_{r, j})$ across all $q^2 + q + 1$ projective points $[c_1 : c_2 : c_3] \in \mathrm{PG}(2, q)$ (`219` base starters for $q = 8$; `273` base starters for $q = 9$). Applying the affine group $\mathrm{AGL}(1, \mathbb{F}_q) = \{u \mapsto a u + b : a \in \mathbb{F}_q^*, b \in \mathbb{F}_q\}$ of order $q(q - 1)$ to all $S = S_{\mathrm{base}} + S_{\mathrm{res}}$ starter rows and appending the $q$ constant rows produces a covering array of exact size
$$N = S \cdot q(q - 1) + q.$$
For any $4$-subset of columns $\{a, b, c, d\}$ that is non-coplanar ($\det \neq 0$) in at least one row of $H$, the base starters already cover all $q^2 + q + 1$ non-constant $\mathrm{AGL}(1, \mathbb{F}_q)$-orbits (hence all $q^4$ tuples). For any residual coplanar $4$-subset in general position across the 3 rows, the 3 base rows cover $3q$ projective orbits (three lines in $\mathrm{PG}(2, q)$), leaving $(q - 1)^2$ uncovered orbits (`49` for $q = 8$, `64` for $q = 9$), which are covered by the explicit residual starter rows.

| Explicit Array | Ovoid Certificate | Starter-Row File | Starters (+ Const) | Residual 4-Subsets | 4-Subsets Certified | 4-Tuples Certified |
|---|---|---|---|---:|---:|---:|
| `CA(19665; 4, 47, 9)` | `cphf/CPHF_3_47_9_4.txt` | `arrays/CA_19665_4_47_9.txt` | 273 + 0 = 273 (+9 const) | 0 | 178,365 | 1,170,252,765 |
| `CA(24273; 4, 49, 9)` | `cphf/near_CPHF_3_49_9_4.txt` | `arrays/CA_24273_4_49_9.txt` | 273 + 64 = 337 (+9 const) | 4 | 211,876 | 1,390,118,436 |
| `CA(15016; 4, 43, 8)` | `cphf/near_CPHF_3_43_8_4.txt` | `arrays/CA_15016_4_43_8.txt` | 219 + 49 = 268 (+8 const) | 1 | 123,410 | 505,487,360 |
| `CA(15128; 4, 45, 8)` | `cphf/near_CPHF_3_45_8_4.txt` | `arrays/CA_15128_4_45_8.txt` | 219 + 51 = 270 (+8 const) | 4 | 148,995 | 610,283,520 |
| `CA(15240; 4, 46, 8)` | `cphf/near_CPHF_3_46_8_4.txt` | `arrays/CA_15240_4_46_8.txt` | 219 + 53 = 272 (+8 const) | 15 | 163,185 | 668,405,760 |

Across all 5 explicit witnesses, **825,831** 4-subsets and **4,344,547,841** required 4-tuples are exhaustively certified.

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (includes 4 fail-closed mutation controls):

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
4. K. Shokri, L. Moura, and B. Stevens, *Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays*, `arXiv:2510.13122` (2025; v3, Oct 2026).
5. K. Hashimoto, *Covering perfect hash families from anti-cocircular Moebius planes and elliptic-quadric sub-ovoids*, Zenodo (2026), `doi:10.5281/zenodo.24707785`.
6. C. P. Smolen, *ca-tools: Covering Array Tables and Verification Pipeline*, `https://github.com/chrispbsmolen/ca-tools` (commit `ca0442503c8f`, 2026-12-13).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T16:38:33Z`
- **Strongest Prior Published Record Checked:** For v=9 near k=47, the strongest published ovoid-type result I found is the half-ovoid CA(19681; 4, 41, 9) = 3q^4-2 (Shokri–Moura–Stevens arXiv:2510.13122; also tabulated in arXiv:1708.07828), which covers only k ≤ 41. The same paper's full-ovoid recursive CA(5q^4-4q^3-q^2+2q; 4, q^2+1, q) gives N = 29826 at k = 82 for q=9, which is larger than every bundle N. For k=47–49 (v=9) and k=43–46 (v=8), the best values the README cites are Colbourn & Lanus 2018 3,3-restricted SCPHF results: 24777 (v=9) and 15352 (v=8). I found no published 3-row CPHF(3; ≥47, 9, 4), and no CA beating 19665/24273 (v=9) or 15016/15128/15240 (v=8) at these k. The README cites a k=46 3-row ovoid CPHF to Hashimoto 2026 (Zenodo), which I could not retrieve online.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2510.13122v2 (Shokri, Moura, Stevens: anti-cocircular truncated Möbius planes, CA(3q^4-2; 4, (q^2+1)/2, q) and CA(5q^4-4q^3-q^2+2q; 4, q^2+1, q))
  - https://arxiv.org/pdf/1708.07828 (Covering arrays from maximal sequences over finite fields: half-ovoid CA(19681; 4, 41, 9))
  - https://www.public.asu.edu/~ccolbou/src/tabby/catable.html (Colbourn CA tables; Cloudflare/ASU login wall, could not be read)
  - https://github.com/chrispbsmolen/ca-tools (confirmed as the repo of the caverify/cafast R packages via CRAN https://stat.ethz.ch/CRAN/web/packages/caverify/index.html)
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez, CPHF-based improvements for v=7)
  - https://par.nsf.gov/servlets/purl/10358880 (IPO-based CPHF generation, strength 3)
  - https://par.nsf.gov//servlets/purl/10573250 (Colbourn 2024, CPHFs of arbitrary index)
  - https://arxiv.org/pdf/2210.11961 (mutually orthogoval planes / CPHF link)
<!-- VERIFYHASH_PRIOR_ART_END -->
