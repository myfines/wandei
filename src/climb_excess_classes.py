#!/usr/bin/env python3
"""Exact first-smaller-source residue classes through excess reverse depth 9."""
from itertools import combinations_with_replacement


def scan(j, r):
    d, m, M = j+r, 3**r, 3**j
    out = set()
    # At a first smaller endpoint, (31/16)^E < (3/2)^r.
    E = 0
    while 31**(E+1)*2**r < 16**(E+1)*3**r:
        E += 1
    assert 2**(r+E) < m  # holds for r=6,7,8,9
    for e in range(E+1):
        for inds in combinations_with_replacement(range(d),e):
            a = [1]*d
            for i in inds:
                a[i] += 1
            A, C = d+e, 0
            for i,v in enumerate(a):
                C = (C << v)+3**i
            s = 2**(A-j)
            B = s*M-2**A-C
            if B%M:
                continue
            q = (-(B//M)*pow(s,-1,m))%m
            if q%3 == 0:
                out.add(q)
    return out


def cumulative(j):
    prior = set()
    ans = {}
    for r in range(6,10):
        prior = {x+t*3**(r-1) for x in prior for t in range(3)}|scan(j,r)
        ans[r] = prior
    return ans


def smaller(x,N,D):
    # Independent complete bounded inverse search.
    stack = [(x,0)]
    while stack:
        z,h = stack.pop()
        if z<N:
            return True
        if h==D or z%3==0:
            continue
        rem = D-h-1
        cap = 3**rem*N//2**rem-1
        a = 1 if z%3==2 else 2
        while (2**a*z-1)//3 <= cap:
            stack.append(((2**a*z-1)//3,h+1))
            a += 2
    return False


def check(limit=30000):
    pred = {j:cumulative(j) for j in (1,2)}
    for j in range(3,9):
        assert cumulative(j)==pred[2]
    cases=hits=0
    for N in range(15,limit,6):
        x,j=N,0
        while x%4==3 and j<6:
            x=(3*x+1)//2
            j+=1
            for r in range(5,10):
                expected=r>=6 and N%3**r in pred[min(j,2)][r]
                result=smaller(x,N,j+r)
                assert result==expected,(N,j,r,result,expected)
                cases+=1
                hits+=result
    return cases,hits


if __name__=='__main__':
    for j in (1,2):
        print('j=',j)
        prior=set()
        for r,classes in cumulative(j).items():
            lifted={x+t*3**(r-1) for x in prior for t in range(3)}
            print(r,len(classes),sorted(classes-lifted))
            prior=classes
    print('CHECKS, HITS:',check())
