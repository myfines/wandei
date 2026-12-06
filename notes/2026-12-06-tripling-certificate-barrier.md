# Global synthesis V: tripling certificates and their time barrier

Status: conditional global criterion plus elementary unconditional finite-clock lower bound, not a proof of Collatz or a novelty claim.

Let T(n)=n/2 for even n and (3n+1)/2 for odd n. Write R(n) for eventual arrival at 1. The ordinary graph edges preserve R in both directions. The directed implication R(q) => R(3q) is a possible additional edge.

## 1. Literature interfaces

- Mazur, Positive Lower Density of Collatz Predecessors (2026), https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/.
- Lean Assurance Lab, Directed separation and the size of positive witnesses for signed Collatz branches, 25 Nov 2026, https://rstation.ai/problems/collatz/papers/225/v1.
- Lean Assurance Lab, A decidable sparse set of sufficient tripling implications for the Collatz map, 25 Nov 2026, https://rstation.ai/problems/collatz/papers/227/v1.

The latter papers are recent research manuscripts. Their global directed separation estimates and external formal proofs have not been independently audited here. Paper 227 derives a decidable subpower sufficient family of directed tripling implications, robust to finite deletion, conditional on the relevant inputs. Paper 225 gives a comparison-dependent finite B such that a nonconstant invariant binary coloring yields a directed failure count N(X) with limsup N(X)(log X)^B/X=infinity, for each of two orientations, on a prescribed binary class when the affine branches are distinct.

For q=128u+1 one has T^7(q)=81u+2 and T^7(3q)=81u+1. The identity follows by replay of the low parts 1 and 3 and their respective four and three odd departures. The compared affine functions differ. Thus on this fixed progression, assuming the separation theorem, either the basin of 1 is all positive integers or its directed tripling failures have the above lower bound for some B. In particular any fixed power saving O(X^(1-epsilon)) on this progression would prove Collatz. No numerical value for B is assumed.

## 2. Computable certificate sufficient condition

For an integer clock h=h(X), let U(X,h) count q<=X, q=1 mod128, whose two finite lists T^i(q), T^j(3q), 0<=i,j<=h have empty intersection. Any intersection proves R(q)=R(3q), without knowing whether the shared continuation converges. Hence the actual directed failure count on this progression is <=U(X,h). A proved bound U(X,h(X))=O(X^(1-epsilon)) for some fixed epsilon>0, for all sufficiently large X, would prove Collatz using section 1. A bound O(X/(log X)^A) for every fixed A also suffices. A mere sequence of favorable cutoffs does not contradict the limsup lower bound.

One can also remove a case from U whenever its triple is certified to reach an independently verified convergent interval. This remains a computable certificate, not an assumption of convergence of the larger starts. No such asymptotic upper bound has been established here.

## 3. Unconditional obstruction for short clocks

For any integer h>=0 put m=max(7,h). Restrict to q=1+2^m u, u>=1, q<=X. For all i,j<=h the first i and j parity words agree respectively with those starting at 1 and 3, because the inputs agree modulo 2^m. Therefore for suitable integer odd counts a_i,b_j,

 T^i(q)=T^i(1)+3^a_i 2^(m-i) u,
 T^j(3q)=T^j(3)+3^(b_j+1) 2^(m-j) u.

If i!=j, the two slopes have unequal 2-adic valuations m-i and m-j, so equality has at most one solution u. If i=j, the constants differ: the shortcut orbits of 1 and 3 never coincide at equal times (check the first five steps; thereafter the two 1,2 cycles have opposite phases). Again equality has at most one solution u, even when slopes happen to agree. Union over all (h+1)^2 pairs of indices. Consequently,

 U(X,h) >= max(0, floor((X-1)/2^m) - (h+1)^2).

This proof is unconditional and includes meetings at different times, not just synchronized ones. In particular if h=o(log X), then U(X,h)>=X^(1-o(1)); no fixed power saving is possible for a sublogarithmic clock using this certificate. If h=O(log log X), the lower bound is at least X/(log X)^C for some finite C, so a saving faster than every log power is impossible as well. Adding a fixed verified interval [1,M] to the certificate removes at most M further members of this subprogression: T^i(3q)>=3q/2^i, so reaching that interval requires 3q<=M2^h.

These are limitations of finite-clock certificates, NOT lower bounds on actual nonconvergence or actual directed failures. The same finite-clock argument does not prevent a bound with a sufficiently large logarithmic or superlogarithmic clock.

## 4. Exact experiment, positive and negative controls

Executed locally on q=128u+1, 1<=u<=2^k, with the signed shortcut map (3n+sign)/2 on odds. Count pairs with no common state in their first h steps (including the start). No use of a verified interval. The table contains exact unresolved pair counts:

 sign k  h16   h32   h64   h128  h256
  +   10   684   596   407    43     0
  +   12  2736  2372  1804   280     0
  +   14 10944  9540  7975  1899     4
  +   16 43776 38098 33177 10848    31
  -   10   504   431   358   277   267
  -   12  2016  1754  1555  1218  1125
  -   14  8064  7086  6334  4962  4435
  -   16 32256 28384 25492 19889 17050

These finite experiments do not estimate an asymptotic exponent; the negative map is a control, and a pair can remain unresolved despite eventually merging.

Reproduction (Python 3):
```python
from collections import Counter
H=[16,32,64,128,256]
for sign in [1,-1]:
    for k in [10,12,14,16]:
        hits=Counter()
        n=2**k
        for u in range(1,n+1):
            q=128*u+1
            a,b=q,3*q
            A={a}; B={b}; tau=None
            for t in range(1,257):
                a=a//2 if not a&1 else (3*a+sign)//2
                b=b//2 if not b&1 else (3*b+sign)//2
                if a==b or a in B or b in A:
                    tau=t;break
                A.add(a); B.add(b)
            if tau is not None:
                for h in H:
                    if tau<=h:hits[h]+=1
        print(sign,k,[n-hits[h] for h in H])
```

## 5. Decision and limits

The target is a global estimate on unbalanced/unequal-clock merger certificates for one explicit progression, not more residue classification. Existing balanced-coalescence estimates with a square-root logarithmic loss do not give a power saving. One must exploit positive-map-specific information when the ordinary coalescence phase ends. The positive-density results for fast arrival at 1 (Axiom Math, https://axiommath.ai/research/collatz-the-long-way-home/) are global, not the needed tail estimate for these pairs.

The elementary lower bound above was derived here; novelty not checked, formal verification not performed. The external directed separation result is a conditional input. The experiment and lower bound do not establish the upper estimate or a proof of the conjecture.
