# Coarse-block merger: exact clock obstruction and optimal finite coupling

Partial results and finite experiments, not a proof of Collatz. Follows coarse-coupling-criterion.md.

## 1. A deterministic time barrier

For the shortcut T, let F_j(a)=# {n>=1:T^j(n)=a}, M_j=max_a F_j(a). Inverse children are 2a, and additionally (2a-1)/3 precisely if a=2 mod3. Hence
 F_0(a)=1,
 F_(j+1)(a)=F_j(2a)+1_(a=2 mod3) F_j((2a-1)/3).
By induction F_j is periodic modulo 3^j on positive integers (evaluate its values at positive representatives; residue 0 is not a zero starting integer). Also M_(i+j)<=M_i M_j by decomposing inverse paths at depth i.

Computed exact maxima for j=1..13:
 2,3,5,7,10,14,20,26,36,48,64,84,112.
Thus for lambda=112^(1/13)>1, M_j<=C lambda^j with a fixed C. The exact recurrence gives a reproducible certificate, not a heuristic branching factor. Extremal inverse-tree counts were already studied by Applegate and Lagarias, The Distribution of 3x+1 Trees (1995), https://doi.org/10.1080/10586458.1995.10504321 ; no novelty claim for these counts.

Let X=2^k, H|X, and choose two of the disjoint H-element blocks partitioning [X,2X) independently uniformly, allowing any representative in each. For a fixed first representative n, there are at most (h+1) sum_{j=0}^h M_j possible positive starts m whose first h steps meet its first h steps: union over the h+1 target states and all j. Consequently the number of ordered block pairs admitting even one such meeting is at most X*(h+1) sum M_j. Divide by (X/H)^2:
 P(existence of a finite-clock meeting) <= min(1,C' H^2(h+1)lambda^h/X).
This upper bound also holds for every coupling of uniform block members with independent block choices. If H=X^o(1) and h<=(13/log_2(112)-epsilon)log_2 X, it tends to zero. The coefficient is approximately 1.909699. The result applies to any-time meetings with both clocks bounded, not just equal-time parity-balanced meetings. It does not exclude a successful coupling at a longer clock. It is an obstruction independent of the positive-density preprint assumptions.

Exact count reproduction (Python with NumPy):
    import numpy as np
    f=np.ones(1,dtype=np.int32)
    for h in range(1,14):
        m=3**(h-1); a=np.arange(3*m,dtype=np.int64)
        g=f[2*a%m]
        b=a[2::3]
        g[2::3]+=f[((2*b-1)//3)%m]
        f=g
        print(h,int(f.max()))

## 2. Uniform-marginal optimal finite coupling

For two particular H-element blocks, draw a bipartite graph on their members, joining n,m if their first h iterates (including starts) share a state. Let L be the maximum cardinality matching. The best possible probability of a certified finite meeting, over ALL couplings with both marginals uniform on their respective blocks, is exactly L/H.

Proof: a coupling matrix multiplied by H is doubly stochastic. By the Birkhoff-von Neumann theorem, the maximum of the linear objective (mass on edges) is attained by a permutation matrix. Any permutation uses at most L graph edges; conversely a maximum matching extends to a bijection by arbitrary assignment of unmatched vertices, yielding exactly L edges. This reduces the actual finite uniform-marginal coupling objective to an exact graph algorithm. Merely finding one pair of merging starts is a different and much weaker property.

## 3. Experiments actually executed

Experiment A: 1500 independent uniformly sampled ordered block pairs at each (sign,k,H), k=12,16,20,24, H=1,4,16,64, on [2^k,2^(k+1)), using mt19937_64 seed 20261206 and independent block draws. Total 48000 pairs across both signed maps. For k=24,H=64, counts admitting ANY meeting within clocks k,2k,3k,5k,8k:
 plus: 2,236,1286,1499,1500
 minus: 5,234,1139,1498,1500.
This existence-only test is not a certification of uniform-marginal coupling. Both maps have very high finite existence rates at H=64.

Experiment B: exact maximum matching, H=64, 500 independent block pairs per sign,k,clock, k=16,20,24 and clock=3k,5k,8k; RNG seed 20261206+k, reset for each setting so comparisons at a given k use the same block pairs. Total 9000 pairs. Each line lists sign,k,clock/k,number with at least one edge,total matched members (maximum 32000),number of perfect matchings.
 + 16 3 499 12616 1
 + 16 5 500 25138 2
 + 16 8 500 31562 339
 + 20 3 483 7767 0
 + 20 5 500 23071 1
 + 20 8 500 31366 320
 + 24 3 428 5442 0
 + 24 5 500 21877 3
 + 24 8 500 31420 337
 - 16 3 497 9492 1
 - 16 5 500 19161 1
 - 16 8 500 22049 1
 - 20 3 458 6001 0
 - 20 5 500 16753 0
 - 20 8 500 20279 0
 - 24 3 415 4198 0
 - 24 5 498 15358 0
 - 24 8 500 19390 0
Reproduce experiment B with g++ -O3 -std=c++17 src/coarse_block_matching.cpp -o matching && ./matching. The checked program includes an unsigned integer overflow assertion, and was rerun successfully. Meeting edges allow different clocks on the two paths. Matching uses augmenting paths, not greedy matching. These are finite, pseudorandom-sample observations, not asymptotic estimates.

At k=24, clock 5k=120, the optimal conditional uniform-marginal match rate is 21877/32000=68.37% for plus, despite 500/500 pairs admitting some meeting. At clock 8k=192 it is 31420/32000=98.19% for plus, versus 19390/32000=60.59% for minus, despite 500/500 admitting some meeting in both maps. The known nontrivial cycles of the minus map make it a useful control. A perfect matching is not necessary for a high average match rate.

## 4. What remains

The prior coarse-block sufficient criterion requires average optimal matching rate ->1 for H=X^o(1), under the reported uniform displacement coalescence estimate and positive predecessor density. The new bound rules out a range of short clocks; the experiment establishes the difference between existence and correct marginal constraints. It does NOT establish such a limit at 8log_2 X, or at any other clock. Related sources: Petojevic-Tamura arXiv:2611.39424; Mazur positive predecessor density (public Lean verification record https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ ); Tao arXiv:1909.03562. No independent Lean replay, comprehensive novelty check, or global proof. In particular the existence-only empirical success of the minus map shows why one must not extrapolate these finite tests to a proof. The open mathematical target is an actual estimate for uniform-marginal mixing at a long clock, using plus-specific arithmetic.
