#!/usr/bin/env python3
"""Exact cyclic three-sheeted Heawood cover classification.

NumPy 2.x is used only for integer bit-mask vectorization, not approximation.
The optional standard-library Gray enumeration independently computes the
same exact one-part maximum. No external graph optimizer is required.
"""
from argparse import ArgumentParser
from itertools import product, permutations
import json
from collections import Counter

P = tuple(range(1, 8))
def dot(p, l):
    return (p & l).bit_count() % 2
E = tuple((p, l) for p, l in product(P, repeat=2) if dot(p,l)==0)
INDEX = {e:i for i,e in enumerate(E)}
TREE = (0,1,2,3,4,5,6,7,8,9,12,15,18)
COTREE = tuple(i for i in range(21) if i not in TREE)
assert COTREE == (10,11,13,14,16,17,19,20)
EXPECTED = [[1,42,22],[5,28,22],[10,168,22],[11,84,22],[12,168,23],[13,168,23],[14,672,23],[50,168,23],[91,336,23],[92,336,23],[93,56,24],[95,336,24],[96,336,24],[101,336,23],[104,168,24],[106,336,23],[109,336,23],[110,336,23],[113,336,23],[115,336,23],[124,112,24],[133,336,23],[136,48,23],[151,84,24],[302,56,23],[304,56,23],[822,168,24],[824,224,24],[833,336,24],[844,16,23],[1265,42,24]]
def flatten(word,q):
    return sum(x*q**i for i,x in enumerate(word))
def expand(row,q):
    z=[0]*21
    for i in COTREE:
        z[i]=row%q
        row//=q
    return z
def normalize(s,q):
    # Orient all base edges Point -> Line. Tree gauge kills those voltages.
    potentials={('P',1):0}
    while len(potentials)<14:
        old=len(potentials)
        for i in TREE:
            p,l=E[i]; a,b=('P',p),('L',l)
            if a in potentials and b not in potentials:
                potentials[b]=(potentials[a]+s[i])%q
            elif b in potentials and a not in potentials:
                potentials[a]=(potentials[b]-s[i])%q
        assert len(potentials)>old
    v=[(s[i]+potentials['P',p]-potentials['L',l])%q for i,(p,l) in enumerate(E)]
    assert all(v[i]==0 for i in TREE)
    return flatten([v[i] for i in COTREE],q)
def base_maps():
    maps=[]
    for x,y,z in permutations(P,3):
        if z==x^y:continue
        g={p: (x if p&1 else 0)^(y if p&2 else 0)^(z if p&4 else 0) for p in P}
        h={l:next(l2 for l2 in P if all(dot(p,l)==dot(g[p],l2) for p in P)) for l in P}
        for dual in (False,True):
            perm=[INDEX[(h[l],g[p]) if dual else (g[p],h[l])] for p,l in E]
            assert len(set(perm))==21
            maps.append((perm,-1 if dual else 1))
    assert len(maps)==336
    return maps
MAPS=base_maps()
def orbit(row,q):
    sig=expand(row,q)
    ans=set()
    for perm,orientation in MAPS:
        for scalar in range(1,q):
            out=[0]*21
            for i,j in enumerate(perm):
                out[j]=(scalar*orientation*sig[i])%q
            ans.add(normalize(out,q))
    return ans
def classify(q):
    seen={0}
    rows=[]
    assert orbit(0,q)=={0}
    for row in range(1,q**8):
        if row in seen:continue
        o=orbit(row,q)
        assert min(o)==row and not (seen&o)
        seen.update(o)
        rows.append((row,len(o)))
    assert seen==set(range(q**8))
    return rows
def graph(row,q):
    n=7*q; point=[[] for _ in range(n)]; line=[[] for _ in range(n)]
    for (p,l),a in zip(E,expand(row,q)):
        for t in range(q):
            u=(p-1)*q+t;v=(l-1)*q+(t+a)%q
            point[u].append(v);line[v].append(u)
    assert all(len(set(v))==3 for v in point+line)
    return point,line
def witness(row,q,mask,beta):
    point,line=graph(row,q)
    a=[p for p in range(7*q) if mask>>p&1]
    b=[]; used=set()
    for l,ns in enumerate(line):
        hits=[p for p in ns if mask>>p&1]
        if len(hits)==0:b.append(l)
        elif len(hits)==1 and hits[0] not in used:
            b.append(l);used.add(hits[0])
    assert len(a)+len(b)==beta
    assert all(len(set(point[p])&set(b))<=1 for p in a)
    assert all(len(set(line[l])&set(a))<=1 for l in b)
    return a,b
def vectorized_opt(row,q):
    import numpy as np
    point,line=graph(row,q); n=7*q
    masks=np.arange(1<<n,dtype=np.uint32)
    zero=np.zeros(1<<n,dtype=np.uint8)
    avail=np.zeros(1<<n,dtype=np.uint32)
    for ns in line:
        v=masks & sum(1<<p for p in ns)
        zero+=(v==0)
        unique=(v!=0)&((v&(v-np.uint32(1)))==0)
        avail|=np.where(unique,v,np.uint32(0))
    score=np.bitwise_count(masks)+zero+np.bitwise_count(avail)
    mask=int(np.argmax(score));beta=int(score[mask])
    return beta,mask
def gray_opt(row,q):
    # Independent incremental scoring; integer state only, no NumPy.
    point,line=graph(row,q);n=7*q
    d=[0]*n; owner=[0]*n; counts=[0]*n
    best=n;bestmask=0;size=0;zero=n;avail=0;prev=0
    for t in range(1,1<<n):
        mask=t^(t>>1);tog=mask^prev
        p=tog.bit_length()-1;inc=1 if mask&tog else -1
        size+=inc
        for l in point[p]:
            if d[l]==0:zero-=1
            if d[l]==1:
                u=owner[l];counts[u]-=1
                if counts[u]==0:avail-=1
            d[l]+=inc;owner[l]^=p
            if d[l]==0:zero+=1
            if d[l]==1:
                u=owner[l]
                if counts[u]==0:avail+=1
                counts[u]+=1
        score=size+zero+avail
        if score>best:best=score;bestmask=mask
        prev=mask
    return best,bestmask
def run(q,opt):
    rows=[]
    for r,size in classify(q):
        beta,mask=opt(r,q)
        a,b=witness(r,q,mask,beta)
        rows.append(dict(row=r,orbit_size=size,beta=beta,points=a,lines=b))
    return rows
def main():
    p=ArgumentParser()
    p.add_argument('--method',choices=['numpy','gray','both'],default='numpy')
    a=p.parse_args()
    opt=gray_opt if a.method=='gray' else vectorized_opt
    triple=run(3,opt);double=run(2,opt)
    assert [[r['row'],r['orbit_size'],r['beta']] for r in triple]==EXPECTED
    if a.method=='both':
        for q,rows in [(2,double),(3,triple)]:
            for r in rows:
                assert gray_opt(r['row'],q)[0]==r['beta']
    hist={}
    for r in triple:
        h=hist.setdefault(r['beta'],[0,0])
        h[0]+=1;h[1]+=r['orbit_size']
    assert hist=={22:[4,322],23:[17,4376],24:[10,1862]}
    assert sum(r['orbit_size'] for r in triple)==6560
    assert sum(r['orbit_size'] for r in double)==255
    # Match the exact six protected binary similarity-type representatives.
    flags={'N1':[(1,2)],'N2':[(1,2),(2,4)],'S':[(3,3),(1,2),(2,1)],
           'J':[(3,3),(2,1)],'C':[(1,4),(2,1),(4,2)],'K':[(1,4),(2,1),(4,2),(2,4)]}
    byrow={r['row']:r['beta'] for r in double}
    double_types={}
    for name,twists in flags.items():
        v=[int(e in twists) for e in E];r=min(orbit(normalize(v,2),2))
        double_types[name]=[r,byrow[r]]
    assert {k:v[1] for k,v in double_types.items()}=={'N1':15,'N2':15,'S':16,'J':16,'C':15,'K':15}
    print(json.dumps(dict(triple=triple,double=double,double_types=double_types,
        histogram=hist,normalized_words=6560,orbit_representatives=31,
        exact_point_masks=31*(1<<21)+6*(1<<14)),sort_keys=True))
if __name__=='__main__':
    main()
