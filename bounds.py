"""Exact ledger extrema with physical interval bounds and an independent total."""
from dataclasses import dataclass
from fractions import Fraction as F


def f(x):
    return F(str(x))


@dataclass(frozen=True)
class Certificate:
    net: F
    allocation: tuple


def maximum(lo,hi,w,L,H,offset):
    preferred=sum(b if c>0 else a for a,b,c in zip(lo,hi,w))
    target=min(H,max(L,preferred))
    x=list(lo)
    left=target-sum(lo)
    for i in sorted(range(len(w)),key=lambda i:w[i],reverse=True):
        added=min(left,hi[i]-lo[i])
        x[i]+=added
        left-=added
        if left==0:
            break
    return Certificate(offset+sum(a*b for a,b in zip(w,x)),tuple(x))


def bounds(intervals,weights,total,offset=0):
    rows=[tuple(map(f,r)) for r in intervals]
    w=tuple(map(f,weights))
    if not rows or len(rows)!=len(w) or any(not 0<=a<=b for a,b in rows):
        raise ValueError("need matching weights and nonnegative ordered interval bounds")
    lo,hi=zip(*rows)
    L,H=map(f,total)
    L,H=max(L,sum(lo)),min(H,sum(hi))
    if L>H:
        raise ValueError("cumulative meter contradicts interval mass bounds")
    lower=maximum(lo,hi,tuple(-c for c in w),L,H,-f(offset))
    upper=maximum(lo,hi,w,L,H,f(offset))
    return Certificate(-lower.net,lower.allocation),upper


if __name__=="__main__":
    lower,upper=bounds([(0,6),(0,6)],[".25",".9"],(8,8),-4)
    for label,c in [("lower",lower),("upper",upper)]:
        print(label,"net:",float(c.net),"tCO2e; allocation:",list(map(str,c.allocation)))
    print("positive net requires first interval <",F(64,13),"tCO2")
