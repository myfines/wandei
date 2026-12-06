"""Exact initial-climb classification including slopes greater than one."""
from itertools import combinations_with_replacement
from fractions import Fraction


def v3(n):
    v=0
    while n%3==0:
        n//=3; v+=1
    return v


def budget(r):
    e=0
    while 31**(e+1)*2**r<16**(e+1)*3**r:
        e+=1
    return e


def ceiling(E):
    best=0
    def visit(h,used,D):
        nonlocal best
        v=v3(D); best=max(best,v)
        for q in range(h+1,v+2):
            for e in range(1,E-used+1):
                visit(q,used+e,(D<<(q-h+e))+((1<<(1+e))-2)*3**(q-1))
    for e in range(2,E+1,2):
        visit(1,e,(1<<(1+e))-2)
    return best


def scan(s):
    m=3**s; E=budget(s); B=ceiling(E)
    classes={}; exceptions=set(); nodes=0; noncontracting=0
    for b in range(1,B+1):
        d=b+s; mb=3**b
        for f in range(2,E+1,2):
            for e in range(E-f+1):
                p=2**(s+f+e); inv=pow(p,-1,m)
                for positions in combinations_with_replacement(range(1,d),e):
                    a=[1]*d; a[0]+=f
                    for i in positions: a[i]+=1
                    D=0
                    for i,ai in enumerate(a):
                        D=(D<<ai)+((1<<ai)-2)*3**i
                    nodes+=1
                    if D%mb: continue
                    H=D//mb; q=(H*inv-1)%m
                    if q%3: continue
                    if p<m:
                        classes[q]=min(b,classes.get(q,b))
                    else:
                        noncontracting+=1
                        cap=(H-1)//(p-m)-1
                        mod2=2**(b+1)
                        N=q+m*(((-1-q)*pow(m,-1,mod2))%mod2)
                        step=m*mod2
                        if N<15: N+=((15-N+step-1)//step)*step
                        while N<=cap:
                            exceptions.add((N,b)); N+=step
    return classes,exceptions,(E,B,nodes,noncontracting)


def smaller(x,N,D):
    stack=[(x,0)]
    while stack:
        z,h=stack.pop()
        if z<N: return True
        if h==D or z%3==0: continue
        rem=D-h-1; cap=3**rem*N//2**rem-1
        a=1 if z%3==2 else 2
        while (2**a*z-1)//3<=cap:
            stack.append(((2**a*z-1)//3,h+1)); a+=2
    return False


def exception_ceiling(r):
    """Exact upper bound on N+1 for noncontracting first-hit words."""
    best=Fraction(0); arg=None
    for s in range(1,r+1):
        m=3**s
        for e in range(m.bit_length()-s,s):
            p=2**(s+e); b=Fraction(p*e,2*(p-m))
            if b>best: best=b; arg=(s,e)
    return best,arg


if __name__=='__main__':
    import sys
    R=int(sys.argv[1]) if len(sys.argv)>1 else 13
    data={}
    for s in range(1,R+1):
        c,x,stats=scan(s); data[s]=(c,x)
        print(s,stats,'classes',len(c),'exceptions',len(x),flush=True)
        if s>=6:
            for j in (1,2,10000):
                u=set(); m=3**s
                for t,(cs,_) in data.items():
                    for q,b in cs.items():
                        if b<=j: u.update(range(q,m,3**t))
                print('  j',j,'cumulative',len(u),'density',len(u)/(m//3),flush=True)
    cases=0
    for n in range(15,6000,6):
        x=n; j=0
        while x%4==3 and j<6:
            x=(3*x+1)//2; j+=1
            for r in range(5,R+1):
                pred=any(data[s][0].get(n%3**s,10**9)<=j or any(N==n and b<=j for N,b in data[s][1]) for s in range(1,r+1))
                got=smaller(x,n,j+r)
                assert pred==got,(n,j,r,pred,got)
                cases+=1
    print('verified',cases)
    for r in (15,30,100,300,1000):
        bound,arg=exception_ceiling(r)
        print('exception ceiling',r,bound.numerator//bound.denominator,arg)
