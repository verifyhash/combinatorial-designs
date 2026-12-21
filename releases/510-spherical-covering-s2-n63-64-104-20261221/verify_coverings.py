#!/usr/bin/env python3
"""Zero-dependency exact rational verifier wrapper for S^2 spherical coverings."""
from __future__ import annotations
from fractions import Fraction
import json
import pathlib
import sys

from _sphcov_core import verify_covering


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "coverings" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["coverings"]:
        obj = json.loads((root / "coverings" / entry["file"]).read_text(encoding="utf-8"))
        pts = [(Fraction(x), Fraction(y), Fraction(z)) for x, y, z in obj["points_exact_rational"]]
        res = verify_covering(pts, obj["certified_ub_deg"], run_mutation=True)
        assert res.get("ok"), f"Verification failed for {entry['label']}: {res}"
        assert res.get("mutation_caught"), f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: n={res['n']}, faces={res['num_faces']}, "
            f"exact_unit_norm=True, certified_ub={res['certified_ub_deg']} deg, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['coverings'])}/{len(idx['coverings'])} EXACT RATIONAL S^2 SPHERICAL COVERINGS VERIFIED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
