#!/usr/bin/env python3
"""
Standalone zero-dependency exact verifier for narrowest admissible k-tuple records H(k)
(OEIS A008407).

For every k-tuple H = (h_0, h_1, ..., h_{k-1}) in tuples/index.json, deterministically verifies:
  1. Exact cardinality len(H) == k, strictly increasing integer sequence, h_0 == 0,
     and exact diameter h_{k-1} - h_0 == width.
  2. Exact admissibility: using a deterministic Sieve of Eratosthenes for EVERY prime p <= k,
     the residue set {h mod p : h in H} has size strictly less than p (at least one omitted
     residue class mod p). Note that for every prime p > k, |{h mod p : h in H}| <= k < p
     holds automatically, so checking all primes p <= k is mathematically necessary and
     sufficient for admissibility over ALL primes.
  3. Negative mutation control: constructing an inadmissible tuple (appending an element
     that completes all residues mod 2) MUST be rejected by the exact same checker.
"""
import hashlib
import json
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


def primes_up_to(n: int) -> list[int]:
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    limit = int(n ** 0.5)
    for p in range(2, limit + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * (((n - p * p) // p) + 1)
    return [i for i, flag in enumerate(sieve) if flag]


def check_admissible(seq: list[int], primes: list[int]) -> tuple[bool, int | None]:
    for p in primes:
        seen = bytearray(p)
        count = 0
        for x in seq:
            r = x % p
            if not seen[r]:
                seen[r] = 1
                count += 1
                if count == p:
                    return False, p
    return True, None


def verify_one(entry: dict) -> None:
    t0 = time.monotonic()
    p = HERE / entry["file"]
    data = json.loads(p.read_text(encoding="utf-8"))
    k = int(data["k"])
    w = int(data["width"])
    seq = [int(x) for x in data["tuple"]]

    assert len(seq) == k, f"Expected k={k}, got {len(seq)}"
    assert seq[0] == 0, f"Tuple must be normalized with h_0 = 0, got {seq[0]}"
    for i in range(1, k):
        assert seq[i] > seq[i - 1], f"Tuple not strictly increasing at index {i}"
    assert seq[-1] - seq[0] == w, f"Diameter mismatch: {seq[-1] - seq[0]} != {w}"

    canon = ("\n".join(str(x) for x in seq) + "\n").encode("utf-8")
    sha = hashlib.sha256(canon).hexdigest()
    assert sha == entry["tuple_sha256"], f"SHA-256 mismatch for k={k}"

    primes = primes_up_to(k)
    ok, bad_p = check_admissible(seq, primes)
    assert ok, f"k={k}, width={w} failed admissibility at prime p={bad_p}"

    # Negative mutation control: insert an element with opposite parity so mod 2 is completely covered
    mut = list(seq)
    mut.append(1 if (seq[0] % 2 == 0) else 0)
    mut_ok, mut_p = check_admissible(mut, primes)
    assert not mut_ok and mut_p == 2, f"Mutation control failed for k={k}"

    dt = time.monotonic() - t0
    print(
        f"[PASS] H({k}) <= {w:,}: {k} strictly increasing integers, diameter={w:,}, "
        f"admissible for all {len(primes):,} primes p <= {k} (and trivially all p > {k}), "
        f"mutation FAIL at p={mut_p} ({dt:.2f}s)"
    )


def main() -> int:
    idx = json.loads((HERE / "tuples" / "index.json").read_text(encoding="utf-8"))
    entries = idx["tuples"]
    assert entries, "Empty tuples/index.json"
    for entry in entries:
        verify_one(entry)
    print(f"\nALL {len(entries)}/{len(entries)} ADMISSIBLE k-TUPLES EXHAUSTIVELY VERIFIED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
