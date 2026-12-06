# Coarse-block coupling criterion

Partial conditional deduction, not a proof of Collatz or a novelty claim. This refines the independent coupling criterion in entrance-law-coupling-gap.md, allowing unrestricted dependence in the low binary digits.

Inputs: Petojevic–Tamura, Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps, arXiv:2611.39424v1, Theorem 13.19 (the standard-map bound is attributed to earlier work of Leen); Mazur, Positive Lower Density of Collatz Predecessors, https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ ; Lau/Axiom, https://axiommath.ai/research/collatz-the-long-way-home/. The stated results and public verification records were consulted, not independently replayed. Tao's Proposition 1.11, https://doi.org/10.1017/fmp.2022.8, is a marginal first-passage transport result, not a conditional short-block result.

Let T be the shortcut map and f(n) the indicator of eventual arrival at 1. Use uniform samples on {1,...,X}, with X=2^k. The reported balanced merging bound and parity-cylinder periodicity give
 D_X(h)=(1/X) sum_{n=1}^X |f(n+h)-f(n)|
 <= C sqrt(log(2+h)/log X)+O(X^(-1/2)).
Indeed use m=floor(log_2 X/2) and the period 2^m of balanced merging within m steps. If merging occurs the two labels agree.

Partition {1,...,X} into blocks of H=2^ell consecutive integers, H|X. Write b(n)=floor((n-1)/H), the high-bit prefix of n-1, and g(b) for the majority label of that block (choose either in ties). Put e=Pr(f(N)!=g(b(N))) for uniform N. The minority fraction in a block with mean label p is min(p,1-p)<=2p(1-p), the mismatch probability of two independent uniform members of the same block. Summing unordered pairs by displacement gives
 e <= (2/H) sum_{h=1}^{H-1} D_X(h)
   <= O(sqrt(log(2+H)/log X)+X^(-1/2)).
Thus for ell=o(k), the majority high-prefix label is correct with probability 1-o(1), regardless of existence of any natural density.

Now let (N,M) be any coupling with both marginals uniform on {1,...,X}. Assume only that b(N),b(M) are independent. No independence of the low ell bits is required. Let d=Pr(f(N)=1), a=Pr(g(b(N))=1). Since |a-d|<=e, independence of the block indices yields
 Pr(f(N)!=f(M)) >= 2a(1-a)-2e >= 2d(1-d)-4e.
The probability of no eventual merger is at least the left side. The same conclusion with an additional subtraction of eta holds if the joint block-index law is within TV eta of the product. Under positive lower predecessor density, a counterexample implies for all sufficiently large X that d and 1-d are each bounded below by positive constants. Thus a coupling with independent coarse prefixes (or eta=o(1)) and eventual merger probability 1-o(1), for any ell=o(k), would prove Collatz. This uses no natural density existence.

## A concrete conditional first-passage interface

For any threshold B=B(X)>=1, let P_B(n) be first arrival <=B, or cemetery * on failure. Let mu_i denote its distribution for a uniform input within block i. Sample two blocks independently and couple their conditional landing laws maximally. Given the landing states, sample inputs from the respective conditional distributions. This yields uniform input marginals and exactly independent block indices. If landing states match and are not *, eventual merger is certified. Consequently
 Pr(no eventual merger) <= mean_{i,j} TV(mu_i,mu_j) + Pr(P_B(N)=*).
Hence a bound tending to zero for this sum, for any H=2^ell with ell=o(k) and any threshold B(X), suffices for Collatz under the positive-density input. Conversely if Collatz is true choose B=1, so both terms vanish identically. This equivalence does not make the required conditional mixing automatic, and a growing B can create additional support-overlap difficulties. Tao's unconditional transport does not give this bound. It permits coupling high prefixes as well as low digits.

## Stronger choice freedom at very short scales

If H=o(sqrt(log X)), the fraction of blocks that contain any adjacent label change is at most H*D_X(1)=o(1), since each impure block has at least one internal change. In that regime, even choosing a single arbitrary representative of each of two independent blocks suffices: if almost every pair of blocks contains some pair of eventually merging integers, then almost every pair of pure blocks has the same label. Under positive predecessor density, a counterexample would force a positive fraction of pure block pairs to have opposite labels. This alternative requires no uniform sampling within the blocks, but uses a much smaller H.

## Limitations and decision

These are explicit reductions using the known shift estimate, not demonstrations of independent coarse-prefix mixing or short-block common descendants. In particular neither a large sample of finite mergers nor equal unconditional landing distributions proves the needed conditional statement. The reflected minus-map control applies to the sign-blind ingredients, so any successful estimate must add positive-map-specific arithmetic. No new numerical experiment, independent Lean replay, or complete novelty check was carried out. The next substantive objective is to prove conditional short-block overlap for a useful growing threshold or find a different positive-specific mechanism, not merely optimize the inequalities above.