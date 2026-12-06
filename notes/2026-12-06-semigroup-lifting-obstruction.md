# Semigroup lifting obstruction and directed adjacent transfer

Partial results only, no proof of Collatz and no originality claim.

## 1. Why the 2006 simultaneous induction does not lift directly

Applegate–Lagarias, The 3x+1 Semigroup (2006), https://arxiv.org/abs/math/0411140, section 4, proves the weak and wild semigroup statements by simultaneous induction. A crucial difference from the ordinary Collatz graph is that a product of rational generators can act on an integer even when its factors do not correspond to legal trajectory edges. Their result does not supply ordinary orbit mergers for the wild multipliers.

Write T(n)=n/2 for even n, (3n+1)/2 for odd n. On a fixed parity cylinder,
 T^i(n)=(3^a n+C_i)/2^i,
 where 0<=a<=i and 0<=C_i<=3^i-2^i. The latter follows inductively from C_0=0 and C_(i+1)=C_i for an even step, or 3C_i+2^i for an odd step.

Let p be any positive integer having a prime factor other than 2 or 3. If T^i(n)=T^j(pn), with i,j<=h and H=max(i,j), clearing denominators gives
 (3^a 2^(H-i)-p 3^b 2^(H-j)) n
     = 2^(H-j) C'_j - 2^(H-i) C_i.
The integer coefficient on the left is nonzero by prime factorization. Both terms on the right lie between zero and 3^H-2^H. Thus n<=3^H-2^H<=3^h-2^h. In particular there can be only finitely many such n at every fixed clock.

A stronger counting bound: for each i,j, the pair of parity words is determined by n modulo 2^H. On each such cylinder the equality above has at most one solution. Hence the number of positive starts with any meeting at depths <=h is bounded by
 sum_{m=0}^h (2m+1)2^m <= (2h+1)2^(h+1).
For h=floor((1-epsilon)log_2 X) with fixed 0<epsilon<1, the fraction of n<=X with a meeting is O(log X * X^(-epsilon)), which tends to zero.

This is a limitation of uniform finite-clock merger certificates, not of eventual coalescence or conditional induction. It also generalizes to two positive integer affine starts A*u+B and C*u+D: a merger identity valid on an infinite residue class requires A/C=2^v 3^w for integers v,w, because otherwise slopes never agree. A finite chain of such affine merger identities retains that same multiplicative slope class. This does not prohibit piecewise nonlinear or unbounded-clock proofs.

## 2. Exact enumeration

src/semigroup_multiplier_lift.py computes all hits (without an artificial upper cutoff) by solving the affine equation on each residue class modulo 2^h. For p=5,7,11 and h=1..12 it was run locally; every returned hit was checked by direct iteration, and for h<=8 the results were cross-checked against exhaustive iteration of every n<3^h. Selected exact counts of distinct starts:

h     p=5    p=7    p=11
4       5      2       0
6      12     21       2
8      21     37       6
10     33     62      14
12     57     99      22

Largest hit at h=12: respectively 2304,5120,576. For p=3, equal-slope-and-intercept pairs do occur; the code counts 79 such cylinder/index-pair occurrences at h=8, and 3987 at h=12. These are not counts of distinct starts or densities. This experiment only studies finite clocks.

## 3. A simple constructive replacement for full semigroup lifting

Let R(n) denote eventual arrival at 1. For any positive odd multiplier m=2h+1 and any k>=0,
 T(m(2k+1)) = m(3k+2)-h.
In particular for m=3,
 T(3(2k+1))=9k+5, and 3T(2k+1)=9k+6.
Thus the precise directed adjacent implication
 R(9k+6) => R(9k+5) for every k>=0
is equivalent to Collatz. Necessity is immediate. For sufficiency put g(n)=1 if R(3n) and zero otherwise. On an even step g(T(n))=g(n), while on an odd step the assumed implication gives g(T(n))<=g(n). If R(n), follow the finite path to 1, obtaining g(n)>=g(1)=1 since 3 converges. This proves R(n)=>R(3n) for all n. To finish, strong induction: even n>1 decreases directly. For n=1 mod4, n>1, T^2(n)<n. For odd n=2 mod3, use smaller predecessor (2n-1)/3. For n=3 mod4 and n=0 mod3 use R(n/3)=>R(n). Remaining n=7 mod12: write n=2^a u-1 with u odd and a>=2, v=3^a u-1 even. If v=0 mod4, the smaller (n-1)/2 merges with n (after a-1 odd steps its state w=3^(a-1)u-1 has w=2 mod4 and T^2(w)=v/4=T^2(v)). If v=2 mod4, q=(2n+1)/3<n is an integer; R(q) implies R(2n+1). After a odd steps 2n+1 reaches 2v+1, and T^3(2v+1)=(3v+2)/4=T^2(v), so R(n). This uses only elementary arithmetic.

The adjacent condition may equivalently be restricted to the one orientation of label disagreement; equality is stronger than necessary as a hypothesis. No assertion is made that the implication has been established or that it is easier than the original conjecture. It is a direct interface for the adjacent-pair coalescence literature, rather than requiring every wild multiplier to have uniform trajectory certificates.

## 4. Limitations and decision

The 2006 induction was inspected at pages 13–14. The algebraic slope obstruction does not rule out lifting by nonuniform, longer, conditional or non-affine constructions. The adjacent transfer condition remains open here. Known logarithmic bounds on balanced coalescence do not establish this pointwise condition. No formal verification or comprehensive novelty search performed. Next priority: use the directed adjacent condition together with quantitative branch-separation results, or find a sign-specific bound for the accumulated directed defects. Do not confuse finite-clock merger counts with actual failed convergence implications.
