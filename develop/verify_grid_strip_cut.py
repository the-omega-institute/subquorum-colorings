"""Exact coordinate controls for the even-strip cut bound; not its proof."""
import json
import random

rng = random.Random(20261228)
panels = restrictions = dp_checks = 0
for _ in range(1200):
    m, n = 2*rng.randint(1, 12), 2*rng.randint(1, 13)
    vs = [(i,j) for i in range(1,m+1) for j in range(1,n+1)]
    def adj(v):
        i,j=v
        return [(a,b) for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1))
                if 1<=a<=m and 1<=b<=n]
    edges=[(v,w) for v in vs for w in adj(v) if v<w]
    rng.shuffle(edges)
    matching=[]; occupied=set(); singletons=set()
    for u,v in edges:
        if rng.randrange(4)==0 and u not in occupied and v not in occupied:
            matching.append((u,v)); occupied.update((u,v))
    rng.shuffle(vs)
    for v in vs:
        if v in occupied or rng.randrange(3)==0:
            continue
        if sum(w in occupied for w in adj(v))<=1 and all(
            not any(x in occupied for x in adj(w)) for w in adj(v) if w in singletons
        ):
            singletons.add(v);occupied.add(v)
    assert all(sum(w in occupied for w in adj(v))<=1 for v in singletons)
    q=len(singletons)+len(matching)-m*n//2
    for axis,L in enumerate((m,n)):
        c=[0]*(L+1)
        for u,v in matching:
            if u[axis]!=v[axis]:
                c[min(u[axis],v[axis])]+=1
        total=0; costs=[]
        for r in range(0,10,2):
            cuts=[0]+[j for j in range(1,L) if j%10==r]+[L]
            loss=sum(c[j] for j in cuts[1:-1]);costs.append(loss);total+=loss
            assert q<=loss
            for a,b in zip(cuts,cuts[1:]):
                width=b-a;assert width in (2,4,6,8,10)
                tt={v for v in singletons if a<v[axis]<=b}
                mm=[(u,v) for u,v in matching if a<u[axis]<=b and a<v[axis]<=b]
                occ=tt|{v for e in mm for v in e}
                assert all(sum(w in occ for w in adj(v))<=1 for v in tt)
                assert len(tt)+len(mm)<=width*(n if axis==0 else m)//2
                restrictions+=1
        assert 5*q<=total
        D=[10**9]*(L+1);D[0]=0
        for i in range(2,L+1,2):
            D[i]=min(D[j]+c[j] for j in range(max(0,i-10),i,2))
        assert q<=D[L]<=min(costs)
        dp_checks+=1
    assert 10*q<=len(matching)
    panels+=1
print(json.dumps(dict(panels=panels,strip_restrictions=restrictions,dp_checks=dp_checks),sort_keys=True))
