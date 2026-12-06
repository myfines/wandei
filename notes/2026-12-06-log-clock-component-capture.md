# Logarithmic clocks capture eventual component relations

Status: conditional deduction using the published public statements of two 2026 formalized results, plus an exact finite experiment. Not a proof of Collatz, and no novelty claim.

Sources:
- Lech Mazur, Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time, v2, July 21 2026, https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/ . The public evidence page states: for every threshold f(n) tending to infinity, a natural-density-one set of positive starts visits below f(n) within 436 ln n raw Collatz steps. This is input (A). The Lean replay has not been independently performed here.
- Mazur, Positive Lower Density of Collatz Predecessors, https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ . Input (P): every fixed target prime to 3 has a predecessor set of positive lower natural density. This is also a reported formalized theorem, not independently replayed here.
- Inselmann, An approximation of the Collatz map and a lower bound for the average total stopping time, https://arxiv.org/abs/2402.03276 . The typical shortcut height envelope reaches n^epsilon at clock approximately (2/ln(4/3)) ln n. This is context, not an input to the following argument.

## 1. An exact finite-component observation

Use the raw Collatz map F. Say x~y if their forward trajectories share some state, allowing different clocks. For each integer B>=1, define
 D(B)=max over x,y<=B with x~y of min{max(i,j): F^i(x)=F^j(y)}.
The maximum is finite, since it is over finitely many pairs, and each included pair has a finite merger witness by definition. D is nondecreasing. It need not be effectively computable: identifying every equivalent pair in a finite set may be undecidable by the currently available procedures. No assumption of Collatz is used in its existence. Pairs with y=1 cover first arrivals to 1.

Choose any nondecreasing integer function f(n)->infinity so slowly that D(f(n))<=sqrt(ln n) for all sufficiently large n. For example, for n>=3 take the largest B<=max(1,floor(ln n)) satisfying D(B)<=sqrt(ln n), with B=1 always available. For every fixed B the cap and inequality eventually hold, so f tends to infinity.

## 2. Component capture at a fixed logarithmic clock

Assume (A). Call n good if it visits <=f(n) in <=436 ln n raw steps. The good set has natural density one. For independent uniform starts x,y in [1,X], the probability that either is not good is o(1). The same is true for a dyadic shell [X,2X).

If x~y and both are good, their landing states a,b are also equivalent. Since a,b<=f(X) (or f(2X) in a shell), by definition of D they meet in at most D(f(X)) additional steps per orbit. Therefore for every fixed c>436, all such pairs meet within floor(c ln X) raw steps per orbit for large X (for shells replace ln X by ln(2X) in the upper estimate, which changes only O(1)).

Write C_X(h) for the probability of meeting within h steps per orbit and C_X(infinity) for the probability of eventual merger. Then
 0 <= C_X(infinity)-C_X(floor(c ln X)) <= 2 Pr(not good) = o(1).
This holds whether or not the conjecture is true. More generally the entire eventual equivalence partition of any fixed r independent samples is recovered at this clock with probability 1-o(1): the same argument succeeds whenever all r are good.

Also, comparing a good convergent n to 1, the first hitting time of 1 is <=436 ln X+D(f(X)). Thus the fraction reaching 1 within this clock differs from the full convergent fraction by o(1). These arguments provide no effective rate: f and D need not be computable.

The corresponding statements hold for shortcut iterations at the same generous clock c>436. A raw orbit's only omitted states under shortcut iteration are even states immediately after an odd step; if a shared raw state is omitted in either orbit, the following halving produces a shared state visited by both shortcut orbits. One extra raw step suffices. The number of shortcut steps is no greater than the raw count.

## 3. Consequence for the previous independent-merger objective

For uniform starts, let p_i(X) be the fraction in component i. Independence gives the exact identity C_X(infinity)=sum_i p_i(X)^2. There is no need to assume existence of component density limits. Under (A), for every c>436,
 C_X(floor(c ln X))=sum_i p_i(X)^2+o(1).

Under (P), if a counterexample exists then both the component of 1 and at least one other component have fractions bounded below by positive constants for all sufficiently large X. Indeed every component contains a forward state prime to 3, and all its predecessors are in that component. For [1,X] this implies a positive uniform lower bound on the eventual merger deficit 1-C_X(infinity). Thus, conditional on (A) and (P), Collatz is equivalent to C_X(floor(c ln X))->1 for any fixed c>436. The forward implication now follows from the almost-bounded theorem; the reverse follows from positive predecessor density. In particular our long-clock objective is not stronger than the original conjecture under these inputs, but increasing c beyond this range cannot remove a persistent component deficit.

For any finite clock h and g, even without (A), define F_X(t)=Pr(first arrival at 1 <=t) for the shortcut map. Then
 F_X(h)^2 <= C_X(h) <= 1-2 F_X(g)(1-F_X(g+h+1)).
Indeed both arrivals by h certify merger; if one input reaches 1 by g and the other has not by g+h+1, they cannot meet by h, since from a meeting state on the first trajectory the remaining time to 1 is at most g+1 (after arrival at 1 it lies in the 1,2 cycle). The two ordered events are disjoint. The same statement holds for the minus shortcut map, where 1 is fixed. A positive-density logarithmic-time convergence theorem therefore implies that near-certain finite merger would give density-one logarithmic-time convergence after extending the clock by a constant factor. This is a diagnostic, not a proof of the required merger limit.

## 4. Exact finite experiment actually executed

Python arbitrary-precision integers; random.Random(20261206), 2000 independently sampled pairs per sign and k, uniform on [2^k,2^(k+1)), k=24,40,64,96,128. Both trajectories iterated through 16k+1 shortcut steps. Each row below is sign,k, fraction reaching 1 by 8k (4000 starts), fraction of pairs meeting by 8k (2000 pairs), fraction reaching 1 by 16k+1:
 + 24  .95400 .9530 1.00000
 + 40  .98200 .9780 1.00000
 + 64  .99450 .9925 1.00000
 + 96  .99900 .9990 1.00000
 +128  .99950 .9995 1.00000
 - 24  .32525 .3320 .32925
 - 40  .31975 .3235 .32250
 - 64  .32300 .3390 .32400
 - 96  .34350 .3500 .34350
 -128  .32475 .3280 .32525
All pointwise implications used in the finite-clock inequality were checked for clocks 5k and 8k, with g=8k. No failure of these assertions. This is a finite pseudorandom sample, not a confidence guarantee about eventual convergence, much less an asymptotic proof. The tested clock 8k is about 11.54 ln n, much smaller than the 436 constant in the cited theorem.

Reproduction:
    import random
    rng=random.Random(20261206)
    for sign in (1,-1):
      for k in (24,40,64,96,128):
        N=2000; H=[5*k,8*k]; g=8*k; maxh=g+max(H)+1
        f={t:0 for t in sorted(set(H+[g+h+1 for h in H]))}; c=[0,0]
        for _ in range(N):
          seq=[]; first=[]
          for n in (rng.randrange(1<<k,1<<(k+1)),rng.randrange(1<<k,1<<(k+1))):
            tr=[n]; hit=maxh+1
            for j in range(1,maxh+1):
              n=(3*n+sign)//2 if n&1 else n//2; tr.append(n)
              if n==1 and hit>maxh: hit=j
            seq.append(tr); first.append(hit)
          for t in f: f[t]+=sum(a<=t for a in first)
          for i,h in enumerate(H):
            met=not set(seq[0][:h+1]).isdisjoint(seq[1][:h+1]); c[i]+=met
            assert not (max(first)<=h and not met)
            for a,b in (first,first[::-1]):
              if a<=g and b>g+h+1: assert not met
        print(sign,k,f[8*k]/(2*N),c[1]/N,f[maxh]/(2*N))

## 5. What remains

The theorem above does not control sum_i p_i(X)^2 from below by 1-o(1). It shows why proving a better time scale or more efficient matching is not the remaining mathematical obstacle: the obstacle is the actual distribution of distinct components. The finite D(B) argument is non-effective, so it gives neither a finite certified cutoff nor an explicit error usable for a proof. No independent Lean replay or comprehensive novelty audit was performed. The next substantive target must bound the component-mass deficit itself, or produce an effective bound small enough to contradict a suitable uniform lower bound for hypothetical bad components; the latter uniform comparison is not available here.
