#!/usr/bin/env python3
"""Exact arithmetic controls for the general Heawood fiber-ceiling proof."""
from itertools import combinations_with_replacement
from collections import Counter
import json
P=range(1,8)
def adjacent(i,j):
    return (i//7 != j//7) and (((i%7+1)&(j%7+1)).bit_count()%2==0)
A=[[int(adjacent(i,j)) for j in range(14)] for i in range(14)]
M=[[2*int(i==j)+A[i][j] for j in range(14)] for i in range(14)]
C=[[10*int(i==j)-2 if i//7==j//7 else 3-5*A[i][j] for j in range(14)] for i in range(14)]
checks=0
for i in range(14):
    for j in range(14):
        assert sum(M[i][k]*C[k][j] for k in range(14)) == 10*int(i==j)
        assert sum(C[i][k]*M[k][j] for k in range(14)) == 10*int(i==j)
        checks+=2
assert all(sum(row)==2 for row in C)
counts={}; tested=0
for k in (5,1,2,3,4):
    d=42*k//5; delta=42*k-5*d
    hist=Counter()
    for seq in combinations_with_replacement(range(14),delta):
        f=[0]*14
        for i in seq:f[i]+=1
        ten_s=[6*k-sum(C[i][j]*f[j] for j in range(14)) for i in range(14)]
        int_solution=all(x%10==0 for x in ten_s)
        xor=[0,0]
        for i,v in enumerate(f):
            if v%2:xor[i//7]^=i%7+1
        assert int_solution==(xor==[0,0])
        # Verify exact solution, independent of the parity test.
        for i in range(14):
            assert sum(M[i][j]*ten_s[j] for j in range(14))==10*(3*k-f[i])
        if int_solution:
            hist['integer']+=1
            if all(v%2==0 for v in f):hist['all_even']+=1
            if all(0<=v<=10*k for v in ten_s):hist['bounded_at_representative']+=1
        tested+=1
    counts[k%5]=dict(hist)
assert [counts[i].get('integer',0) for i in range(5)]==[1,14,119,0,14]
assert counts[2]['all_even']==105
# Affine symbolic cap contradiction: k=5m+3 and one isolate at any base vertex.
# ten_s = 30m + (18-C_col), so every nonneighbor on the opposite side is 30m+15.
affine_checks=0
for v in range(14):
    for i in range(14):
        const=18-C[i][v]; slope=30
        if i//7==v//7:
            assert const==(10 if i==v else 20)
        elif adjacent(i,v):
            assert const==20
        else:
            assert const==15 and slope%10==0
        affine_checks+=1
print(json.dumps(dict(matrix_entries_checked=checks,compositions_checked=tested,
                      affine_checks=affine_checks,pattern_counts=counts),sort_keys=True))
