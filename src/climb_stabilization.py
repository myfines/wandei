"""Exact 3-adic valuation ceiling for a deviating reverse word."""
from itertools import combinations_with_replacement

def v3(n):
    assert n>0
    v=0
    while n%3==0:
        n//=3
        v+=1
    return v

def ceiling(E):
    """Maximum v3(D) for first excess positive even, sum excess <=E.
    D is the positive correction for reverse composition in x+1 coordinates.
    Trailing exponent-one steps preserve v3(D).
    """
    best=(-1,())
    nodes=0
    def visit(h,used,D,word):
        nonlocal best,nodes
        nodes+=1
        v=v3(D)
        if v>best[0]:
            best=(v,word)
        # Later nonzero terms beyond v+1 cannot alter this valuation.
        for q in range(h+1,v+2):
            for e in range(1,E-used+1):
                visit(q,used+e,(D<<(q-h+e)) + ((1<<(1+e))-2)*3**(q-1),word+(1,)*(q-h-1)+(1+e,))
    for e in range(2,E+1,2):
        visit(1,e,(1<<(1+e))-2,(1+e,))
    return best,nodes

def budget(r):
    E=0
    while 31**(E+1)*2**r < 16**(E+1)*3**r:
        E+=1
    return E

def brute(E,L=12):
    actual=-1
    count=0
    for first in range(2,E+1,2):
        for rest in range(E-first+1):
            for pos in combinations_with_replacement(range(1,L),rest):
                a=[1]*L
                a[0]+=first
                for p in pos:
                    a[p]+=1
                D=0
                for i,x in enumerate(a):
                    D=(D<<x)+((1<<x)-2)*3**i
                actual=max(actual,v3(D))
                count+=1
    return actual,count

if __name__=='__main__':
    for E in range(2,9):
        actual,count=brute(E)
        assert actual==ceiling(E)[0][0]
        print('brute',E,count,actual)
    for r in range(6,21):
        e=budget(r)
        print('r,E,B',r,e,ceiling(e)[0][0])
