#!/usr/bin/env python3
"""Exact connected extremal Heawood covers in every degree.

Standard library only. The proof constructs five finite base covers by
sorted port allocation, then joins each to a fixed five-sheeted cover by
a type-preserving edge switch. The finite checks below are controls of
the infinite written induction, not its premise.
"""
from collections import deque
from itertools import product
import json

P=range(1,8)
EDGES=tuple((p-1,l+6) for p,l in product(P,repeat=2) if (p&l).bit_count()%2==0)
TREE=(0,1,2,3,4,5,6,7,8,9,12,15,18)
COTREE=(10,11,13,14,16,17,19,20)
S={
  2:[2,2,2,1,1,1,1, 1,1,1,0,1,1,1],
  3:[2,2,2,2,1,1,2, 2,2,1,1,2,2,2],
  4:[2,2,2,3,3,3,3, 2,2,2,3,2,2,2],
  5:[3]*14,
  6:[2,4,4,4,4,4,4, 3,4,3,4,3,4,3],
}
EXPECTED={
  2:{2:[1,0]},
  3:{6:[2,0,1]},
  4:{1:[3,0,1,2]},
  5:{7:[2,3,4,0,1]},
  6:{0:[4,1,2,3,0,5],3:[5,2,1,3,0,4],5:[1,3,4,5,2,0],
     7:[2,5,3,0,1,4],1:[0,2,5,1,4,3]},
}
def envelope(k):
    if k==1:return 7
    return 42*k//5-int(k%5==3)
def graph(k,perms):
    adj=[[] for _ in range(14*k)]
    for (p,l),f in zip(EDGES,perms):
        assert sorted(f)==list(range(k))
        for t,a in enumerate(f):
            u=p*k+t;v=l*k+a
            adj[u].append(v);adj[v].append(u)
    assert all(len(set(a))==3 for a in adj)
    return adj
def connected(adj):
    q=[0];seen={0}
    for v in q:
        for u in adj[v]:
            if u not in seen:q.append(u);seen.add(u)
    return len(seen)==len(adj)
def verify(k,perms,sel):
    adj=graph(k,perms)
    assert len(sel)==14 and all(len(x)==k for x in sel)
    D={v*k+t for v in range(14) for t in range(k) if sel[v][t]}
    assert len(D)==envelope(k)
    assert all(sum(u in D for u in adj[v])<=1 for v in D)
    assert all(v in D or u in D for v in range(14*k) for u in adj[v])
    assert connected(adj)
    return len(D)
def sorted_ports(k):
    s=S[k];nextPort=[0]*14;perms=[]
    for p,l in EDGES:
        x=s[p]+s[l]-k
        assert 0<=x<=min(s[p],s[l])
        a=list(range(nextPort[p],nextPort[p]+x));nextPort[p]+=x
        b=list(range(nextPort[l],nextPort[l]+x));nextPort[l]+=x
        assert nextPort[p]<=s[p] and nextPort[l]<=s[l]
        ap=[i for i in range(s[p]) if i not in a]
        bp=[i for i in range(s[l]) if i not in b]
        ao=list(range(s[p],k));bo=list(range(s[l],k))
        assert len(ap)==len(bo) and len(ao)==len(bp)
        f=[-1]*k
        for u,v in list(zip(a,b))+list(zip(ap,bo))+list(zip(ao,bp)):f[u]=v
        assert sorted(f)==list(range(k))
        perms.append(f)
    sel=[[i<s[v] for i in range(k)] for v in range(14)]
    return perms,sel
def compose(a,b):
    return [a[x] for x in b]
def inverse(a):
    return [a.index(i) for i in range(len(a))]
def normalized(k,perms):
    adj=[[] for _ in range(14)]
    for i in TREE:
        p,l=EDGES[i];adj[p].append((l,i,True));adj[l].append((p,i,False))
    h=[None]*14;h[0]=list(range(k));queue=[0]
    for v in queue:
        for w,e,fwd in adj[v]:
            if h[w] is None:
                h[w]=compose(h[v],inverse(perms[e]) if fwd else perms[e]);queue.append(w)
    assert len(queue)==14
    all_volt=[compose(compose(h[l],f),inverse(h[p])) for (p,l),f in zip(EDGES,perms)]
    assert all(all_volt[e]==list(range(k)) for e in TREE)
    return [all_volt[e] for e in COTREE]
def check_monodromy(k,perms):
    c=normalized(k,perms)
    for j,v in EXPECTED[k].items():assert c[j]==v
    q=[0];seen={0}
    for t in q:
        for v in EXPECTED[k].values():
            u=v[t]
            if u not in seen:q.append(u);seen.add(u)
    assert len(seen)==k
    return q
def join(k,perms,sel,core,coreSel):
    # Choose an arbitrary edge in the existing cover and a type-identical
    # lifted edge of the same base flag in the five-sheet core.
    # Every edge has at least one selected endpoint; the core realizes
    # all three possible ordered statuses above EVERY base edge.
    edge=0;p,l=EDGES[edge];t=0
    u=perms[edge][t]
    typ=(sel[p][t],sel[l][u])
    assert typ!=(False,False)
    r=next(r for r,w in enumerate(core[edge])
           if (coreSel[p][r],coreSel[l][w])==typ)
    out=[a+[k+y for y in b] for a,b in zip(perms,core)]
    i,j=t,k+r
    out[edge][i],out[edge][j]=out[edge][j],out[edge][i]
    news=[a+b for a,b in zip(sel,coreSel)]
    return out,news
def main():
    base={};summary=[];hist={}
    for k in range(2,7):
        p,s=sorted_ports(k);d=verify(k,p,s);reach=check_monodromy(k,p)
        base[k]=(p,s)
        summary.append(dict(k=k,selected=d,fibers=S[k],permutations=p,reachable_sheets=reach))
    core,coreSel=base[5]
    for j,(p,l) in enumerate(EDGES):
        ty=sorted((coreSel[p][t],coreSel[l][u]) for t,u in enumerate(core[j]))
        assert ty==[(False,True)]*2+[(True,False)]*2+[(True,True)]
    vertices=0;edges=0;composed=0
    for k0,(p0,s0) in base.items():
        p,s=p0,s0;k=k0
        for _ in range(20):
            p,s=join(k,p,s,core,coreSel);k+=5
            d=verify(k,p,s)
            assert d==envelope(k)
            vertices+=14*k;edges+=21*k;composed+=1
            hist[k]=d
    # All base graph flags lie on a 6-cycle: directly verify one cycle
    # per flag using the unique line through each pair of points.
    E=set(EDGES);cycle_checks=0
    def pairline(p,q):
        lines=[l for l in range(7,14) if (p,l) in E and (q,l) in E]
        assert len(lines)==1
        return lines[0]
    for p,l in EDGES:
        q=next(q for q in range(7) if q!=p and (q,l) in E)
        r=next(r for r in range(7) if (r,l) not in E)
        m=pairline(q,r);n=pairline(r,p)
        cyc=[p,l,q,m,r,n]
        assert len(set(cyc))==6
        assert all((min(a,b),max(a,b)) in E for a,b in zip(cyc,cyc[1:]+cyc[:1]))
        cycle_checks+=1
    print(json.dumps(dict(base_witnesses=summary,composed_covers=composed,
                         lifted_vertices_checked=vertices,lifted_edges_checked=edges,
                         highest_degree=max(hist),base_cycles=cycle_checks,
                         composition_values=hist),sort_keys=True))
if __name__=='__main__':main()
