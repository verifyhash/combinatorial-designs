# Equal circles in a unit circular quadrant: 5 improved Packomania `ccq` packings (n = 245 to 413)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25202168.svg)](https://doi.org/10.5281/zenodo.25202168)

Author: VerifyHash (https://verifyhash.com, hello@verifyhash.com)

For each of 5 values of $n$ ($n \in \{245, 284, 350, 399, 413\}$), we provide an explicit packing of $n$ congruent non-overlapping circles inside the unit circular quadrant $Q = \{(x, y) \in \mathbb{R}^2 : x \ge 0,\; y \ge 0,\; x^2 + y^2 \le 1\}$ whose exact certified common radius $r$ strictly exceeds both the live Packomania `ccq` table value (https://www.packomania.com/ccq/, E. Specht, last table update `04-Jul-2011`, retrieved `2026-12-14`) and its monotone closure $\text{prior}(n) = \max_{m \ge n} r_{\text{live}}(m)$.

## Exact Algebraic Feasibility

Each centre coordinate $(x_i, y_i)$ and common radius $r$ is specified to 12 decimal places as an integer multiple of $S^{-1} = 10^{-12}$ ($X_i = S x_i$, $Y_i = S y_i$, $R = S r$). Feasibility in $Q$ is equivalent to three exact integer polynomial inequalities with zero floating-point rounding:

$$X_i \ge R, \qquad Y_i \ge R, \qquad X_i^2 + Y_i^2 \le (S - R)^2 \quad (1 \le i \le n),$$
$$(X_i - X_j)^2 + (Y_i - Y_j)^2 \ge 4 R^2 \quad (1 \le i < j \le n).$$

Because the area of the unit circular quadrant is $\pi/4$, the packing density of $n$ congruent circles of radius $r$ in $Q$ is the exact rational quantity $\eta = n\pi r^2 / (\pi/4) = 4 n r^2$. Every packing strictly beats $\text{prior}(n)$ by at least `+4.173e-8` ($n = 413$) and up to `+2.120e-6` ($n = 245$, `0.029434301223` $\to$ `0.029436421124`). The certified radii are strictly decreasing with $n$ across all 5 packings.

## Improved Packomania `ccq` Table Cells

| n | live table radius (12 dp) | full live / monotone prior (`radius.txt`) | certified new radius | gain over prior | density ($4nr^2$) |
|---:|---:|---:|---:|---:|---:|
| 245 | `0.029434301223` | `0.029434301223297864908324889617` | `0.029436421124` | `+2.120e-6` | `0.849173` |
| 284 | `0.027378621660` | `0.027378621660017680993898333014` | `0.027378805475` | `+1.838e-7` | `0.851544` |
| 350 | `0.024713739851` | `0.024713739851045203535994357092` | `0.024715761115` | `+2.021e-6` | `0.855216` |
| 399 | `0.023176899634` | `0.023176899634047446644971908724` | `0.023177125970` | `+2.263e-7` | `0.857338` |
| 413 | `0.022793277083` | `0.022793277083854117500339575094` | `0.022793318818` | `+4.173e-8` | `0.858272` |

## Verification

`python3 verify_circles_in_quadrant.py` checks all 5 coordinate files using zero-dependency arbitrary-precision integer arithmetic: exact quadrant containment ($X_i \ge R$, $Y_i \ge R$, $X_i^2 + Y_i^2 \le (S - R)^2$), exhaustive pairwise non-overlap across all $n(n-1)/2$ pairs ($(X_i - X_j)^2 + (Y_i - Y_j)^2 \ge 4R^2$), exact 30-decimal strict improvement over both `live_radius` and `prior_radius` ($r - \text{prior} > 10^{-12}$), strict monotonicity across increasing $n$, and a fail-closed mutation suite (inflated radius, overlapping pair, $x < r$, $y < r$, outside circular arc, missing/extra circle, insufficient gain, zero radius) on every packing. It prints `[VERIFY PASS]` and exits 0 only on complete success.

Coordinates: `sets/ccq_<n>.txt`, one centre `x y` per line in $[0, 1]^2$. Machine-readable metadata: `sets/index.json`.

## Prior Art & Caveats

- **Primary Reference Table:** Eckard Specht, *Packomania: The best known packings of equal circles in a circular quadrant* (`ccq`), https://www.packomania.com/ccq/ (table and coordinate archive `txt/radius.txt`, `txt/ccq_coords.tar.gz`, last table update `04-Jul-2011`, retrieved `2026-12-14`). In the live table, $n = 284$ is attributed to David W. Cantrell and $n \in \{245, 350, 399, 413\}$ to Eckard Specht.
- **Related Literature:** R. L. Graham and B. D. Lubachevsky, *Curved hexagonal packing of equal disks in a circle*, Discrete & Computational Geometry 18 (1997), 179–194; X. Lai, J.-K. Hao, D. Yue, and Z.-H. Fu, *Iterated dynamic thresholding search for packing equal circles into a circular container*, European Journal of Operational Research 299 (2022), 49–65; J. Zhou, K. He, J. Zheng, and C.-M. Li, *Geometric Batch Optimization for Packing Equal Circles in a Circle on Large Scale* (arXiv:2303.02650, 2023).
- **Caveat:** The Packomania pending-requests queue (https://www.packomania.com/pending-requests.html, retrieved `2026-12-14`) lists unverified range-only `ccq` submissions spanning $n = 57\text{--}600$ whose per-$n$ values, radii, and coordinates are not publicly available; none of the individually itemised pending `ccq` values ($n \in \{100, 101, 251, 429, 500\}$) appear in this release.

License: MIT.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T16:22:43Z`
- **Strongest Prior Published Record Checked:** The strongest published prior result is the Packomania ccq table (E. Specht; N=284 credited to D. W. Cantrell), https://www.packomania.com/ccq/txt/radius.txt. Its values are r(245)=0.029434301223297864908…, r(284)=0.027378621660017680993…, r(350)=0.024713739851045203535…, r(399)=0.023176899634047446644…, r(413)=0.022793277083854117500…. In the live file the radii decrease with N, so the monotone closure equals the live value for each of these N. I found no paper, arXiv preprint or GitHub repository publishing better circular-quadrant packings for these N.
- **Live External Sources Checked:**
  - https://www.packomania.com/ccq/txt/radius.txt (live ccq radii: N=245 0.029434301223297864908324889617, 284 0.027378621660017680993898333014, 350 0.024713739851045203535994357092, 399 0.023176899634047446644971908724, 413 0.022793277083854117500339575094, which match index.json exactly)
  - https://www.packomania.com/ccq/ccq.html (last update 04-Jul-2011)
  - https://www.packomania.com/pending-requests.html (unverified ccq range-only submissions dated Sep–Nov 2026)
  - https://arxiv.org/abs/2303.02650 (Zhou et al., Geometric Batch Optimization, circle container)
  - https://arxiv.org/abs/1611.02323 (He et al., quasi-physical quasi-human algorithm, circle container)
  - https://arxiv.org/pdf/2212.12287 (Circle packing in regular polygons)
  - https://groups.google.com/g/sci.math/c/UKgW3CawDyU (Cantrell, semicircle packings)
  - https://packomania.com/
<!-- VERIFYHASH_PRIOR_ART_END -->
