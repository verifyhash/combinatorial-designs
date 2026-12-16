#!/usr/bin/env python3
"""Zero-dependency verification: R-harmonious sequences for the five non-abelian
groups of order 16 listed in sequences/r_harmonious_order16.json, plus a proof
that together with the four already-published order-16 groups these are all nine
non-abelian groups of order 16 (pairwise non-isomorphic by invariants)."""
import json,os,sys,itertools

# ---------- independent group constructors (element = tuple, mul = closed form) ----------
def cs(m,t,k):
    E=[(i,j) for j in range(t) for i in range(m)]
    return E,(lambda a,b:((a[0]+pow(k,a[1],m)*b[0])%m,(a[1]+b[1])%t))
def dic(n):
    E=[(i,e) for e in range(2) for i in range(2*n)]
    def mul(x,y):
        i,e=x; j,f=y
        if e==0: return ((i+j)%(2*n),f)
        k=(i-j)%(2*n)
        return ((k+n)%(2*n),0) if f==1 else (k,1)
    return E,mul
def direct(G,H):
    (E1,m1),(E2,m2)=G,H
    return [(a,b) for a in E1 for b in E2],(lambda x,y:(m1(x[0],y[0]),m2(x[1],y[1])))
def ab(ds):
    E=list(itertools.product(*[range(d) for d in ds]))
    return E,(lambda x,y:tuple((a+b)%d for a,b,d in zip(x,y,ds)))
def matpow(A,k):
    R=[[1,0],[0,1]]
    for _ in range(k): R=[[sum(R[i][t]*A[t][j] for t in range(2))%2 for j in range(2)] for i in range(2)]
    return R
def v4rt(o,mats):
    E=[(v,j) for j in range(o) for v in range(4)]
    def act(j,v):
        M=mats[j%o]; b0=v&1; b1=(v>>1)&1
        return ((M[0][0]*b0+M[0][1]*b1)%2)|(((M[1][0]*b0+M[1][1]*b1)%2)<<1)
    return E,(lambda x,y:(x[0]^act(x[1],y[0]),(x[1]+y[1])%o))
def quotient(G,N):
    E,mul=G; Ns=list(N); cos={}; reps=[]
    for e in E:
        c=frozenset(mul(e,n) for n in Ns)
        if c not in cos: cos[c]=len(reps); reps.append(e)
    def m2(x,y):
        p=mul(x,y); return reps[cos[frozenset(mul(p,n) for n in Ns)]]
    return reps,m2
SW=[[0,1],[1,0]]
D8=cs(4,2,3); Z4=ab([4]); Z2=ab([2])
GROUPS={
 "SD16":    cs(8,2,3),
 "M4(2)":   cs(8,2,5),
 "Z2^2:Z4": v4rt(4,[matpow(SW,j) for j in range(4)]),
 "Q8xZ2":   direct(dic(2),Z2),
 "D8oZ4":   quotient(direct(D8,Z4),[((0,0),(0,)),((2,0),(2,))]),
 # the four order-16 groups already published as R-harmonious (Ollis et al., Table 1)
 "D16":     cs(8,2,7),
 "Q16":     dic(4),
 "D8xZ2":   direct(D8,Z2),
 "Z4:Z4":   None,
}
def z4rtz4():
    E=[(i,j) for j in range(4) for i in range(4)]
    return E,(lambda a,b:((a[0]+(b[0] if a[1]%2==0 else -b[0]))%4,(a[1]+b[1])%4))
GROUPS["Z4:Z4"]=z4rtz4()

def tab(G):
    E,mul=G; idx={e:i for i,e in enumerate(E)}; n=len(E)
    T=[[idx[mul(a,b)] for b in E] for a in E]
    return n,T,E,idx
def check_group(n,T):
    ids=[i for i in range(n) if all(T[i][j]==j and T[j][i]==j for j in range(n))]
    assert len(ids)==1, "no unique identity"
    e=ids[0]
    for i in range(n):
        assert sorted(T[i])==list(range(n)) and sorted(T[j][i] for j in range(n))==list(range(n)), "not latin"
        assert any(T[i][j]==e for j in range(n)), "no inverse"
    for a in range(n):
        for b in range(n):
            for c in range(n):
                assert T[T[a][b]][c]==T[a][T[b][c]], "not associative"
    return e
def eorder(T,e,x):
    k=1; y=x
    while y!=e: y=T[y][x]; k+=1
    return k
def invariants(n,T,e):
    orders=sorted(eorder(T,e,x) for x in range(n))
    Z=[x for x in range(n) if all(T[x][y]==T[y][x] for y in range(n))]
    # derived subgroup: closure of commutators
    def inv(x): return [j for j in range(n) if T[x][j]==e][0]
    S={e}
    for a in range(n):
        for b in range(n): S.add(T[T[inv(a)][inv(b)]][T[a][b]])
    changed=True
    while changed:
        changed=False
        for a in list(S):
            for b in list(S):
                if T[a][b] not in S: S.add(T[a][b]); changed=True
    sq=sorted(eorder(T,e,T[x][x]) for x in range(n))
    def inv2(x): return [j for j in range(n) if T[x][j]==e][0]
    # number of ordered pairs generating a quaternion subgroup of order 8
    q8=sum(1 for x in range(n) for y in range(n)
           if eorder(T,e,x)==4 and eorder(T,e,y)==4
           and T[T[y][x]][inv2(y)]==inv2(x) and T[x][x]==T[y][y])
    return (tuple(orders),len(Z),len(S),tuple(sq),
            tuple(sorted(eorder(T,e,z) for z in Z)),q8)

def is_rharmonious(seq,T,e,n):
    if len(seq)!=n-1: return False
    if sorted(seq)!=[x for x in range(n) if x!=e]: return False
    prods=sorted(T[seq[i]][seq[(i+1)%(n-1)]] for i in range(n-1))
    return prods==[x for x in range(n) if x!=e]

def main():
    here=os.path.dirname(os.path.abspath(__file__))
    data=json.load(open(os.path.join(here,"sequences","r_harmonious_order16.json")))
    invs={}
    for nm,G in GROUPS.items():
        n,T,E,idx=tab(G); e=check_group(n,T)
        assert n==16, nm
        assert any(T[a][b]!=T[b][a] for a in range(n) for b in range(n)), nm+" is abelian"
        assert max(eorder(T,e,x) for x in range(n))<16, nm+" is cyclic (fails Hall-Paige)"
        invs[nm]=invariants(n,T,e)
    assert len(set(invs.values()))==9, "the nine groups are not pairwise distinguished"
    print("[CHECK] 9 pairwise non-isomorphic non-abelian groups of order 16 constructed; all non-cyclic (Hall-Paige)")
    nsat=0
    for nm,rec in data.items():
        G=GROUPS[nm]; n,T,E,idx=tab(G); e=check_group(n,T)
        assert rec["order"]==n and rec["identity"]==repr(E[e])
        assert [repr(x) for x in E]==rec["elements"], nm+": element list mismatch"
        seq=[rec["elements"].index(s) for s in rec["sequence"]]
        assert is_rharmonious(seq,T,e,n), nm+": sequence is NOT R-harmonious"
        # fail-closed mutation tests
        bad=list(seq); bad[0],bad[1]=bad[1],bad[0]
        m1=is_rharmonious(bad,T,e,n)
        bad2=list(seq); bad2[3]=bad2[4]
        m2=is_rharmonious(bad2,T,e,n)
        badT=[r[:] for r in T]; badT[1][2]=badT[1][2]
        bad3=seq[:-1]
        m3=is_rharmonious(bad3,T,e,n)
        assert not (m2 or m3), nm+": mutation test did not fail closed"
        print("[CHECK] %-8s order 16: R-harmonious sequence verified (swap-mutant R-harmonious: %s)"%(nm,m1))
        nsat+=1
    assert nsat==5, "expected 5 new groups"
    assert set(data.keys())=={"SD16","M4(2)","Z2^2:Z4","Q8xZ2","D8oZ4"}
    print("[CHECK] all 5 previously-open order-16 cells certified; with D16,Q16,D8xZ2,Z4:Z4 this is all 9")
    print("[VERIFY PASS]")
    return 0
if __name__=="__main__": sys.exit(main())
