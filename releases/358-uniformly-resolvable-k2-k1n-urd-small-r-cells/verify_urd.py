#!/usr/bin/env python3
"""Exact verifier for (K2,K1,n)-URD(v;r,s) witnesses. Zero dependencies."""
import sys, os, re, glob

def parse(path):
    n=v=None
    with open(path) as f: lines=[l.rstrip("\n") for l in f if l.strip()]
    m=re.match(r"#\s*\(K2,K1,(\d+)\)-URD\((\d+);(\d+),(\d+)\)",lines[0])
    if not m: raise ValueError("bad header "+path)
    n,v,r,s=(int(x) for x in m.groups())
    i=1
    assert lines[i].split()[0]=="STARS" and int(lines[i].split()[1])==s
    i+=1; stars=[]
    for _ in range(s):
        stars.append([[int(x) for x in blk.split(",")] for blk in lines[i].split()]); i+=1
    assert lines[i].split()[0]=="ONEFACTORS" and int(lines[i].split()[1])==r
    i+=1; ones=[]
    for _ in range(r):
        ones.append([tuple(int(x) for x in blk.split(",")) for blk in lines[i].split()]); i+=1
    assert i==len(lines), "trailing data"
    return n,v,r,s,stars,ones

def check(path, verbose=True):
    n,v,r,s,stars,ones=parse(path)
    errs=[]
    if v%2: errs.append("v odd")
    if v%(n+1) and s>0: errs.append("(n+1) does not divide v")
    # necessary conditions (Lemma 2.1 of the source)
    if r+2*n*s//(n+1)!=v-1 or (2*n*s)%(n+1): errs.append("degree/necessary-condition failure")
    if s%(n+1): errs.append("s not divisible by n+1")
    E=set()
    def add(a,b):
        if a==b: errs.append("loop"); return
        e=(a,b) if a<b else (b,a)
        if e in E: errs.append("repeated edge %s"%(e,))
        E.add(e)
    for fi,F in enumerate(stars):
        if len(F)!=v//(n+1): errs.append("factor %d: wrong number of stars"%fi)
        seen=[0]*v
        for st in F:
            if len(st)!=n+1: errs.append("factor %d: star not K_{1,%d}"%(fi,n))
            c=st[0]
            for u in st:
                if not (0<=u<v): errs.append("vertex out of range"); continue
                seen[u]+=1
            for u in st[1:]: add(c,u)
        if any(x!=1 for x in seen): errs.append("factor %d not spanning/partitioning"%fi)
    for fi,F in enumerate(ones):
        if len(F)!=v//2: errs.append("1-factor %d wrong size"%fi)
        seen=[0]*v
        for a,b in F:
            seen[a]+=1; seen[b]+=1; add(a,b)
        if any(x!=1 for x in seen): errs.append("1-factor %d not perfect matching"%fi)
    if len(E)!=v*(v-1)//2: errs.append("edge set is not all of K_%d (%d of %d)"%(v,len(E),v*(v-1)//2))
    if verbose:
        print(("  OK  " if not errs else " FAIL ")+os.path.basename(path)+
              "  n=%d v=%d r=%d s=%d"%(n,v,r,s)+("" if not errs else "  "+"; ".join(sorted(set(errs))[:3])))
    return not errs

def mutate_tests(path):
    """fail-closed tests: corrupt a witness in 3 ways, verifier must reject each"""
    n,v,r,s,stars,ones=parse(path)
    import tempfile
    def write(st,on,tag):
        p=os.path.join(tempfile.gettempdir(),"mut_%s_%s"%(tag,os.path.basename(path)))
        with open(p,"w") as f:
            f.write("# (K2,K1,%d)-URD(%d;%d,%d)\n"%(n,v,r,s))
            f.write("STARS %d\n"%len(st))
            for F in st: f.write(" ".join(",".join(map(str,x)) for x in F)+"\n")
            f.write("ONEFACTORS %d\n"%len(on))
            for F in on: f.write(" ".join("%d,%d"%(a,b) for a,b in F)+"\n")
        return p
    out=[]
    st=[list(map(list,F)) for F in stars]; st[0][0][1]=st[0][1][1]      # duplicate a leaf
    out.append(write(st,ones,"leaf"))
    st2=[list(map(list,F)) for F in stars]; st2[0]=st2[1]               # repeat a factor
    out.append(write(st2,ones,"dup"))
    on2=[list(F) for F in ones] if r else None
    if on2: on2[0]=list(stars[0][0][:2:1]) and [(ones[0][0][0],ones[0][0][0])]+ones[0][1:]
    st3=[list(map(list,F)) for F in stars]; st3[0]=st3[0][:-1]          # drop a star
    out.append(write(st3,ones,"drop"))
    bad=0
    for p in out:
        try: ok=check(p,verbose=False)
        except Exception: ok=False
        if ok: print("  MUTATION NOT DETECTED: "+p); bad+=1
        os.remove(p)
    return bad==0

if __name__=="__main__":
    d=sys.argv[1] if len(sys.argv)>1 else "designs"
    files=sorted(glob.glob(os.path.join(d,"*.txt")))
    if not files: print("no designs found"); sys.exit(1)
    allok=all([check(p) for p in files])
    print("-- fail-closed mutation tests --")
    mok=mutate_tests(files[0]) and mutate_tests(files[-1])
    if allok and mok:
        print("[VERIFY PASS] %d witnesses verified (exact edge partition + parallel-class checks)"%len(files)); sys.exit(0)
    print("[VERIFY FAIL]"); sys.exit(1)
