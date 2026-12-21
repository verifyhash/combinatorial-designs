# New Exact Rational Minimal-Energy Hard-Sphere Cluster Upper Bounds (d=3, N=70)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25503553.svg)](https://doi.org/10.5281/zenodo.25503553)

Exact rational upper-bound certificates improving live MIT / Sloane–Hardin–Duff–Conway (`https://cohn.mit.edu/sloane/#clust`, 1995) records for minimal-energy clusters of `N` non-overlapping unit hard spheres in `R^d` (minimizing the second moment `M_2` about the centroid):

| d | N | Previous Record | New Certified Upper Bound | Improvement |
|---:|---:|---|---:|---:|
| 3 | 70 | 861.9492064 (1995) | **861.3820105821** | **-0.5671958180** |

## Exact Rational Verification

Every point is stored as an exact rational coordinate vector in `Q^d` satisfying `||x_i - x_j||^2 >= 4` for all `i < j` with zero floating-point, zero `sqrt`, and zero trig. Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_clusters.py
```

The verifier checks all pairwise squared distances in `fractions.Fraction`, cross-checks `M_2 = sum_i ||x_i - mean||^2 = (1/N) sum_{i<j} ||x_i - x_j||^2`, rounds `M_2` strictly upward at the 10th decimal place in 80-digit `decimal.Decimal`, and runs a negative mutation control.
