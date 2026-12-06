"""Elementary Collatz reduction via two residue classes of tripling cofactors."""
from collections import Counter

def T(n):
    return (3*n+1)//2 if n&1 else n//2

def jump(n,h):
    for _ in range(h):
        n=T(n)
    return n

def allowed(q):
    return q%8==5 or q%16==9

def reduction(n):
    """Return (q,i,j,charge,kind): T^i(n)=T^j(3*q if charge else q)."""
    assert n>1
    if n%2==0:
        return n//2,1,0,False,'even'
    if n%4==1:
        return (3*n+1)//4,2,0,False,'odd_direct'
    if n%3==2:
        return (2*n-1)//3,0,1,False,'inverse'
    h=((n+1)&-(n+1)).bit_length()-1
    v=3**h*((n+1)>>h)-1
    if v%4==0:
        return (n-1)//2,h+2,h+1,False,'merge_half'
    if n%3==0:
        return n//3,0,0,True,'charge_third'
    return (2*n+1)//3,h+2,h+3,True,'charge_double'

def check(limit):
    counts=Counter()
    qs=set()
    maxh=0
    for n in range(2,limit+1):
        q,i,j,charge,kind=reduction(n)
        assert 0<q<n,(n,q)
        if charge:
            assert allowed(q) and 3*q<=2*n+1,(n,q)
            assert q not in qs,(n,q)
            qs.add(q)
        assert jump(n,i)==jump(q*(3 if charge else 1),j),(n,q,i,j,charge,kind)
        maxh=max(maxh,i,j)
        counts[kind]+=1
    return counts,len(qs),maxh

if __name__=='__main__':
    import sys
    print(check(int(sys.argv[1]) if len(sys.argv)>1 else 10**6))
