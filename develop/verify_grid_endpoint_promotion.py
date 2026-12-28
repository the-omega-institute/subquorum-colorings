#!/usr/bin/env python3
"""Independent exact controls for endpoint-promotion strip certificates.

The result is a proof about the given representative pair, not a search
for an arbitrary optimal representative pair.  No dependencies beyond
the Python standard library.
"""
from itertools import combinations
import json
import random


def adj(v):
    x, y = v
    return ((x-1,y), (x+1,y), (x,y-1), (x,y+1))


def F(m,n):
    return max(((m+1)//2)*((2*n+2)//3)+(m//2)*(n//3),
               ((n+1)//2)*((2*m+2)//3)+(n//2)*(m//3))


def check_pair(m,n,T,M):
    E = [v for e in M for v in e]
    assert len(set(E)) == len(E)
    assert not (set(E) & T)
    assert all(0 <= x < m and 0 <= y < n for x,y in set(E)|T)
    assert all(v in adj(u) for u,v in M)
    O = T | set(E)
    assert all(sum(w in O for w in adj(t)) <= 1 for t in T)


def masks(mask):
    """Every subset of a bitmask, including zero."""
    b = mask
    while True:
        yield b
        if b == 0:
            return
        b = (b-1) & mask


class Axis:
    """Coordinates x along the strip axis, y across it."""
    def __init__(self,m,n,T,M,axis):
        if axis:
            m,n = n,m
            T = {(y,x) for x,y in T}
            M = [((u[1],u[0]),(v[1],v[0])) for u,v in M]
        self.L,self.H,self.T,self.M = m,n,T,M
        self.partner = {v:w for u,w0 in M for v,w in ((u,w0),(w0,u))}
        self.c = [0]*(m+1)
        for u,v in M:
            if u[0] != v[0]:
                self.c[min(u[0],v[0])+1] += 1

    def strip(self,j,i):
        """Half-open interval [j,i).  Compute locally, not by scanning the grid."""
        L,H,T,partner = self.L,self.H,self.T,self.partner
        assert 0 <= j < i <= L
        TT = set()
        internal = set()
        C = set()
        for x in range(j,i):
            for y in range(H):
                v = (x,y)
                if v in T:
                    TT.add(v)
                elif v in partner:
                    if j <= partner[v][0] < i:
                        internal.add(v)
                    else:
                        C.add(v)
        assert len(internal)%2 == 0
        O = TT | internal
        assert all(sum(w in O for w in adj(v))<=1 for v in TT)
        cols = sorted({j,i-1})
        assert all(v[0] in cols for v in C)
        allowed = [0]*H
        d = [[0]*len(cols) for _ in range(H)]
        for x,y in C:
            b = cols.index(x)
            allowed[y] |= 1<<b
            d[y][b] = sum(w in O for w in adj((x,y)))
        return TT,internal,C,O,cols,allowed,d

    def gain(self,j,i,check=False):
        TT,internal,C,O,cols,allowed,d = self.strip(j,i)
        H = self.H
        # At the beginning of row y, a,b are the previous/current choices.
        # Appending c fixes every possible neighbor of each selected bit in b.
        S = {(0,b):b.bit_count() for b in masks(allowed[0])}
        for y in range(H):
            N = {}
            for (a,b),score in S.items():
                for c in masks(allowed[y+1] if y+1 < H else 0):
                    valid = True
                    for k in range(len(cols)):
                        if not (b>>k)&1:
                            continue
                        neighbors = ((a>>k)&1)+((c>>k)&1)
                        if len(cols)==2 and cols[1]-cols[0]==1:
                            neighbors += (b>>(1-k))&1
                        if d[y][k]+neighbors > 1:
                            valid = False
                            break
                    if valid:
                        key = (b,c)
                        N[key] = max(N.get(key,-1),score+c.bit_count())
            S = N
            assert len(S)<=16
        g = max(S.values())
        # Independent direct subset enumeration, not a second mask DP.
        if check:
            assert len(C)<=18, len(C)
            want = None
            for k in range(len(C),-1,-1):
                for subset in combinations(sorted(C),k):
                    U = set(subset)
                    if all(sum(w in O|U for w in adj(v))<=1 for v in U):
                        want = k
                        # Verify the exact retained representative pair.
                        assert all(sum(w in O|U for w in adj(v))<=1 for v in TT|U)
                        break
                if want is not None:
                    break
            assert g==want,(j,i,g,want)
        assert len(TT)+len(internal)//2+g <= F(i-j,H)
        return g

    def optimum(self,even=False,check=False):
        widths = range(2 if even else 1,11,2 if even else 1)
        L,H = self.L,self.H
        G = {}
        for i in range(1,L+1):
            for j in range(max(0,i-10),i):
                if (i-j) in widths and (not even or j%2==0):
                    G[j,i] = self.gain(j,i,check)
        # Cap-based recurrence works for any parity.  Charge c(0)=0.
        def rec(use_gain):
            D = [None]*(L+1)
            D[0] = 0
            for i in range(1,L+1):
                candidates = [D[j]+self.c[j]+F(i-j,H)-(G[j,i] if use_gain else 0)
                              for j in range(max(0,i-10),i)
                              if (j,i) in G and D[j] is not None]
                if candidates:
                    D[i] = min(candidates)
            return D[L]-F(L,H)
        old,new = rec(False),rec(True)
        assert new<=old
        q = len(self.T)+len(self.M)-F(L,H)
        assert q<=new
        if check:
            # Enumerate all admissible partitions; each seam charged only once.
            vals = []
            def dfs(j,total,gain):
                if j==L:
                    vals.append((total-F(L,H),total-gain-F(L,H)))
                    return
                for i in range(j+1,min(L,j+10)+1):
                    if (j,i) in G:
                        dfs(i,total+self.c[j]+F(i-j,H),gain+G[j,i])
            dfs(0,0,0)
            assert (old,new)==(min(a for a,b in vals),min(b for a,b in vals))
        return old,new,len(G)


def random_pair(rng,m,n):
    V = [(x,y) for x in range(m) for y in range(n)]
    VV = set(V)
    edges = [(u,v) for u in V for v in adj(u) if v in VV and u<v]
    rng.shuffle(edges)
    M,T,O = [],set(),set()
    # Vary matching density, singleton-first vs matching-first, occupancy.
    p = rng.choice((2,3,4,8))
    if rng.randrange(2):
        for u,v in edges:
            if u not in O and v not in O and rng.randrange(p)==0:
                M.append((u,v)); O.update((u,v))
        rng.shuffle(V)
        for u in V:
            if u not in O and rng.randrange(3)!=0 and sum(w in O for w in adj(u))<=1:
                if all(sum(w in O for w in adj(v))==0 for v in adj(u) if v in T):
                    T.add(u); O.add(u)
    else:
        rng.shuffle(V)
        for u in V:
            if rng.randrange(3)==0 and u not in O and sum(w in O for w in adj(u))<=1:
                if all(sum(w in O for w in adj(v))==0 for v in adj(u) if v in T):
                    T.add(u); O.add(u)
        for u,v in edges:
            if u in O or v in O or rng.randrange(p):
                continue
            if all(sum(w in O|{u,v} for w in adj(t))<=1 for t in T.intersection(set(adj(u))|set(adj(v)))):
                M.append((u,v)); O.update((u,v))
    check_pair(m,n,T,M)
    return T,M


def witness():
    # Coordinates in the paper are one based; black has even parity.
    one = [((1,3),(1,2)),((2,4),(2,5)),((4,6),(4,7)),
           ((1,9),(1,8)),((5,11),(5,10)),((3,11),(2,11)),
           ((5,1),(4,1)),((6,2),(7,2)),((8,4),(9,4)),
           ((11,1),(10,1))]
    M = [((u[0]-1,u[1]-1),(v[0]-1,v[1]-1)) for u,v in one]
    black = {(x,y) for x in range(12) for y in range(12) if (x+y)%2==0}
    T = black - {u for u,v in M}
    white = [v for u,v in M]
    assert all(abs(u[0]-v[0])+abs(u[1]-v[1])>2 for u,v in combinations(white,2))
    assert len(T)==62 and len(M)==10
    check_pair(12,12,T,M)
    results=[]
    for axis in range(2):
        A = Axis(12,12,T,M,axis)
        assert A.c[2:12:2]==[1]*5
        old,new,_ = A.optimum(even=True,check=True)
        assert (old,new)==(1,0)
        results.append([old,new])
    return results


def main():
    rng=random.Random(6282026)
    counters=dict(random_pairs=0, axis_programs=0, strip_comparisons=0,
                  strict_improvements=0,mixed_parity_pairs=0,both_odd_pairs=0)
    for _ in range(600):
        m,n=rng.randrange(1,10),rng.randrange(1,10)
        T,M=random_pair(rng,m,n)
        for axis in range(2):
            A=Axis(m,n,T,M,axis)
            old,new,c=A.optimum(check=True)
            counters["axis_programs"]+=1
            counters["strip_comparisons"]+=c
            counters["strict_improvements"]+=int(new<old)
            if m%2==0 and n%2==0:
                old,new,c=A.optimum(even=True,check=True)
                counters["axis_programs"]+=1
                counters["strip_comparisons"]+=c
                counters["strict_improvements"]+=int(new<old)
        counters["random_pairs"]+=1
        counters["mixed_parity_pairs"]+=int(m%2!=n%2)
        counters["both_odd_pairs"]+=int(m%2==1 and n%2==1)
    counters["strict_witness_old_new"] = witness()
    print(json.dumps(counters,sort_keys=True))

if __name__=="__main__":
    main()
