# Initial-climb excess-depth classification through 9 — 2026-12-06

This extends the climb rigidity checkpoint. No proof of the full conjecture or novelty claim.

Let N>=15 be an odd multiple of 3, and let its first j>=1 odd-only forward steps have exponent 1. Thus x_j+1=(3/2)^j(N+1). Let d be the first depth along a legal reverse path from x_j at which a positive odd endpoint is <N; write r=d-j, and write every exponent as a_i=1+e_i, with E=sum e_i.

## Uniform excess budget

Every input z on that path before the first smaller endpoint is >=N. For R_a(z)=(2^a z-1)/3,
(R_{1+e}(z)+1)/(z+1)=(2/3)[(z/(z+1))*2^e+1/(z+1)].
By convexity of t^e for integer e>=1 (and equality for e=0),
the bracket is at least ((2z+1)/(z+1))^e >= (31/16)^e.
Multiplication along the path gives
(y+1)/(N+1) >= (2/3)^r(31/16)^E.
A first smaller endpoint has y+1<N+1, so necessarily
(31/16)^E < (3/2)^r.
In particular r>0. At r=6,7,8,9 the maximal E is respectively 3,4,4,5.
For each of these r, this implies slope alpha=2^(r+E)/3^r<1.
The earlier rigidity note excludes r<=5.

## Reduction to j=1 or j=2, valid for arbitrary j

A reverse path must deviate from the original exponent-one reverse path: that path returns to N and stops. At its first deviation, the original parent is p=x_t, 0<=t<j, and its alternative is 4^s p+(4^s-1)/3 (s>=1); the exponent is 1+2s. If t>=1 then p=-1 mod3. For s=1 the alternative is divisible by 3 and >N, so cannot succeed. For s=2 it is 16p+5=1 mod3, requiring the next exponent to be even. This consumes at least 5 units of E in total. For s>=3 it consumes at least 6 already.

Consequently at r=6,7,8 the only possible deviation is at t=0. At r=9 an earlier deviation must have s=2, next exponent 2 and all subsequent exponents 1. In that case the endpoint obeys
y+1 = 2^(r-1)*64*(N+1)/3^r - 42*2^(t+r-1)/3^(t+r).
If t>1, multiplying by 3^(t+r) gives a first term divisible by 3^t and a second term having 3-adic valuation exactly 1, which is incompatible with integer y. Thus t=1 is the only possible earlier deviation.
Any successful word therefore consists of an initial sequence of undoing the original steps, followed by a suffix starting from x_1 or x_2. This proves stabilization at j=2 for the stated depths; it is not an inference from observed numerical stabilization.

## Exact enumeration

For a reverse word of length d=j+r and total exponent A=d+E, let C_0=0, C_i=2^(a_i) C_(i-1)+3^(i-1).
The endpoint is
y=(2^(A-j)3^j N+B)/3^(j+r),
where B=2^(A-j)3^j-2^A-C_d.
Since N is integral, a solution requires 3^j|B, then the unique congruence
N=-(B/3^j)*(2^(A-j))^(-1) mod 3^r.
Require 3|N. Integrality of the endpoint implies all intermediate inverses integral by reduction modulo successive powers of 3. Positive odd inputs and legal inverse steps give positive odd outputs. In the selected r range every enumerated word has slope alpha<1; the affine constant b satisfies b+1<=alpha (apply R_a to the formal constant), hence the endpoint is smaller than N. The procedure is exhaustive for first hits by the excess budget; union with earlier depths handles paths reaching a smaller endpoint before the queried depth.

New classes by first possible excess depth:
- r=6: 273 mod 729.
- r=7: 30,111,444,1623,1845 mod 2187.
- r=8: none.
- r=9: 192,894,2595,3306,3729,6276,7977,9111,10236,11994,12504,13455,14070,14205,16146,16425,16761,18126,18741,19260 mod 19683, and additionally 3690 mod 19683 if j>=2.

Cumulative counts modulo 3^r: 1,8,24,92 (j=1) or 93 (j>=2) for r=6,7,8,9. Counts are of residues, not numbers of paths. Among multiples of 3 the covered fraction at r=9 is 92/6561 or 93/6561. The initial climb condition N=-1 mod 2^(j+1) is still required.

For the extra class 3690 mod 19683 the suffix from x_2 is (5,2,1,1,1,1,1,1,1,1,1), and y=(16384N-10467)/19683.

## Independent computation

A complete bounded inverse search and the congruence method were compared on odd multiples of 3 from 15 to 29997, at each initial exponent-one checkpoint up to j=6, for r=5..9. 24600 comparisons; 195 positive outcomes; no disagreement. The script src/climb_excess_classes.py reproduces the enumeration and independent checks. The finite search uses R_a(z)+1 >= (2/3)(z+1) to bound every intermediate state of a path reaching y<N within the depth limit, so exponents are not truncated arbitrarily.

## Remaining obstacle

The excess budget grows with r; the short-suffix stabilization proof is specific to the range through 9. Neither this classification nor the prior reverse horizon obstruction excludes all minimal counterexamples. Related working manuscript: https://rstation.ai/problems/collatz/papers/1 (not independently refereed here). No independent formalization or complete novelty search.
