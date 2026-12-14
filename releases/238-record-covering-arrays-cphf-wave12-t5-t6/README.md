# New Strength-5 and Strength-6 Covering Array Upper Bounds over GF(16), GF(17), GF(19), GF(23), and GF(25)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25191523.svg)](https://doi.org/10.5281/zenodo.25191523)

This release provides **7 explicit, exhaustively certified 3-block affine covering perfect hash families** $\mathrm{CPHF}(3; k, q, t)$ yielding **7 new covering array upper bounds** across strengths $t \in \{5, 6\}$ and prime-power alphabets $q \in \{16, 17, 19, 23, 25\}$, reducing the live covering array tables by **-470,905,588 rows in aggregate** (and by **-4,938,886,918 rows** relative to the verified-explicit tier).

Every single one of the **28,905,410** column $t$-subsets (**3,747,729,724,254,280** symbol $t$-tuples in total) is certified exhaustively with zero sampling by both a standalone zero-dependency Python 3 verifier and an independent C++20 direct $t \times t$ Gaussian-elimination verifier.

## Main Results

All live baselines are taken verbatim from `chrispbsmolen/ca-tools` (`table/ca_frame.csv` and `table/ca_table.csv`, commit `81ed105733000989807347f9bb1352495bd80ddd`, `2026-12-13`), which mirrors Colbourn's Covering Array Tables (2024) together with all recent verified submissions (including Bai 2026a, 2026b). At every claimed $(t, k, q)$, `ca_frame.csv` and `ca_table.csv` agree identically on the stair-step upper bound $\min_{k' \ge k} N(t, k', q)$.

| New Covering Array | $t$ | $k$ | $q$ | $(d_{01},d_{02},d_{12},d_{012})$ | Exact Row Formula | Live `ca-tools` Best | Delta vs Live | Verified-Explicit Tier (Delta) | $\binom{k}{t}$ Certified |
|---|---:|---:|---:|:---:|---|---:|---:|---:|---:|
| `CA(50,266,096; 6, 34, 16)` | 6 | 34 | 16 | `(4,1,1,1)` | $3\cdot 16^6 - 16^4 - 16$ | 66,060,256 ($k'=35$, 5-Restricted SCPHF RE (CL)) | **-15,794,160** | 234,880,816 (-184,614,720) | 1,344,904 |
| `CA(72,329,169; 6, 34, 17)` | 6 | 34 | 17 | `(4,1,1,1)` | $3\cdot 17^6 - 17^4 - 17$ | 93,710,545 ($k'=35$, 5,5-Restricted SCPHF RE (CL)) | **-21,381,376** | 337,925,745 (-265,596,576) | 1,344,904 |
| `CA(141,007,303; 6, 37, 19)` | 6 | 37 | 19 | `(4,1,1,1)` | $3\cdot 19^6 - 19^4 - 19$ | 183,231,307 ($k'=37$, 5,5-Restricted SCPHF RE (CL)) | **-42,224,004** | 658,642,087 (-517,634,784) | 2,324,784 |
| `CA(443,827,803; 6, 43, 23)` | 6 | 43 | 23 | `(4,1,1,1)` | $3\cdot 23^6 - 23^4 - 23$ | 585,707,167 ($k'=45$, 5-Restricted SCPHF RE (CL)) | **-141,879,364** | 1,924,466,281 (-1,480,638,478) | 6,096,454 |
| `CA(732,031,225; 6, 47, 25)` | 6 | 47 | 25 | `(4,1,1,1)` | $3\cdot 25^6 - 25^4 - 25$ | 966,796,825 ($k'=49$, 5-Restricted SCPHF RE (CL)) | **-234,765,600** | 3,173,827,825 (-2,441,796,600) | 10,737,573 |
| `CA(19,308,983; 5, 53, 23)` | 5 | 53 | 23 | `(1,1,1,1)` | $3\cdot 23^5 - 2\cdot 23$ | 25,185,667 ($k'=72$, 4,4-Restricted SCPHF RE (CL)) | **-5,876,684** | 38,617,943 (-19,308,960) | 2,869,685 |
| `CA(29,296,825; 5, 57, 25)` | 5 | 57 | 25 | `(1,1,1,1)` | $3\cdot 25^5 - 2\cdot 25$ | 38,281,225 ($k'=76$, 4,4-Restricted SCPHF RE (CL)) | **-8,984,400** | 58,593,625 (-29,296,800) | 4,187,106 |

**Aggregate totals across all 7 arrays:**
- **Aggregate row reduction vs live `ca-tools` (`ca_frame.csv` / `ca_table.csv`):** **-470,905,588 rows**
- **Aggregate row reduction vs `VERIFIED`-tier explicit arrays:** **-4,938,886,918 rows**
- **Total column $t$-subsets exhaustively certified:** **28,905,410** (0 uncovered)
- **Total symbol $t$-tuples certified:** **3,747,729,724,254,280**

## Comparison with Recent Algebraic-Curve and Singer-Cycle Bounds

All 7 arrays strictly exceed the column lengths of the recent two-block algebraic-curve and Singer-cycle constructions of Bai (2026a, 2026b), as well as all symbol-fused arrays derived from them over larger prime powers $q' > q$:

- **Strength $t = 6$ ($q \in \{16, 17, 19, 23, 25\}$):** Bai (2026b, Theorem 5.2 and Corollary 6.5) constructs two-block genus-2 covering arrays $\mathrm{CA}(2q^t - q^{t-2}; t, n, q)$ on $n \le N_q(2)$ rational points, where the maximum point counts are $N_{16}(2) = 33$, $N_{17}(2) = 32$, $N_{19}(2) = 36$, $N_{23}(2) = 42$, and $N_{25}(2) = 46$ (the pencil-column extension of Bai 2026b Theorem 4.1 applies only to genus-1 elliptic arrays, which have $N_q(1) \le q + 1 + \lfloor 2\sqrt{q}\rfloor < N_q(2)$). Every strength-6 array in this release has $k > N_q(2)$ ($k = 34, 34, 37, 43, 47$), and also strictly improves upon symbol-fusion of larger-field genus-2 arrays:
  - For $(6, 43, 23)$: $443{,}827{,}803 < 487{,}890{,}621 = (2\cdot 25^6 - 25^4) - 4$ (fused from $q' = 25$, saving $44{,}062{,}818$ rows even against fused genus-2).
  - For $(6, 47, 25)$: $732{,}031{,}225 < 774{,}309{,}533 = (2\cdot 27^6 - 27^4) - 4$ (fused from $q' = 27$, saving $42{,}278{,}308$ rows even against fused genus-2).
- **Strength $t = 5$ ($q \in \{23, 25\}$):** Bai (2026a) constructs two-orbit Singer covering arrays of length $k = 2q + 2$ ($k = 48$ for $q = 23$, $k = 52$ for $q = 25$), and Wagner, Colbourn & Simos (2022) reach $k = 51$ ($q = 23$) and $k = 54$ ($q = 25$) via 3-row IPO CPHFs. Our arrays reach $k = 53$ ($q = 23$) and $k = 57$ ($q = 25$), strictly exceeding both limits as well as $q' = 27$ two-orbit Singer fusion ($k = 2\cdot 27 + 2 = 56 < 57$ for $q = 25$, and $19{,}308{,}983 < 28{,}697{,}779$ for $q = 23$).

## Mathematical Specification

Each certificate `arrays/CPHF_3_<k>_<q>_<t>.txt` specifies three $t \times k$ generator matrices $G_0, G_1, G_2 \in \mathbb{F}_q^{t \times k}$ (stored as three rows of $k$ column tuples in $\mathbb{F}_q^t$) with the following intrinsic properties:

1. **Affine Normalization ($q$ Constant Rows):** Every column of every block has leading coordinate $1 \in \mathbb{F}_q$, so the all-ones vector $\mathbf{1} \in \mathbb{F}_q^k$ belongs to $V_0 \cap V_1 \cap V_2$, where $V_r = \mathrm{RowSpace}(G_r) \subset \mathbb{F}_q^k$, and all $q$ constant rows $(a, a, \dots, a)$ ($a \in \mathbb{F}_q$) are included in the array.
2. **Full Block Rank and Covering Condition:** Each $G_r$ has rank $t$, and for every $t$-subset $S \subset \{0, \dots, k - 1\}$, at least one $t \times t$ submatrix $G_r|_S$ ($r \in \{0, 1, 2\}$) is invertible over $\mathbb{F}_q$. Because $u \mapsto u^\top G_r|_S$ is then a bijection $\mathbb{F}_q^t \to \mathbb{F}_q^t$, every symbol $t$-tuple in $\mathbb{F}_q^t$ appears on $S$ in the union of row spaces
   $$\mathcal{A} = V_0 \cup V_1 \cup V_2 \subset \mathbb{F}_q^k.$$
3. **Exact Inclusion-Exclusion Row Count:** Letting $d_{ij} = \dim_{\mathbb{F}_q}(V_i \cap V_j)$ and $d_{012} = \dim_{\mathbb{F}_q}(V_0 \cap V_1 \cap V_2)$, the cardinality of $\mathcal{A}$ is given exactly by
   $$N = |V_0 \cup V_1 \cup V_2| = 3 q^t - q^{d_{01}} - q^{d_{02}} - q^{d_{12}} + q^{d_{012}}.$$
   - For all five strength-6 arrays, $V_0$ and $V_1$ share a $4$-dimensional subspace containing $\mathbf{1}$ ($d_{01} = 4$, $d_{02} = d_{12} = d_{012} = 1$), giving the subspace-restricted size $N = 3q^6 - q^4 - q$ (saving $q^4 - q$ rows relative to $3q^6 - 2q$).
   - For both strength-5 arrays, $d_{01} = d_{02} = d_{12} = d_{012} = 1$, giving $N = 3q^5 - 2q$.

### Finite-Field Representations

- $\mathbb{F}_{16} = \mathbb{F}_2[x] / (x^4 + x + 1)$, integer encoding $a_0 + 2a_1 + 4a_2 + 8a_3$.
- $\mathbb{F}_{17} = \mathbb{Z}/17\mathbb{Z}$, $\mathbb{F}_{19} = \mathbb{Z}/19\mathbb{Z}$, $\mathbb{F}_{23} = \mathbb{Z}/23\mathbb{Z}$.
- $\mathbb{F}_{25} = \mathbb{F}_5[w] / (w^2 - 2)$, integer encoding $a_0 + 5a_1$.

## Independent Verification

### Zero-Dependency Python 3 Verifier (~6 seconds for all 28,905,410 subsets)

```bash
python3 verify_covering_arrays.py
```

Checks finite-field axioms for all five fields, SHA-256 digests, block ranks, exact intersection dimensions $(d_{01}, d_{02}, d_{12}, d_{012})$, inclusion-exclusion row counts, 100% exhaustive certification of all 28,905,410 column $t$-subsets, direct $t \times t$ matrix-inversion surjectivity cross-checks on 200 subsets per array, and two fail-closed mutation controls.

### Direct C++20 Exhaustive Verifier (~1 second)

```bash
g++ -O3 -std=c++20 -fopenmp verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact
./verify_covering_arrays_exact
```

Independently checks all 28,905,410 column $t$-subsets by direct $t \times t$ Gaussian elimination over $\mathbb{F}_q$ without using any affine reduction shortcut.

## Files

- `arrays/CPHF_3_<k>_<q>_<t>.txt` — 7 explicit 3-block affine CPHF certificates.
- `arrays/index.json` — machine-readable metadata, exact intersection dimensions, live baselines, and SHA-256 checksums.
- `verify_covering_arrays.py` — standalone zero-dependency Python 3 exhaustive verifier.
- `verify_covering_arrays_exact.cpp` — standalone zero-dependency C++20 direct exhaustive verifier.
- `SHA256SUMS` — cryptographic integrity manifest.

## References

1. G. B. Sherwood, S. S. Martirosyan, and C. J. Colbourn, *"Covering arrays of higher strength from permutation vectors"*, Journal of Combinatorial Designs 14(3) (2006) 202–213.
2. C. J. Colbourn and E. Lanus, *"Subspace restrictions and affine composition for covering perfect hash families"*, The Art of Discrete and Applied Mathematics 1 (2018) #P2.03, doi:10.26493/2590-9770.1220.3a1.
3. M. Wagner, C. J. Colbourn, and D. E. Simos, *"In-parameter-order strategies for covering perfect hash families"*, Applied Mathematics and Computation 421 (2022) 126952.
4. X. Bai, *"Two-row covering perfect hash families from Singer cycles and an improved table of covering arrays"*, Zenodo (2026a), doi:10.5281/zenodo.23787053.
5. X. Bai, *"Two-block covering arrays from elliptic curves and curves of genus two"*, Zenodo (2026b), doi:10.5281/zenodo.24055371.
6. C. Smolen, *ca-tools: a maintained table of covering arrays* (`https://github.com/chrispbsmolen/ca-tools`, commit `81ed105733000989807347f9bb1352495bd80ddd`, `2026-12-13`), doi:10.5281/zenodo.24229301.
7. K. A. Bush, *"Orthogonal arrays of index unity"*, Annals of Mathematical Statistics 23(3) (1952) 426–434.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T12:23:50Z`
- **Strongest Prior Published Record Checked:** The strongest prior results are the live ca-tools table at commit 81ed1057, which mirrors the Colbourn CA Tables, Colbourn–Lanus restricted SCPHF RE constructions and the Wagner–Colbourn–Simos 2022 IPO CPHFs. Stair-step bounds there: CA(66,060,256;6,35,16), CA(93,710,545;6,35,17), CA(183,231,307;6,37,19), CA(585,707,167;6,45,23), CA(966,796,825;6,49,25), CA(25,185,667;5,72,23) and CA(38,281,225;5,76,25). All are CITED-tier '5-Restricted', '5,5-Restricted' or '4,4-Restricted SCPHF RE (CL)' entries. I parsed both CSVs independently and they match the README exactly. All 7 new arrays are strictly smaller at the same or larger k.
- **Live External Sources Checked:**
  - https://github.com/chrispbsmolen/ca-tools (raw table/ca_frame.csv and table/ca_table.csv at commit 81ed105733000989807347f9bb1352495bd80ddd, downloaded and parsed independently)
  - https://par.nsf.gov/servlets/purl/10358880 (Wagner, Colbourn, Simos, In-parameter-order strategies for CPHFs, AMC 421 (2022) 126952)
  - https://doi.org/10.26493/2590-9770.1220.3a1 (Colbourn & Lanus, Subspace restrictions and affine composition for CPHFs, ADAM 2018)
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez 2024, CPHFs of order 7, t=3..6; only q=7, so it does not apply here)
  - https://par.nsf.gov//servlets/purl/10573250 (Colbourn, probabilistic bounds for CPHFs of arbitrary index)
  - https://arxiv.org/abs/2510.17596 (Hiess & Kampel 2025, exact CANs; does not apply here)
  - https://arxiv.org/pdf/1708.07828 (Covering arrays from maximal sequences over finite fields)
  - https://math.nist.gov/coveringarrays/coveringarray.html (NIST covering array tables)
<!-- VERIFYHASH_PRIOR_ART_END -->
