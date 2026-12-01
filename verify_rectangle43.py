#!/usr/bin/env python3
"""Exact rational-interval certificate for rectangle43.csv (standard library only).

The decimal centres and radian angles are interpreted EXACTLY as rationals.
The trigonometric rotations are not rounded or replaced by rational rotations.
Taylor's theorem encloses sin and cos; all remaining arithmetic is rational.
No packing search, external data or numerical optimization is used.
"""
import argparse
import csv
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

Q = 10**60
M = 40
FIELDS = ['id','n','square_id','x','y','angle']
WIDTH = F('4.997431')
HEIGHT = F('9.997431')

class I:
    __slots__ = ('lo','hi')
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        if self.lo > self.hi:
            raise ValueError('reversed interval')
    def __add__(self, x):
        x = lift(x)
        return I(self.lo+x.lo, self.hi+x.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,x):
        return self + (-lift(x))
    def __rsub__(self,x):
        return lift(x) + (-self)
    def __mul__(self,x):
        x=lift(x)
        p=[a*b for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __abs__(self):
        if self.lo>=0:return self
        if self.hi<=0:return -self
        return I(0,max(-self.lo,self.hi))

def lift(x):
    return x if isinstance(x,I) else I(x)

def rounded_interval(center, error):
    lo,hi=center-error,center+error
    return I(F((lo*Q).__floor__(),Q), F((hi*Q).__ceil__(),Q))

def trig(t):
    """Taylor remainder: |R_cos|<=|t|^82/82!, |R_sin|<=|t|^83/83!."""
    if abs(t)>2:raise ValueError('certificate domain requires |angle| <= 2')
    if t==0:return I(1),I(0)
    c=sum(((-1)**k*t**(2*k)/math.factorial(2*k) for k in range(M+1)),F(0))
    s=sum(((-1)**k*t**(2*k+1)/math.factorial(2*k+1) for k in range(M+1)),F(0))
    ec=abs(t)**(2*M+2)/math.factorial(2*M+2)
    es=abs(t)**(2*M+3)/math.factorial(2*M+3)
    return rounded_interval(c,ec),rounded_interval(s,es)

def read(path):
    with path.open(newline='') as f:
        r=csv.DictReader(f)
        if r.fieldnames!=FIELDS:raise ValueError('wrong header')
        rows=list(r)
    if len(rows)!=43:raise ValueError('need 43 squares')
    if len({int(x['id']) for x in rows})!=43:raise ValueError('repeated id')
    if {int(x['square_id']) for x in rows}!=set(range(43)):raise ValueError('square ids')
    if any(int(x['n'])!=43 for x in rows):raise ValueError('wrong n')
    rows.sort(key=lambda x:int(x['square_id']))
    return [tuple(F(r[k]) for k in ('x','y','angle')) for r in rows]

def floor_decimal(x, digits=24):
    s=10**digits
    n=(x*s).__floor__()
    sign='-' if n<0 else ''
    n=abs(n)
    return f'{sign}{n//s}.{n%s:0{digits}d}'

def ceil_decimal(x, digits=24):
    s=10**digits
    n=(x*s).__ceil__()
    sign='-' if n<0 else ''
    n=abs(n)
    return f'{sign}{n//s}.{n%s:0{digits}d}'

def check(points,width=WIDTH,height=HEIGHT):
    prepared=[];wall_slacks=[];left=[];right=[];bottom=[];top=[]
    for x,y,a in points:
        c,s=trig(a); h=(abs(c)+abs(s))*F(1,2)
        left.append(x-h);right.append(x+h);bottom.append(y-h);top.append(y+h)
        wall_slacks.extend([width/2-abs(x)-h.hi,height/2-abs(y)-h.hi])
        prepared.append((x,y,c,s))
    gap_lower=[];bad=[]
    for i,(x,y,c,s) in enumerate(prepared):
        for j in range(i):
            X,Y,C,S=prepared[j];dx=x-X;dy=y-Y
            radius=(1+abs(c*C+s*S)+abs(s*C-c*S))*F(1,2)
            gaps=[abs(dx*c+dy*s)-radius,abs(-dx*s+dy*c)-radius,
                  abs(dx*C+dy*S)-radius,abs(-dx*S+dy*C)-radius]
            g=max(t.lo for t in gaps)
            gap_lower.append(g)
            if g<=0:bad.append([j,i])
    wlo=max(t.lo for t in right)-min(t.hi for t in left)
    whi=max(t.hi for t in right)-min(t.lo for t in left)
    hlo=max(t.lo for t in top)-min(t.hi for t in bottom)
    hhi=max(t.hi for t in top)-min(t.lo for t in bottom)
    return {'valid':not bad and min(wall_slacks)>=0,'squares':len(points),
        'theorem_margin_bounds_pass':min(gap_lower)>F(2,10**8) and min(wall_slacks)>F(7,10**8),
        'all_pairs_checked':len(gap_lower),'failed_or_unresolved_pairs':bad,
        'minimum_separating_gap_lower':floor_decimal(min(gap_lower)),
        'minimum_wall_slack_lower':floor_decimal(min(wall_slacks)),
        'width_interval':[floor_decimal(wlo),ceil_decimal(whi)],
        'height_interval':[floor_decimal(hlo),ceil_decimal(hhi)],
        'claimed_container':[str(width),str(height)],
        'common_squeeze':str(5-width),
        'arithmetic':'exact fractions with rigorous Taylor and outward-grid bounds',
        'trig_grid_denominator':str(Q),'Taylor_M':M}

def main():
    if not __debug__:raise SystemExit('Run without -O: self-test assertions must remain enabled.')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('csv',nargs='?',type=Path,default=Path(__file__).with_name('rectangle43.csv'))
    ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args();points=read(a.csv);out=check(points)
    out['source_sha256']=hashlib.sha256(a.csv.read_bytes()).hexdigest()
    if a.self_test:
        duplicate=points.copy();duplicate[1]=duplicate[0]
        neg=check(duplicate)
        small=check(points,height=F('9.9974308'))
        assert not neg['valid'] and [0,1] in neg['failed_or_unresolved_pairs']
        assert not small['valid']
        assert out['valid']
        # Independent elementary controls for interval sign and multiplication.
        assert (I(-2,3)*I(-5,-4)).lo==-15
        assert (I(-2,3)*I(-5,-4)).hi==10
        assert abs(I(-2,3)).lo==0 and abs(I(-2,3)).hi==3
        out['controls']={'duplicate_square_rejected':True,'undersized_box_rejected':True,
                         'positive_saved_witness_accepted':True,'interval_sanity_passed':True}
    print(json.dumps(out,indent=2))
    raise SystemExit(0 if out['valid'] and out['theorem_margin_bounds_pass'] else 1)

if __name__=='__main__':main()
