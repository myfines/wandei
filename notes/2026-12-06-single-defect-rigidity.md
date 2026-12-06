# Single-defect prefix rigidity

Partial result, no Collatz proof or novelty claim. Let U be the odd-only Syracuse map, n>=15 an odd multiple of 3, and suppose the forward prefix is (1^t,2,1^s) with t>=1,s>=0. Put k=t+s+1 and x=U^k(n). Then no positive odd ancestor y<n of x exists at depth <=k+3. The bound is sharp for some n.

## Proof

The shifted forward identity is
  2^(k+1)(x+1)=3^k(n+1)+D, D=2^(t+1)3^s.
In particular v3(x+1)=s.

Suppose a witness exists and truncate at its first hit y<n. Write d=k+u for its depth and E for its total reverse excess (sum of a_i-1). Each reverse input z>=n. For R_a(z)=(2^a z-1)/3, convexity gives
  (R_(1+e)(z)+1)/(z+1) >= (2/3)*(2-1/(n+1))^e.
Multiplying and using x+1>(3/2)^k*(n+1)/2 yields
  (31/16)^E < 2*(3/2)^u.
Since u<=3 and (31/16)^3>27/4, E<=2. Also u>=-1 since the right side is <=8/9 for u<=-2. In particular d>=k-1>s.

For the reverse word define D' by D'_0=0, D'_i=2^a_i D'_(i-1)+(2^a_i-2)3^(i-1). Then
  3^d(y+1)=2^(u+E-1)*(3^k(n+1)+D)-D'.
Powers of 2 with negative exponents can be treated as rationals whose denominators are coprime to 3. The first term has 3-adic valuation s<d. Thus v3(D')=s. E=0 is impossible since D'=0.

E=1: exactly one exponent 2, at inverse position i. Then D'=2^(d-i+1)3^(i-1), so i=s+1 and D'=2^u D. Cancellation gives y+1=(2/3)^u(n+1). If u<=0 then y>=n; if u>0, integrality fails because n+1 is not divisible by 3.

E=2, one exponent 3 at inverse position i: D'=2^(d-i+1)3^i, so i=s (impossible if s=0). Then D'=2^(u+1)D and y+1=2*(2/3)^u(n+1). Again u<=0 prevents descent and u>0 prevents integrality.

E=2, two exponents 2 at positions i<l: D'=2^(d-i+2)3^(i-1)+2^(d-l+1)3^(l-1). Its valuation forces i=s+1. Cancelling the first summand against 2^(u+1)D leaves
  3^d(y+1)=2^(u+1)3^k(n+1)-2^(d-l+1)3^(l-1).
Since l-1<d and v3(n+1)=0, divisibility forces l-1=k (otherwise the two valuations differ and their minimum is <d). Thus u>=1 and
  3^u(y+1)=2^u(2n+1),
impossible modulo 3. QED.

The prefix exists for arbitrarily large positive n for any t>=1,s>=0: take n=2^(t+1)m-1 with m=-3^(-t-1) mod 2^(s+2), and enforce n=0 mod 3 by CRT. The prefix has every forward slope >1. Hence no fixed forward horizon, combined with inverse horizon at most forward length+3, suffices for all such n. This is a limitation of that method, not a counterexample.

## Reproducible verification

Executed the following exact Python experiment locally. Output: 4177 checkpoints, 16708 comparisons, zero mismatches. Sharp witness: n=1275, x=2153, word (3,1,1,2,1,1,1), y=1007. The finite inverse search is exhaustive because R_a(z)+1 >= (2/3)(z+1) bounds each intermediate state of any path to a smaller endpoint within the depth budget.

```python
def step(x):
    z=3*x+1
    a=(z&-z).bit_length()-1
    return z>>a,a

def smaller(x,n,D):
    stack=[(x,())]
    while stack:
        z,w=stack.pop(); h=len(w)
        if z<n: return w,z
        if h==D or z%3==0: continue
        rem=D-h-1
        cap=3**rem*n//2**rem-1
        a=1 if z%3==2 else 2
        while (2**a*z-1)//3<=cap:
            stack.append(((2**a*z-1)//3,w+(a,))); a+=2
    return None

checkpoints=checks=0
for n in range(15,50000,12):
    x=n;t=0
    while x%4==3:
        x=step(x)[0];t+=1
    x,a=step(x)
    if a!=2: continue
    s=0
    while True:
        k=t+1+s; checkpoints+=1
        for r in range(4):
            assert smaller(x,n,k+r) is None,(n,t,s,r)
            checks+=1
        y,a=step(x)
        if a!=1:break
        x=y;s+=1
assert smaller(2153,1275,7)==((3,1,1,2,1,1,1),1007)
print(checkpoints,checks)
```

No independent formalization or exhaustive literature novelty check. Related line of research: Terras coefficient stopping times and the working manuscript https://rstation.ai/problems/collatz/papers/1 . Next target: quantify required inverse excess for multiple nonunit defects, and find an adaptive rule that guarantees global descent (not merely a larger finite obstruction).
