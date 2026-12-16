#!/usr/bin/env python3
"""Exact verifier for (K_2,K_{1,n})-URD(v;r,s) witnesses in designs/.

A (K_2,K_{1,n})-URD(v;r,s) is a partition of E(K_v) into r+s resolution
classes: r spanning 1-factors (perfect matchings) and s spanning
K_{1,n}-factors (vertex-disjoint n-stars covering all v vertices).

Checks, for every file in designs/:
  (1) each 1-factor is a perfect matching on {0..v-1};
  (2) each star factor is v/(n+1) vertex-disjoint K_{1,n}'s spanning {0..v-1};
  (3) the r+s classes partition E(K_v) exactly (every pair once, no repeats);
  (4) the declared (n,v,r,s) match and satisfy the necessary conditions
      s=(n+1)x, r=v-1-2nx, 0<=x<=floor((v-1)/(2n)), v even when r>0,
      (n+1)|v when s>0, n odd.
No external dependencies. Prints [VERIFY PASS] and exits 0 only if all pass.
"""
import json,os,sys

def verify(path):
    D=json.load(open(path))
    n,v,r,s=D["n"],D["v"],D["r"],D["s"]
    onef,stars=D["one_factors"],D["star_factors"]
    assert n%2==1 and n>=3, "n must be odd >=3"
    assert len(onef)==r and len(stars)==s, "declared class counts mismatch"
    assert s%(n+1)==0, "s not divisible by n+1"
    x=s//(n+1)
    assert r==v-1-2*n*x, "r != v-1-2nx"
    assert 0<=x<=(v-1)//(2*n), "x out of range"
    assert (r==0 or v%2==0), "v odd with r>0"
    assert (s==0 or v%(n+1)==0), "(n+1) does not divide v"
    V=set(range(v))
    E=set()
    def add(a,b):
        assert isinstance(a,int) and isinstance(b,int) and a!=b
        assert 0<=a<v and 0<=b<v, "vertex out of range"
        k=(a,b) if a<b else (b,a)
        assert k not in E, "edge repeated: %r"%(k,)
        E.add(k)
    for F in onef:
        assert len(F)==v//2, "1-factor wrong size"
        seen=set()
        for e in F:
            a,b=e
            assert a not in seen and b not in seen, "1-factor not a matching"
            seen.add(a); seen.add(b); add(a,b)
        assert seen==V, "1-factor not spanning"
    for S in stars:
        assert len(S)==v//(n+1), "star factor wrong number of stars"
        seen=set()
        for c,ls in S:
            assert len(ls)==n and len(set(ls))==n and c not in ls, "not a K_{1,n}"
            for z in [c]+ls:
                assert z not in seen, "star factor not vertex-disjoint"
                seen.add(z)
            for l in ls: add(c,l)
        assert seen==V, "star factor not spanning"
    assert len(E)==v*(v-1)//2, "classes do not partition E(K_v)"
    return n,v,r,s

def mutations(path):
    """Fail-closed tests: each corrupted copy must be rejected."""
    base=json.load(open(path)); n,v=base["n"],base["v"]
    muts=[]
    d=json.loads(json.dumps(base)); d["one_factors"][0][0]=[d["one_factors"][0][0][0],
        d["one_factors"][0][1][1]]; muts.append(("broken 1-factor",d))
    d=json.loads(json.dumps(base)); d["star_factors"][0][0][1][0]=d["star_factors"][0][1][0]
    muts.append(("star leaf collision",d))
    d=json.loads(json.dumps(base)); d["one_factors"]=d["one_factors"][:-1]; d["r"]-=1
    muts.append(("dropped a class",d))
    d=json.loads(json.dumps(base)); d["star_factors"][0][0]=[d["star_factors"][0][0][0],
        d["star_factors"][0][0][1][:-1]]; muts.append(("short star",d))
    d=json.loads(json.dumps(base)); d["r"]+=2; muts.append(("wrong r",d))
    ok=True
    for name,d in muts:
        tmp=path+".mut.json"; json.dump(d,open(tmp,'w'))
        try:
            verify(tmp); print("  MUTATION NOT CAUGHT: "+name); ok=False
        except Exception: print("  mutation rejected: "+name)
        finally: os.remove(tmp)
    return ok

def main():
    root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"designs")
    files=sorted(f for f in os.listdir(root) if f.endswith(".json"))
    assert files, "no designs found"
    allok=True
    for f in files:
        n,v,r,s=verify(os.path.join(root,f))
        print("OK  (K_2,K_{1,%d})-URD(%d; %d, %d)"%(n,v,r,s))
    print("mutation tests on %s:"%files[0])
    allok &= mutations(os.path.join(root,files[0]))
    if not allok: print("[VERIFY FAIL]"); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

main()
