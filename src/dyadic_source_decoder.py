"""Exact dyadic-source coalescence decoder for the odd Collatz map.
Forward exponent words; no enumeration of alternative words.
"""
from collections import Counter

def v2(n):
    assert n > 0
    return (n & -n).bit_length()-1

def step(n):
    z=3*n+1
    a=v2(z)
    return z>>a,a

def encode(w):
    A=C=0
    for i,a in enumerate(reversed(w)):
        A+=a
        C=(C<<a)+3**i
    return A,C

def decode(k,A,C):
    if A<k or C<=0:
        return None
    w=[]
    for i in range(k-1,0,-1):
        d=C-3**i
        if d<=0:
            return None
        a=v2(d)
        A-=a
        if a<1 or A<i:
            return None
        w.append(a)
        C=d>>a
    if C!=1 or A<1:
        return None
    return tuple(w+[A])

def alternatives(w):
    """All smaller same-depth sources y+1=(n+1)/2**h whose normalized correction agrees."""
    k=len(w)
    A,C=encode(w)
    D=2**A+C-3**k
    if not D:
        return []
    t=0
    while w[t]==1:
        t+=1
    assert v2(D)==t+1
    out=[]
    for h in range(1,t+1):
        a=A-h
        c=(D>>h)-2**a+3**k
        v=decode(k,a,c)
        if v:
            out.append((h,v))
    return out

def run(limit=100000,K=12):
    counts=Counter()
    extra={}
    examples={}
    ncount=0
    for n in range(3,limit,4):
        x=n
        w=[]
        t=v2(n+1)-1
        ncount+=1
        found=False
        for k in range(1,K+1):
            x,a=step(x)
            w.append(a)
            for h,v in alternatives(w):
                y=((n+1)>>h)-1
                z=y
                ww=[]
                for _ in v:
                    z,b=step(z)
                    ww.append(b)
                assert z==x and tuple(ww)==v,(n,w,v,h,y,z,x)
                counts['witnesses']+=1
                if not found:
                    found=True
                    counts['sources']+=1
                    counts['first_'+str(k)]+=1
                    if k>t and w[t]==2:
                        counts['ending2']+=1
                        extra.setdefault(k,(n,tuple(w),h,v,y,x))
                examples.setdefault(h,(n,tuple(w),v,y,x))
            if k==t+1 and w[t]>=3:
                assert any(h==1 for h,_ in alternatives(w))
    return ncount,counts,extra,examples

def before_descent(limit=300000,K=15):
    counts=Counter()
    examples={}
    for n in range(3,limit,4):
        x=n
        w=[]
        t=v2(n+1)-1
        for k in range(1,K+1):
            x,a=step(x)
            w.append(a)
            if x<n:
                break
            if k>t and w[t]==2:
                al=alternatives(w)
                if al:
                    counts[k]+=1
                    examples.setdefault(k,(n,tuple(w),x,al))
                    break
    return counts,examples

if __name__=='__main__':
    print(run())
    print(before_descent())
