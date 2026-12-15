#!/usr/bin/env python3
"""Standalone zero-dependency verifier for the 13 fixed-length edit-metric codes in codes/index.json."""
import hashlib
import itertools
import json
import pathlib
import sys

ALPH_MAP = {2: "01", 3: "012", 4: "ACGT"}


def levenshtein_dp(a: str, b: str) -> int:
    """Exact unit-cost Levenshtein edit distance via dynamic programming."""
    n = len(a)
    m = len(b)
    dp = list(range(m + 1))
    for i, ca in enumerate(a, 1):
        prev = dp[0]
        dp[0] = i
        for j, cb in enumerate(b, 1):
            tmp = dp[j]
            cost = 0 if ca == cb else 1
            val = prev + cost
            if dp[j] + 1 < val:
                val = dp[j] + 1
            if dp[j - 1] + 1 < val:
                val = dp[j - 1] + 1
            dp[j] = val
            prev = tmp
    return dp[m]


def check_code_words(words: list[str], q: int, n: int, d: int) -> tuple[bool, str, dict]:
    """Validate alphabet, length, distinctness, and exact all-pairs edit distance >= d."""
    alph = set(ALPH_MAP[q])
    seen = set()
    for idx, w in enumerate(words):
        if len(w) != n:
            return False, f"word #{idx} has length {len(w)} != {n}", {}
        if not (set(w) <= alph):
            return False, f"word #{idx} ({w!r}) has invalid symbol outside {sorted(alph)}", {}
        if w in seen:
            return False, f"duplicate codeword {w!r}", {}
        seen.add(w)

    M = len(words)
    dist_hist: dict[int, int] = {}
    min_d = n + 1
    for i in range(M):
        wi = words[i]
        for j in range(i + 1, M):
            dist = levenshtein_dp(wi, words[j])
            if dist < d:
                return False, f"distance violation: d_E({wi}, {words[j]}) = {dist} < {d}", {}
            if dist < min_d:
                min_d = dist
            dist_hist[dist] = dist_hist.get(dist, 0) + 1
    return True, "ok", {"min_d": min_d, "dist_hist": dist_hist}


def compute_aut_stats(words: list[str], q: int) -> tuple[int, int, int]:
    """Compute exact stabilizer order in S_q x C_2, reversal count, and orbit count."""
    alph = ALPH_MAP[q]
    wset = set(words)
    aut_elems = []
    rev_cnt = 0
    for perm in itertools.permutations(alph):
        trans = str.maketrans(alph, "".join(perm))
        for rev in (False, True):
            ok = True
            for w in words:
                w2 = w.translate(trans)
                if rev:
                    w2 = w2[::-1]
                if w2 not in wset:
                    ok = False
                    break
            if ok:
                aut_elems.append((trans, rev))
                if rev:
                    rev_cnt += 1
    rem = set(words)
    orbits = 0
    while rem:
        w0 = next(iter(rem))
        orbits += 1
        for trans, rev in aut_elems:
            w2 = w0.translate(trans)
            if rev:
                w2 = w2[::-1]
            rem.discard(w2)
    return len(aut_elems), rev_cnt, orbits


def load_words(path: pathlib.Path) -> list[str]:
    return [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx_path = root / "codes" / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = idx["codes"]
    if len(entries) != idx["total_codes"]:
        print("[VERIFY FAIL] index.json total_codes mismatch")
        return 1

    last_words = None
    last_params = None
    total_words = 0

    for e in entries:
        fpath = root / e["file"]
        raw = fpath.read_bytes()
        fsha = hashlib.sha256(raw).hexdigest()
        if fsha != e["file_sha256"]:
            print(f"[VERIFY FAIL] {e['id']}: file_sha256 mismatch")
            return 1

        words = load_words(fpath)
        wsha = hashlib.sha256(("\n".join(words) + "\n").encode("utf-8")).hexdigest()
        if wsha != e["words_sha256"]:
            print(f"[VERIFY FAIL] {e['id']}: words_sha256 mismatch")
            return 1

        q, n, d, M = e["q"], e["n"], e["d"], e["size"]
        if len(words) != M:
            print(f"[VERIFY FAIL] {e['id']}: size {len(words)} != {M}")
            return 1
        if M <= e["prior_lb"]:
            print(f"[VERIFY FAIL] {e['id']}: M={M} does not beat prior_lb={e['prior_lb']}")
            return 1

        ok, msg, stats = check_code_words(words, q, n, d)
        if not ok:
            print(f"[VERIFY FAIL] {e['id']}: {msg}")
            return 1

        if stats["min_d"] != e["verified_min_distance"]:
            print(f"[VERIFY FAIL] {e['id']}: min_d {stats['min_d']} != {e['verified_min_distance']}")
            return 1

        expected_dist = {int(k): v for k, v in e["distance_distribution"].items()}
        if stats["dist_hist"] != expected_dist:
            print(f"[VERIFY FAIL] {e['id']}: distance_distribution mismatch")
            return 1

        aut_ord, aut_rev, aut_orb = compute_aut_stats(words, q)
        if (aut_ord, aut_rev, aut_orb) != (e["aut_order"], e["aut_reversals"], e["aut_orbits"]):
            print(f"[VERIFY FAIL] {e['id']}: automorphism stats mismatch")
            return 1

        total_words += M
        last_words = words
        last_params = (q, n, d, e["id"])
        print(
            f"  [OK] {e['id']:9s} M={M:3d} (prior {e['prior_lb']:3d}, +{M - e['prior_lb']:2d}, "
            f"UB={e['upper_bound']:4d}) | min_d={stats['min_d']} | |Aut|={aut_ord:2d} ({aut_orb} orbits)"
        )

    if total_words != idx["total_codewords"]:
        print("[VERIFY FAIL] total_codewords mismatch")
        return 1

    # Fail-closed mutation control 1: inject a 1-substitution neighbor of the last codeword
    assert last_words is not None and last_params is not None
    q, n, d, cid = last_params
    alph = ALPH_MAP[q]
    target = last_words[-1]
    alt_sym = alph[(alph.index(target[-1]) + 1) % q]
    colliding = target[:-1] + alt_sym
    ok1, msg1, _ = check_code_words(last_words + [colliding], q, n, d)
    if ok1:
        print(f"[VERIFY FAIL] mutation control 1 on {cid} unexpectedly passed!")
        return 1
    print(f"  [MUTATION 1 PASS] {cid} 1-edit collision rejected: {msg1}")

    # Fail-closed mutation control 2: duplicate first codeword in last code
    ok2, msg2, _ = check_code_words(last_words + [last_words[0]], q, n, d)
    if ok2:
        print(f"[VERIFY FAIL] mutation control 2 on {cid} unexpectedly passed!")
        return 1
    print(f"  [MUTATION 2 PASS] {cid} duplicate codeword rejected: {msg2}")

    print(f"[VERIFY PASS] All {len(entries)} edit-metric codes ({total_words} codewords) and mutation controls verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
