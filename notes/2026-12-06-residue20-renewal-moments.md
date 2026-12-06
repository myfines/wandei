# Mod-27 return renewal: exact moments and finite-integer power-saving descent

Partial theorem, not a proof of Collatz; no novelty claim. Following residue20-return-height.md. Uses the shortcut map T(n)=n/2 on even n and (3n+1)/2 on odd n. References: Monks et al., Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, https://arxiv.org/abs/1204.3904 ; Tao, Almost all orbits of the Collatz map attain almost bounded values, https://arxiv.org/abs/1909.03562 . The fair parity law is exact for finite uniform parity cylinders, not an independence assertion for a fixed positive integer orbit.

## 1. Exact random return model

On the 18 units modulo 27, start at residue 20 and at each step choose b=0 or 1 independently with probability 1/2. The next residue is r -> 14*r mod27 for b=0 and r -> 14*(3*r+1) mod27 for b=1. Let tau be the first positive return to 20, o its odd count, and A=3^o/2^tau. Under either fair bits or biased bits with P(b=1)=3/4 the return is almost surely finite with exponentially decreasing time tail: a block of 18 zeros visits every unit residue, since 2 generates the units modulo 27. Independence supplies a geometric bound over successive blocks.

The exact fair-bit mean return time computed via the 17-state rational linear system is 262143/34528. Wald's identity gives E log A = E tau * ((log 3)/2-log 2) = -1.0920679089..., and geometric mean exp(E log A)=0.3355219469....

Each return word of length k with o odd symbols has fair probability 2^-k. Multiplication by its slope A changes this weight to (3/4)^o (1/4)^(k-o), exactly its probability under the biased bits. Since the set of first-return words has total biased probability one, E A=1 exactly. The strong Markov property for the independent parity sequence implies successive pairs (tau,A) of excursions are iid in this model. The product of slopes across r excursions is consequently a nonnegative mean-one martingale, with almost-sure exponential decay by the strong law. Strict concavity implies E A^alpha<1 for 0<alpha<1, because A is not constant.

None of these assertions implies the actual parity sequence of a given positive integer is typical.

## 2. Certified moment bounds

For weights w0,w1, let f(r) for r!=20 solve f(r)=sum_b w_b f(next(r,b)), setting f(20)=1. If the solution is positive, summing only paths that have hit by a finite horizon, or induction on horizon, bounds the sum of all first-hit word weights by f(r). The analogous positive-return weight bound from 20 is F=sum_b w_b f(next(20,b)).

For A^(1/2), the exact step weights are sqrt(1/2)/2 and sqrt(3/2)/2, bounded above by 354/1000 and 613/1000 respectively. The exact rational system for these upper weights has positive solution and
 F=48038756539842648623854451339927501774778008203/59848964702536339604692646292632812500000000000
 <81/100.
For t=21/20 and E t^tau use weights t/2,t/2. The positive solution gives
 F=11078889729947734421314853181/7462108369147334248448000000 <3/2.
These inequalities are certified by rational arithmetic; no floating point eigenvalue bound is needed.

## 3. Transfer to positive integers

Let X tend to infinity; choose m=floor((9/10)log_2 X), r=floor(m/13). In the fair parity model let tau_i,A_i denote successive excursions. Markov's inequality and independence give
 P(sum tau_i>m) <= (3/2)^r/(21/20)^m
 P(product A_i >=1/2) <= sqrt(2)*(81/100)^r.
The union of these two events is decidable from the first m bits: if r returns have not occurred by then it is automatically in the first event; otherwise calculate their slope product. Every length-m parity word corresponds to exactly one residue class modulo 2^m (standard affine parity coding), and imposing n=20 mod27 gives one class modulo 27*2^m by CRT. Therefore the number of starts X<=n<2X, n=20 mod27, with this event is at most O(X*P(event)+2^m). This is finite-period counting, not an infinite random orbit assumption.

For any actual start X<=n<2X, its first m shortcut iterates stay >=X/2^m>=X^(1/10), because every step is at least half the previous state. Every odd step equals (3/2)x*(1+1/(3x)), every even step equals x/2. Thus the ratio of the actual height at a completed excursion endpoint to n differs from the cumulative slope by a multiplicative factor at most exp(m/(3X^(1/10)))<2 for sufficiently large X. If r returns occur within m steps and none of their endpoints is below n, their product of slopes is >1/2. Hence every start with no smaller S-return within m steps belongs to the above finite-bit event. (Hitting 1 or 2 before such a return is also a successful convergence certificate; for sufficiently large X neither is possible within this m anyway.)

Both probability terms are O(X^(-1/50)). Exact checks sufficient for the exponents are
 (81/100)^45*2^13<1,
 ((3/2)/(21/20)^13)^45*2^13<1.
Floors only affect absolute factors. Also 2^m<=X^.9. Therefore
 # {X<=n<2X, n=20 mod27: no smaller S-return in first floor(.9 log_2 X) steps}
 = O(X^(49/50)).
This is a deterministic counting theorem about integer starts, proved through finite parity words. It does not bound the number of nonconverging integers: they can have smaller returns within the same bad component. Such density-one stopping-time statements are related to classical stopping-time theory. No claim of improvement over the best known general results.

## 4. Reproducible exact checks

Executed the following core rational calculations locally with SymPy and Fraction. The mean and both positive moment systems were evaluated; the two rational exponent inequalities were checked. No large orbit experiment was conducted in this round.
```python
import sympy as s
from fractions import Fraction as F
R=[r for r in range(27) if r%3 and r!=20]
ix={r:i for i,r in enumerate(R)}
def nxt(r,b):
    return 14*(3*r+1 if b else r)%27
def system(w):
    Q=s.zeros(17); v=s.zeros(17,1)
    for r in R:
        for b in (0,1):
            z=nxt(r,b)
            if z==20: v[ix[r]]+=w[b]
            else: Q[ix[r],ix[z]]+=w[b]
    return Q,v
Q,_=system([s.Rational(1,2)]*2)
l=(s.eye(17)-Q).inv()*s.ones(17,1)
assert 1+sum(l[ix[nxt(20,b)]]/2 for b in (0,1))==s.Rational(262143,34528)
for weights,cap in [([s.Rational(354,1000),s.Rational(613,1000)],s.Rational(81,100)),([s.Rational(21,40)]*2,s.Rational(3,2))]:
    Q,v=system(weights)
    f=(s.eye(17)-Q).inv()*v
    assert min(f)>0
    assert sum(weights[b]*f[ix[nxt(20,b)]] for b in (0,1))<cap
for q in [F(81,100),F(3,2)/F(21,20)**13]:
    assert q**45*2**13<1
```

## 5. Remaining global gap

A least element of any hypothetical nonconvergent component restricted to S cannot have a smaller S-return, so all such minima lie in the exceptional set counted above. This says nothing about the existence of even one such minimum. It is invalid to combine positive density of predecessor sets directly with this bound: a nonconvergent predecessor may descend within its component and need not belong to the exceptional set. The next useful task is a transport or arithmetic amplification mechanism which forces enough exceptional *minima or non-descending starts*, rather than simply enough nonconvergent starts. Alternatively one could directly rule out a positive integer having an exceptional infinite parity sequence; Haar-nullness is insufficient because all positive integers form a Haar-null set. No comprehensive novelty search, independent formal verification, or final global proof.
