# New Upper Bounds for Quinary Covering Arrays $\mathrm{CAN}(4, k, 5)$ and $\mathrm{CAN}(6, k, 5)$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25156653.svg)](https://doi.org/10.5281/zenodo.25156653)

This release provides **12 explicit, independently verified quinary ($v = 5$) covering arrays** that establish **12 new best-known upper bounds** on covering array numbers $\mathrm{CAN}(t, k, 5)$:

- **9 strength-4 quinary parameters** $\mathrm{CAN}(4, k, 5)$ for $k \in \{28, 29, 46, 47, 48, 49, 50, 51, 52\}$ (reducing the best-known row counts by **20 to 100 rows** relative to both Colbourn's Covering Array Tables [1] and the live December 13, 2026 `ca-tools` catalogue [2], and by **597 to 1,317 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]).
- **3 strength-6 quinary parameters** $\mathrm{CAN}(6, k, 5)$ for $k \in \{17, 18, 22\}$ (reducing the best-known row counts by **960 to 2,080 rows** relative to both Colbourn's tables [1] and the live December 13, 2026 `ca-tools` catalogue [2], and by **180,200 to 194,720 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]).

Every array is archived in plain space-separated integer format over $\mathbb{F}_5 = \{0, 1, 2, 3, 4\}$, carries exact SHA-256 checksums, and is verified exhaustively across all **2,613,738,750** required $t$-tuples (**1,648,710** column $t$-subsets) by the standalone zero-dependency script [`verify_covering_arrays.py`](verify_covering_arrays.py).

> **Scope note:** These explicit arrays establish improved constructive upper bounds on $\mathrm{CAN}(t, k, 5)$; no claim of global optimality is made. The best-known proven lower bounds in the December 13, 2026 `ca-tools` table [2] are $\mathrm{CAN}(4, k, 5) \ge 750$ ($28 \le k \le 52$) and $\mathrm{CAN}(6, k, 5) \ge 18750$ ($17 \le k \le 22$).

## Summary of New Upper Bounds

| Array | Parameters $(t, k, v)$ | Explicit $N$ | Constant Rows | $\mathrm{AGL}(1, \mathbb{F}_5)$ | Colbourn Table (2024) | Live `ca-tools` Bound (2026-12-13) | Prior Smallest Explicit Array | $\Delta$ vs. Live | $\Delta$ vs. Colbourn | $\Delta$ vs. Explicit |
|---|---|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| [`CA(2205; 4, 28, 5)`](arrays/CA_2205_4_28_5.txt) | $(4, 28, 5)$ | **2205** | 5 | Yes | 2245 | 2245 | 3522 | **-40** | **-40** | **-1317** |
| [`CA(2225; 4, 29, 5)`](arrays/CA_2225_4_29_5.txt) | $(4, 29, 5)$ | **2225** | 5 | Yes | 2245 | 2245 | 3522 | **-20** | **-20** | **-1297** |
| [`CA(2765; 4, 46, 5)`](arrays/CA_2765_4_46_5.txt) | $(4, 46, 5)$ | **2765** | 5 | Yes | 2865 | 2865 | 3522 | **-100** | **-100** | **-757** |
| [`CA(2785; 4, 47, 5)`](arrays/CA_2785_4_47_5.txt) | $(4, 47, 5)$ | **2785** | 5 | Yes | 2865 | 2865 | 3522 | **-80** | **-80** | **-737** |
| [`CA(2825; 4, 48, 5)`](arrays/CA_2825_4_48_5.txt) | $(4, 48, 5)$ | **2825** | 5 | Yes | 2865 | 2865 | 3522 | **-40** | **-40** | **-697** |
| [`CA(2845; 4, 49, 5)`](arrays/CA_2845_4_49_5.txt) | $(4, 49, 5)$ | **2845** | 5 | Yes | 2865 | 2865 | 3522 | **-20** | **-20** | **-677** |
| [`CA(2865; 4, 50, 5)`](arrays/CA_2865_4_50_5.txt) | $(4, 50, 5)$ | **2865** | 5 | Yes | 2965 | 2965 | 3522 | **-100** | **-100** | **-657** |
| [`CA(2885; 4, 51, 5)`](arrays/CA_2885_4_51_5.txt) | $(4, 51, 5)$ | **2885** | 5 | Yes | 2965 | 2965 | 3522 | **-80** | **-80** | **-637** |
| [`CA(2925; 4, 52, 5)`](arrays/CA_2925_4_52_5.txt) | $(4, 52, 5)$ | **2925** | 5 | Yes | 2965 | 2965 | 3522 | **-40** | **-40** | **-597** |
| [`CA(55265; 6, 17, 5)`](arrays/CA_55265_6_17_5.txt) | $(6, 17, 5)$ | **55265** | 5 | Yes | 56245 | 56245 | 249985 | **-980** | **-980** | **-194720** |
| [`CA(58405; 6, 18, 5)`](arrays/CA_58405_6_18_5.txt) | $(6, 18, 5)$ | **58405** | 5 | Yes | 59365 | 59365 | 249985 | **-960** | **-960** | **-191580** |
| [`CA(69785; 6, 22, 5)`](arrays/CA_69785_6_22_5.txt) | $(6, 22, 5)$ | **69785** | 5 | Yes | 71865 | 71865 | 249985 | **-2080** | **-2080** | **-180200** |

## Intrinsic Algebraic Properties

Every array $A \in \mathbb{F}_5^{N \times k}$ in this archive satisfies the following exact structural invariants (all verified programmatically by [`verify_covering_arrays.py`](verify_covering_arrays.py)):

1. **Exact strength-$t$ coverage:** For every $t$-subset of columns $\{c_1, \dots, c_t\} \subseteq \{0, \dots, k - 1\}$, the projected $N \times t$ subarray contains every tuple in $\mathbb{F}_5^t$ at least once.
2. **Global affine invariance under $\mathrm{AGL}(1, \mathbb{F}_5)$:** Identifying the symbol set $\{0, 1, 2, 3, 4\}$ with $\mathbb{F}_5 = \mathbb{Z}/5\mathbb{Z}$, the row set of $A$ is closed under every global affine map $r \mapsto a \cdot r + b \pmod 5$ ($a \in \mathbb{F}_5^\times$, $b \in \mathbb{F}_5$).
3. **Full constant-row multiplicity:** Every array contains all $5$ constant rows $(c, c, \dots, c)$ for $c \in \mathbb{F}_5$, and zero duplicate rows. Because $\mathrm{AGL}(1, \mathbb{F}_5)$ acts freely on non-constant rows over $\mathbb{F}_5$, every non-constant orbit has size exactly $5 \cdot 4 = 20$, so $N \equiv 5 \pmod{20}$. Retaining all $5$ constant rows makes every array directly compatible with recursive and product constructions that exploit constant rows.
4. **Exact orbit-representative coverage equivalence:** Because the row set $R \subseteq \mathbb{F}_5^k$ is $\mathrm{AGL}(1, \mathbb{F}_5)$-invariant and contains all $5$ constant rows, a $t$-subset $S$ covers all $5^t$ tuples in $\mathbb{F}_5^t$ if and only if $R|_S$ contains all $(5^{t - 1} - 1) / 4$ normalized non-constant orbit representatives $(0, y_1, \dots, y_{t - 1})$ whose first nonzero coordinate equals $1$ (31 orbit representatives for $t = 4$ and 781 orbit representatives for $t = 6$).

## Independent Verification

Run the zero-dependency Python 3 verifier from the repository root:

```bash
python3 verify_covering_arrays.py
sha256sum -c SHA256SUMS
```

The verifier checks SHA-256 digests, dimensions, symbol ranges, uniqueness of rows, exact constant-row counts, full $\mathrm{AGL}(1, \mathbb{F}_5)$ closure on all $N$ rows, exhaustive strength-$t$ coverage over all $\binom{k}{t} 5^t$ required $t$-tuples (plus direct unreduced $5^4 = 625$ cross-verification on $\mathrm{CA}(2205; 4, 28, 5)$; pass `--unreduced-all` to run direct unreduced checks on every array), and mandatory negative (must-fail) mutation controls confirming that removing a single row breaks $\mathrm{AGL}(1, \mathbb{F}_5)$ closure and removing a single complete 20-row $\mathrm{AGL}(1, \mathbb{F}_5)$ orbit preserves affine closure while breaking strength-$t$ coverage.

## Repository Contents

- `arrays/CA_<N>_<t>_<k>_5.txt`: 12 explicit quinary covering arrays (one row per line, space-separated symbols in `0..4`).
- `arrays/index.json`: Machine-readable catalogue of parameters, verified invariants, baseline comparisons, and SHA-256 digests.
- `verify_covering_arrays.py`: Standalone zero-dependency exhaustive verifier and mutation test.
- `SHA256SUMS`, `CITATION.cff`, `.zenodo.json`, `LICENSE`.

## References

1. C. J. Colbourn, *Covering Array Tables for $t = 2, 3, 4, 5, 6$*, Arizona State University (`catable.html`, November 2024 snapshot archived in `chrispbsmolen/ca-tools` and `ugroempi/CAs`).
2. C. Smolen, *Covering Array Tools (`ca-tools` / `coveringarraytools.org`)*, live verified covering array catalogue (`table/ca_frame.csv`, `table/wanted.csv`, and `table/lower_bounds.csv`, commit `875c226d`, checked 2026-12-13).
3. C. J. Colbourn and E. Lanus, *"Subspace restrictions and affine composition for covering perfect hash families"*, The Art of Discrete and Applied Mathematics 1(2) (2018), #P2.03, DOI: `10.26493/2590-9770.1220.3a1`.
4. J. Torres-Jimenez and I. Izquierdo-Marquez, *"Improved covering arrays using covering perfect hash families with groups of restricted entries"*, Applied Mathematics and Computation 369 (2020), 124826, DOI: `10.1016/j.amc.2019.124826`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T14:08:23Z`
- **Strongest Prior Published Record Checked:** Live ca-tools table (chrispbsmolen/ca-tools table/ca_frame.csv, HEAD 7b343b60, 2026-12-13), which carries over the Colbourn table values: CAN(4,k,5) ≤ 2245 for k≤31, ≤ 2865 for 46≤k≤49 (Torres-Jimenez & Izquierdo-Marquez 2020, restricted CPHF), ≤ 2965 for 50≤k≤52 (Colbourn–Lanus 2018, 3,2-restricted SCPHF); CAN(6,17,5) ≤ 56245, CAN(6,18,5) ≤ 59365 (k≤20), CAN(6,22,5) ≤ 71865 (k≤24) (Torres-Jimenez & Izquierdo-Marquez 2020). All 12 new arrays are strictly smaller than these. No pending ca-tools submission, NIST IPOG-F table or 2025–2026 arXiv paper I found ties or beats them.
- **Live External Sources Checked:**
  - https://github.com/chrispbsmolen/ca-tools (table/ca_frame.csv at HEAD 7b343b60, 2026-12-13; repo tree)
  - https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_frame.csv
  - https://math.nist.gov/coveringarrays/ipof/tables/table.4.5.html
  - https://math.nist.gov/coveringarrays/ipof/tables/table.6.5.html
  - https://rdrr.io/cran/CAs/man/colbournBigFrame.html
  - https://arxiv.org/pdf/2510.13122
  - https://arxiv.org/pdf/2510.17596
  - https://www1.bht-berlin.de/FB_II/reports/Report-2026-001.pdf
<!-- VERIFYHASH_PRIOR_ART_END -->
