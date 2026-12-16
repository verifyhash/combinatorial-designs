#!/usr/bin/env python3
"""Exact verification of a (K2,K1,5)-URD(24;3,12).

Checks, with no external dependencies:
  * 3 one-factors: each a perfect matching on the 24 points.
  * 12 K_{1,5}-factors: each a set of 4 vertex-disjoint 5-stars spanning all 24 points.
  * the 15 classes partition E(K_24) exactly (276 edges, each exactly once).
Prints [VERIFY PASS] and exits 0 only if every check holds.
"""
import json, os, sys, itertools

def load(path):
    with open(path) as f: return json.load(f)

def verify(D, n=5, v=24, r=3, s=12):
    errs=[]
    pts=set(range(v))
    if D.get("n")!=n or D.get("v")!=v or D.get("r")!=r or D.get("s")!=s:
        errs.append("header parameters mismatch")
    F=D["one_factors"]; S=D["star_classes"]
    if len(F)!=r: errs.append("wrong number of one-factors: %d"%len(F))
    if len(S)!=s: errs.append("wrong number of star classes: %d"%len(S))
    edges=[]
    for i,f in enumerate(F):
        cov=[]
        for e in f:
            if len(e)!=2 or e[0]==e[1] or not set(e)<=pts: errs.append("factor %d bad edge %r"%(i,e))
            cov+=list(e); edges.append(frozenset(e))
        if sorted(cov)!=sorted(pts): errs.append("factor %d is not a perfect matching"%i)
    for i,cl in enumerate(S):
        if len(cl)!=v//(n+1): errs.append("class %d has %d stars"%(i,len(cl)))
        cov=[]
        for st in cl:
            if len(st)!=n+1: errs.append("class %d star of size %d"%(i,len(st)))
            c=st[0]
            for l in st[1:]:
                if l==c or l not in pts: errs.append("class %d bad star %r"%(i,st))
                edges.append(frozenset((c,l)))
            cov+=list(st)
        if sorted(cov)!=sorted(pts): errs.append("class %d is not spanning/disjoint"%i)
    full={frozenset(e) for e in itertools.combinations(range(v),2)}
    if len(edges)!=len(full): errs.append("edge count %d != %d"%(len(edges),len(full)))
    if len(set(edges))!=len(edges): errs.append("repeated edge across classes")
    if set(edges)!=full: errs.append("edge set is not E(K_%d)"%v)
    return errs

def main():
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),"designs","urd_24_3_12_n5.json")
    D=load(p)
    errs=verify(D)
    if errs:
        for e in errs: print("FAIL:",e)
        sys.exit(1)
    # fail-closed mutation tests: each perturbation must be rejected
    import copy
    muts=[]
    m=copy.deepcopy(D); m["star_classes"][0][0][1]=m["star_classes"][0][0][2]; muts.append(("dup leaf",m))
    m=copy.deepcopy(D); m["one_factors"][0][0]=[0,0]; muts.append(("loop in factor",m))
    m=copy.deepcopy(D); m["star_classes"].pop(); muts.append(("missing class",m))
    m=copy.deepcopy(D)
    a=m["star_classes"][0][0][1]; b=m["star_classes"][0][1][1]
    m["star_classes"][0][0][1]=b; m["star_classes"][0][1][1]=a; muts.append(("swap leaves",m))
    m=copy.deepcopy(D); m["one_factors"][1]=m["one_factors"][0]; muts.append(("duplicate factor",m))
    for name,mm in muts:
        if not verify(mm):
            print("FAIL: mutation '%s' was accepted"%name); sys.exit(1)
    print("checked: 3 one-factors, 12 K_{1,5}-factors, exact partition of E(K_24) (276 edges)")
    print("mutation tests rejected: %d/%d"%(len(muts),len(muts)))
    print("[VERIFY PASS]")
    sys.exit(0)

main()
