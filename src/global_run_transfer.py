"""Exact tests for height-sensitive reverse barrier transfer on any unit run."""
from functools import lru_cache

def v3(n):
    assert n>0
    v=0
    while n%3==0:
        n//=3; v+=1
    return v

@lru_cache(None)
def ceiling(E):
    best=0; nodes=0
    def go(h,u,D):
        nonlocal best,nodes
        v=v3(D); best=max(best,v); nodes+=1
        for q in range(h+1,v+2):
            for e in range(1,E-u+1):
                go(q,u+e,(D<<(q-h+e))+((1<<(1+e))-2)*3**(q-1))
    for e in range(2,E+1,2):
        go(1,e,(1<<(1+e))-2)
    return best,nodes

def budget(N,p,r):
    # Strict bound: ((2N+1)/(N+1))^E < (3/2)^r*(N+1)/(p+1).
    if r<=0: return -1
    lhs=(2**r)*(p+1); rhs=3**r*(N+1)
    if lhs>=rhs: return -1
    E=0
    while lhs*(2*N+1)<rhs*(N+1):
        lhs*=2*N+1; rhs*=N+1; E+=1
    return E

def smaller(x,N,D):
    if D<0: return False
    stack=[(x,0)]
    while stack:
        z,h=stack.pop()
        if z<N: return True
        if h==D or z%3==0: continue
        rem=D-h-1
        cap=3**rem*N//2**rem-1
        a=1 if z%3==2 else 2
        while (2**a*z-1)//3<=cap:
            stack.append(((2**a*z-1)//3,h+1)); a+=2
    return False

def check(limit=8192):
    cases=hits=pruned=0
    for p in range(15,limit,4):
        xs=[p]
        while xs[-1]%4==3: xs.append((3*xs[-1]+1)//2)
        for j,x in enumerate(xs[1:],1):
            for N in {p,max(15,p//2),max(15,p//4)}:
                for r in range(1,11):
                    E=budget(N,p,r)
                    b=min(j,ceiling(E)[0]) if E>=2 else 0
                    got=smaller(x,N,j+r)
                    pred=smaller(xs[b],N,b+r)
                    assert got==pred,(p,j,N,r,E,b,got,pred)
                    cases+=1; hits+=got; pruned+=b<j
    return cases,hits,pruned

if __name__=='__main__':
    for E in range(2,19): print(E,ceiling(E))
    print('checks,hits,shortened',check())
