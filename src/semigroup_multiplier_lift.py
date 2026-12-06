"""Exact finite-clock multiplier coalescence via affine parity cylinders."""
def T(n): return (3*n+1)//2 if n&1 else n//2

def branches(r,h):
    a,b=1<<h,r
    out=[(a,b)]
    for _ in range(h):
        if b&1: a=3*a//2; b=(3*b+1)//2
        else: a//=2; b//=2
        out.append((a,b))
    return out

def exact(p,h):
    M=1<<h; hits=set(); resonant=0
    for r in range(1,M+1):
        A=branches(r,h)
        B=[(p*a,b) for a,b in branches(p*r,h)]
        for a,b in A:
            for c,d in B:
                if a==c:
                    if b==d: resonant+=1
                elif (d-b)%(a-c)==0:
                    u=(d-b)//(a-c)
                    if u>=0: hits.add(r+M*u)
    return hits,resonant

def direct(p,n,h):
    a,b=n,p*n; A={a};B={b}
    if a==b:return True
    for _ in range(h):
        a,b=T(a),T(b)
        if a==b or a in B or b in A:return True
        A.add(a);B.add(b)
    return False

if __name__=='__main__':
    for p in (5,7,11):
        for h in range(1,13):
            hits,res=exact(p,h)
            assert res==0 and max(hits,default=0)<3**h
            if h<=8:
                assert hits=={n for n in range(1,3**h) if direct(p,n,h)}
            assert all(direct(p,n,h) for n in hits)
            if h in (4,6,8,10,12): print(p,h,len(hits),max(hits,default=0),flush=True)
    for h in (4,8,12):
        print('resonant p3',h,exact(3,h)[1],flush=True)
