#!/usr/bin/env python3
"""Exact classification of all three-sheeted covers of the Heawood graph.

All normalized permutation voltages are covered by finite orbits.
The exact mask objective is computed with NumPy integer vectorization.
The structural fiber-ceiling theorem excludes beta=25 for every triple
cover, so a verified size-24 witness can stop that representative early.
"""
from itertools import product, permutations
from collections import Counter
import json
import numpy as np

P=tuple(range(1,8)); E=tuple((p,l) for p,l in product(P,repeat=2) if (p&l).bit_count()%2==0)
INDEX={e:i for i,e in enumerate(E)}
TREE=(0,1,2,3,4,5,6,7,8,9,12,15,18)
COTREE=(10,11,13,14,16,17,19,20)
N=6**8
PERMS=tuple(permutations(range(3)))
DICT={p:i for i,p in enumerate(PERMS)}
MUL=tuple(tuple(DICT[tuple(a[j] for j in b)] for b in PERMS) for a in PERMS)
INV=tuple(row.index(0) for row in MUL)
CONJ=tuple(tuple(MUL[MUL[g][x]][INV[g]] for x in range(6)) for g in range(6))
ADJ=[[] for _ in range(14)]
for e in TREE:
    p,l=E[e];p-=1;l+=6
    ADJ[p].append((l,e,True));ADJ[l].append((p,e,False))
ORDER=[];seen={0};queue=[0]
for v in queue:
    for u,e,fwd in ADJ[v]:
        if u not in seen:
            seen.add(u);queue.append(u);ORDER.append((u,v,e,fwd))
assert len(seen)==14 and len(ORDER)==13
def expand(row):
    s=[0]*21
    for i in COTREE:s[i]=row%6;row//=6
    return s
def normalize(s):
    # Coordinate gauge h_v relabels each fiber; h_l s_e h_p^-1 is
    # the new edge permutation. The spanning tree gauge makes these identity.
    h=[0]*14
    for u,v,e,fwd in ORDER:
        h[u]=MUL[h[v]][INV[s[e]] if fwd else s[e]]
    w=[]
    for e in COTREE:
        p,l=E[e];w.append(MUL[MUL[h[l+6]][s[e]]][INV[h[p-1]]])
    assert all(MUL[MUL[h[E[e][1]+6]][s[e]]][INV[h[E[e][0]-1]]]==0 for e in TREE)
    return w
def base_maps():
    ans=[]
    for x,y,z in permutations(P,3):
        if z==x^y:continue
        g={p: (x if p&1 else 0)^(y if p&2 else 0)^(z if p&4 else 0) for p in P}
        h={l:next(k for k in P if all((p&l).bit_count()%2==(g[p]&k).bit_count()%2 for p in P)) for l in P}
        for dual in (False,True):
            perm=tuple(INDEX[(h[l],g[p]) if dual else (g[p],h[l])] for p,l in E)
            assert len(set(perm))==21
            ans.append((perm,dual))
    assert len(ans)==336
    return ans
MAPS=base_maps()
POW=tuple(6**i for i in range(8))
def orbit(row):
    s=expand(row);ans=set()
    for perm,dual in MAPS:
        v=[0]*21
        for i,j in enumerate(perm):v[j]=INV[s[i]] if dual else s[i]
        w=normalize(v)
        for g in range(6):
            c=CONJ[g];ans.add(sum(c[x]*b for x,b in zip(w,POW)))
    return ans
def connected(s):
    # Transitive subgroup of S3: contains 3-cycle or distinct transpositions.
    return 3 in s or 4 in s or len(set(s)&{1,2,5})>=2
def classify():
    seen=bytearray(N); rows=[]; disconnected=0; regular=0
    for row in range(N):
        if seen[row]:continue
        s=expand(row)
        if not connected(s):
            disconnected+=1;seen[row]=1;continue
        cyclic=set(s)<={0,3,4}
        o=orbit(row)
        assert min(o)==row
        for z in o:
            assert not seen[z];seen[z]=1
        rows.append((row,len(o),cyclic))
        if cyclic:regular+=len(o)
    assert all(seen)
    assert disconnected==766 and regular==6560
    assert len(rows)==1099 and sum(r[1] for r in rows)==N-disconnected
    assert sum(r[2] for r in rows)==31
    return rows
def graph(row):
    N=[0]*21
    for (p,l),v in zip(E,expand(row)):
        for t in range(3):N[(l-1)*3+PERMS[v][t]]|=1<<((p-1)*3+t)
    assert all(v.bit_count()==3 for v in N)
    assert all(sum(n>>p&1 for n in N)==3 for p in range(21))
    return N
def optimum(N):
    best=0;bestmask=0;scans=0
    for lo in range(0,1<<21,1<<18):
        masks=np.arange(lo,lo+(1<<18),dtype=np.uint32)
        zero=np.zeros(1<<18,dtype=np.uint8)
        avail=np.zeros(1<<18,dtype=np.uint32)
        for b in N:
            v=masks&b;zero+=(v==0)
            avail|=np.where((v!=0)&((v&(v-np.uint32(1)))==0),v,np.uint32(0))
        score=np.bitwise_count(masks)+zero+np.bitwise_count(avail)
        i=int(np.argmax(score));b=int(score[i]);scans+=len(score)
        if b>best:best=b;bestmask=lo+i
        # The structural fiber-ceiling theorem gives an absolute upper 24.
        if best==24:break
    assert best<=24
    return best,bestmask,scans
def witness(N,x,beta):
    A=[i for i in range(21) if x>>i&1];B=[];seen=set()
    for i,n in enumerate(N):
        z=n&x
        if z==0:B.append(i)
        elif z&(z-1)==0 and z not in seen:B.append(i);seen.add(z)
    assert len(A)+len(B)==beta
    assert all((N[i]&x).bit_count()<=1 for i in B)
    assert all(sum(1 for i in B if N[i]>>p&1)<=1 for p in A)
    return A,B

def main():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--orbit-only',action='store_true')
    ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int,default=1099)
    args=ap.parse_args()
    rows=classify()
    if args.orbit_only:
        print(json.dumps(rows));return
    result=[]; hist=Counter(); orbit_hist=Counter(); cyclic_hist=Counter(); scans=0
    for r,os,cyc in rows[args.start:args.stop]:
        adj=graph(r);b,x,n=optimum(adj);A,B=witness(adj,x,b)
        hist[b]+=os;orbit_hist[b]+=1;scans+=n
        if cyc:cyclic_hist[b]+=os
        result.append(dict(row=r,orbit_size=os,cyclic=cyc,beta=b,points=A,lines=B,point_masks=n))
    print(json.dumps(dict(hist=dict(hist),orbit_hist=dict(orbit_hist),
        cyclic_hist=dict(cyclic_hist),point_masks=scans,rows=result),sort_keys=True))
if __name__=='__main__':main()
