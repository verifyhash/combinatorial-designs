#!/usr/bin/env python3
"""Standalone zero-dependency verifier for binary 3-deletion-correcting codes.

Checks every codebook listed in codes/index.json:
  1. Exact word length n, binary alphabet {'0', '1'}, distinctness, and cardinality |C|.
  2. Exhaustive 100% disjointness of all length-(n - s) deletion balls D_s(x) across
     all |C| * C(n, s) subsequences (zero sampling).
  3. Exact match of total covered subsequences, min/max ball sizes, complement/reversal
     closure flags, Hamming-weight distribution, and run-count distribution against index.json.
  4. Fail-closed mutation controls (two independent negative tests that must detect a
     subsequence collision and reject corrupted codebooks).
"""
import itertools
import json
import pathlib
import sys
from collections import Counter


def deletion_ball(word: str, s: int) -> set[str]:
    """Return the exact set D_s(word) of distinct length-(len(word)-s) subsequences."""
    k = len(word) - s
    return {"".join(comb) for comb in itertools.combinations(word, k)}


def verify_code_disjointness(words: list[str], n: int, s: int) -> tuple[bool, dict]:
    """Exhaustively check that all words have disjoint s-deletion balls."""
    if len(words) != len(set(words)):
        return False, {"error": "duplicate codeword"}
    seen: dict[str, str] = {}
    ball_sizes: list[int] = []
    for w in words:
        if len(w) != n or any(ch not in ("0", "1") for ch in w):
            return False, {"error": f"invalid codeword format: {w!r}"}
        ball = deletion_ball(w, s)
        ball_sizes.append(len(ball))
        for sub in ball:
            if sub in seen:
                return False, {"error": f"collision on {sub} between {seen[sub]} and {w}"}
            seen[sub] = w
    return True, {
        "cardinality": len(words),
        "total_covered_subsequences": len(seen),
        "min_ball_size": min(ball_sizes),
        "max_ball_size": max(ball_sizes),
    }


def num_runs(word: str) -> int:
    return 1 + sum(1 for a, b in zip(word, word[1:]) if a != b)


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    codes_dir = root / "codes"
    index = json.loads((codes_dir / "index.json").read_text(encoding="utf-8"))

    for entry in index["codes"]:
        fname = entry["file"]
        n = int(entry["n"])
        s = int(entry["s"])
        path = codes_dir / fname
        words = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]

        ok, stats = verify_code_disjointness(words, n, s)
        if not ok:
            print(f"[VERIFY FAIL] {fname}: {stats['error']}", file=sys.stderr)
            return 1

        # Exact metric consistency with codes/index.json
        assert stats["cardinality"] == entry["cardinality"], f"{fname}: cardinality mismatch"
        assert stats["total_covered_subsequences"] == entry["total_covered_subsequences"]
        assert stats["min_ball_size"] == entry["min_ball_size"]
        assert stats["max_ball_size"] == entry["max_ball_size"]

        wset = set(words)
        comp_closed = all("".join("1" if c == "0" else "0" for c in w) in wset for w in words)
        rev_closed = all(w[::-1] in wset for w in words)
        assert comp_closed == entry["complement_closed"], f"{fname}: complement_closed mismatch"
        assert rev_closed == entry["reversal_closed"], f"{fname}: reversal_closed mismatch"

        wt_hist = {str(k): v for k, v in sorted(Counter(w.count("1") for w in words).items())}
        run_hist = {str(k): v for k, v in sorted(Counter(num_runs(w) for w in words).items())}
        assert wt_hist == entry["weight_distribution"], f"{fname}: weight distribution mismatch"
        assert run_hist == entry["run_distribution"], f"{fname}: run distribution mismatch"

        # Fail-closed mutation control 1: flip one bit of the last codeword and append as an extra word
        # (guaranteed to share at least one (n-1)-subsequence and hence many (n-s)-subsequences with words[-1])
        last = words[-1]
        mutated = ("1" if last[0] == "0" else "0") + last[1:]
        bad_ok, _ = verify_code_disjointness(words + [mutated], n, s)
        if bad_ok:
            print(f"[VERIFY FAIL] {fname}: mutation control 1 failed to reject colliding word", file=sys.stderr)
            return 1

        # Fail-closed mutation control 2: replace last codeword with a 1-deletion/1-insertion neighbor of words[0]
        first = words[0]
        colliding = first[1:] + ("1" if first[0] == "0" else "0")
        bad_ok2, _ = verify_code_disjointness(words[:-1] + [colliding], n, s)
        if bad_ok2:
            print(f"[VERIFY FAIL] {fname}: mutation control 2 failed to reject colliding word", file=sys.stderr)
            return 1

        cov_pct = 100.0 * stats["total_covered_subsequences"] / (1 << (n - s))
        print(
            f"[OK] {fname}: L_2({n}, {s}) >= {stats['cardinality']} "
            f"(covered {stats['total_covered_subsequences']}/{1 << (n - s)} = {cov_pct:.2f}%, "
            f"comp_closed={comp_closed}, rev_closed={rev_closed}, 2/2 mutation controls rejected)"
        )

    print("[VERIFY PASS] All binary 3-deletion-correcting codebooks exhaustively verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
