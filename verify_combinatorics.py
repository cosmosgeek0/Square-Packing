#!/usr/bin/env python3
"""Exact corner-grid controls and archived finite-graph certificate checks.
No external packages or solver. Full proofs are in the manuscript.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json

def members(mask):
    while mask:
        bit=mask & -mask
        yield bit.bit_length()-1
        mask-=bit

def check_graph(case):
    A=[int(x,16) for x in case['adjacency']];n=len(A);full=(1<<n)-1
    for i,row in enumerate(A):
        assert row>>i&1 and row&~full==0
        for j in members(row):assert A[j]>>i&1
    witness=int(case['independent_set'],16)
    assert witness&~full==0
    for i in members(witness):assert A[i]&witness==1<<i
    D=case['denominator'];assert isinstance(D,int) and D>0
    coverage=[0]*n;total=0
    for encoded,w in case['clique_cover']:
        C=int(encoded,16);assert C and C&~full==0
        assert isinstance(w,int) and w>0
        for i in members(C):
            assert C&~A[i]==0
            coverage[i]+=w
        total+=w
    assert min(coverage)>=D
    assert witness.bit_count()==total//D==35
    return {'key':case['key'],'vertices':n,'witness_size':witness.bit_count(),
            'cover_bound':str(F(total,D)),'cover_sum_numerator':total,
            'cover_denominator':D,'minimum_coverage':min(coverage),'alpha':35}

def corner_controls():
    checked=0
    for K in range(1,4):
        for f in (F(0),F(1,10**6),F(1,2),F(999999,10**6)):
            L=K+f
            for a,b,c,d in product(range(K+1),repeat=4):
                C=list(product(range(a),range(b)));D=list(product(range(c),range(d)))
                edges=[sum(1<<v for v,(k,l) in enumerate(D)
                    if abs(L-i-k-1)<1 and abs(L-j-l-1)<1) for i,j in C]
                # Exact independent brute-force minimum vertex cover.
                best=len(C)+len(D)
                for mask in range(1<<len(C)):
                    forced=0
                    for u,row in enumerate(edges):
                        if not mask>>u&1:forced|=row
                    best=min(best,mask.bit_count()+forced.bit_count())
                expected=max(0,a+c-K)*max(0,b+d-K)
                assert best==expected
                # Directly check the proposed deletion cover and matching.
                erase=[u for u,(i,j) in enumerate(C) if i>=K-c and j>=K-d]
                assert len(erase)==expected
                assert all(not edges[u] for u in range(len(C)) if u not in erase)
                mates=[]
                for u in erase:
                    i,j=C[u];v=D.index((K-1-i,K-1-j))
                    assert edges[u]>>v&1
                    mates.append(v)
                assert len(set(mates))==expected
                checked+=1
    return checked

def main():
    if not __debug__:raise SystemExit('Run without -O: certificate assertions must remain enabled.')
    source=Path(__file__).with_name('finite_graphs.json')
    data=json.loads(source.read_text())
    r={'corner_grid_exact_cases':corner_controls(),
       'finite_graph_scope':data['scope'],
       'finite_graph_certificates':[check_graph(x) for x in data['cases']]}
    # Reject a genuinely corrupted cover: remove all clique weights.
    bad=data['cases'][0].copy();bad['clique_cover']=[]
    try:check_graph(bad)
    except AssertionError:r['uncovered_graph_negative_control']='rejected'
    else:raise RuntimeError('negative control accepted')
    print(json.dumps(r,indent=2))
if __name__=='__main__':main()
