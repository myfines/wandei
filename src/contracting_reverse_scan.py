#!/usr/bin/env python3
"""Exact contracting reverse slopes on residue classes modulo 3**depth.
A word is ordered from terminal state towards its odd ancestors.
No floating-point operations or arbitrary exponent cutoff are used.
"""
from fractions import Fraction
from itertools import product


def words(length, total, prefix=()):
    if length == 1:
        if total >= 1:
            yield prefix + (total,)
        return
    for a in range(1, total-length+2):
        yield from words(length-1, total-a, prefix+(a,))


def reverse_residue(word):
    A = C = 0
    for j, a in enumerate(word):
        A += a
        C = (C << a) + 3**j
    mod = 3**len(word)
    return (C * pow(2**A, -1, mod)) % mod


def scan(depth):
    mod = 3**depth
    best = [Fraction(1)] * mod
    rows = []
    for d in range(1, depth+1):
        md = 3**d
        count = 0
        local = {}
        for A in range(d, md.bit_length()):
            b = Fraction(md, 2**A)
            assert b > 1
            for w in words(d, A):
                count += 1
                r = reverse_residue(w)
                assert r % 3 != 0
                local[r] = max(local.get(r, Fraction(1)), b)
        for r,b in local.items():
            for x in range(r, mod, md):
                if best[x] < b:
                    best[x] = b
        covered = sum(b>1 for b in best)
        rows.append((d,count,len(local),covered,mod))
    return rows,best


def check_small():
    for d in range(1, 6):
        for w in product(range(1,4), repeat=d):
            r = reverse_residue(w)
            x = r + 3**d * (100 + ((r+1)%2))
            assert x % 2 == 1
            for a in w:
                y = (2**a*x-1)
                assert y%3 == 0
                x = y//3
                assert x>0 and x%2==1
    for depth in range(1,5):
        rows,best = scan(depth)
        assert all(best[r]==1 for r in range(0,3**depth,3))
        # independent brute-force reverse tree: all paths with total <= floor(log2(3**depth))
        budget=(3**depth).bit_length()-1
        for r in range(3**depth):
            x=r+3**depth*(100+((r+1)%2))
            stack=[(x,0,0)]
            b=Fraction(1)
            while stack:
                y,d,A=stack.pop()
                if d:
                    b=max(b,Fraction(3**d,2**A))
                if d==depth:
                    continue
                for a in range(1,budget-A+1):
                    z=2**a*y-1
                    if z%3==0:
                        stack.append((z//3,d+1,A+a))
            assert b==best[r], (depth,r,b,best[r])


if __name__ == '__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('--depth',type=int,default=9)
    args=p.parse_args()
    check_small()
    print('independent checks passed')
    print('depth,words_at_depth,covered_residues_at_depth,covered_cumulative,total_residues')
    for d,w,c,u,m in scan(args.depth)[0]:
        print(f'{d},{w},{c},{u},{m}')
