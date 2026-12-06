# Independent vs optimal coarse-block merger — 2026-12-06

Partial deduction and finite experiment, not a proof of Collatz. Following coarse-block-matching.md.

Input: D. Leen, Exact rates in Collatz synchronization, preprint v1 (2026-10-09), https://doi.org/10.5281/zenodo.23268751, Theorem 2.11, as quoted in Remark 12.14 of Petojevic–Tamura, https://arxiv.org/html/2611.39424v1. The bound is f_m(c)<=B sqrt((1+log(1+|c|))/m) for the proportion of parity cylinders not achieving balanced coalescence by m for a translation c. Balanced means same clock, same odd-step count; hence its event is periodic modulo 2^m. We checked the quotation in the HTML preprint, not independently audited Leen's proof. The result transfers by reflection to the minus map.

## Clock extension lemma (deterministic)

Let A,B be two H-element blocks. Let C_h(A,B) be the probability that independent uniform members of A,B meet at any two clocks <=h, including time zero. Let L_h(A,B) be the best such probability over all couplings of the two uniform block laws (equal to the bipartite maximum matching cardinality divided by H).

Define e_m(A)=Pr(T^m(U)!=T^m(U')) for two independent uniform members of A. Define e_m(B) similarly. Then

 C_h(A,B) <= L_h(A,B) <= C_(h+m)(A,B)+e_m(A)+e_m(B).

Indeed choose an optimal coupling (a,b), then independently resample (a',b') uniformly in the respective blocks, independent also of the optimal pair. Except with probability <=e_m(A)+e_m(B), T^m(a')=T^m(a) and T^m(b')=T^m(b). If T^i(a)=T^j(b) for i,j<=h, advance the common state by d=max(0,m-i,m-j)<=m. Then T^(i+d)(a')=T^(j+d)(b') with both clocks <=h+m. This proves the inequality without any probabilistic assumption on the map. The lower bound holds since the independent coupling is feasible.

## Averaging and the asymptotic implication

Partition either [1,X] or [X,2X) (integer endpoints, X=2^k) into consecutive blocks H=2^ell dividing X. Let C_X(h), L_X(h) be the averages over independent uniform block choices. Then C_X(h) is exactly the meeting probability of two independent uniform starts in the whole interval.

For m<=k, the averaged e_m is bounded by (2/H) times the sum over c=1,...,H-1 of the balanced-coalescence failure proportion among starts in the whole interval, since only pairs within a block need be counted, and unequal final states imply no balanced merger. The interval comprises exactly complete residue blocks of size 2^m. By the above Leen input,

 E e_m <= O(sqrt(log(2+H)/m)).

Consequently C_X(h)<=L_X(h)<=C_X(h+m)+O(sqrt(log(2+H)/m)). If log H=o(log X), choose for example m=ceil(sqrt(k*(1+log(2+H)))) (eventually <=k). Then m=o(k) and the error is o(1). In this sense low-bit optimization cannot give a fundamentally faster asymptotic near-certain finite merger; any successful sequence of optimal block couplings can be replaced by independent starts with an additive o(log X) clock and o(1) loss of probability. This is not an assertion that the two curves at exactly the same clock must be equal, or that they agree for every fixed block pair.

For [1,X], let d_X be the convergent fraction. Independence implies C_X(h)<=1-2d_X(1-d_X), for all h, since differing convergence labels prohibit merger. If the positive predecessor density theorem of Mazur (public Lean record https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) holds, the existence of a counterexample implies both d_X and 1-d_X have positive lower bounds eventually. Thus proving C_X(h(X))->1 (or the corresponding L_X limit) would prove Collatz. No such upper estimate on merger failure has been established. The finite-log-clock condition may be substantially stronger than eventual convergence; it is not asserted to follow from Collatz alone. For the dyadic shell version, exact f(2n)=f(n) and the shift-one estimate imply d_(2X)=d_X+o(1) by comparing even and odd summands; thus the shell convergent fraction differs from d_X by o(1) as well.

## Reproducible actual experiment

Executed src/independent_vs_matching.cpp locally with g++ -O3 -std=c++17. It uses H=64, 200 independent pseudorandom block pairs per setting on [2^k,2^(k+1)), k=16,24,32,40, h=5k or 8k, and m=k/2. RNG resets for the two clocks, so clock comparisons at the same k reuse the sampled pairs. Each of 3200 pair-setting calculations checks the deterministic lemma by exact integers, with 4096 possible member pairs per block pair. All assertions passed, including uint64 overflow checks. No sampling claim about asymptotic density. Below are the observed values at h=8k (columns sign,k, independent at h, optimal at h, independent at h+m):

 + 16 .929700 .984141 .958171
 + 24 .956606 .982344 .973300
 + 32 .964343 .978047 .977988
 + 40 .978873 .986484 .988632
 - 16 .322227 .682656 .325338
 - 24 .328346 .605234 .333207
 - 32 .325245 .552266 .327427
 - 40 .334829 .541562 .336630

At h=5k:
 + 16 .497136 .783125 .592615
 + 24 .519178 .710000 .635673
 + 32 .489412 .652031 .629873
 + 40 .483743 .612812 .663687
 - 16 .252812 .589219 .275043
 - 24 .230712 .477656 .261434
 - 32 .216780 .414453 .254838
 - 40 .201635 .366641 .251005

The local error e_m(A)+e_m(B) averages about 1.77–1.92 in this modest finite range; the deterministic lemma is therefore numerically loose here. The asymptotic Leen bound is the theoretical input, not validated as an effective numerical estimate by this experiment. The apparent improvement of the plus map with k is empirical only. No independent proof-assistant verification or novelty audit. The substantive decision is to avoid expensive optimal matching unless it serves a new arithmetic argument: the unresolved goal remains an independent finite merger bound, not more equivalent formulations.
