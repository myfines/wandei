# Exact same-depth dyadic-source decoder — 2026-12-06

Partial result, not a proof of Collatz or a claim of novelty. All experiments below were executed using exact Python integers.

Let U be the odd-only Syracuse map and R_a(x)=(2^a x-1)/3.

## 1. Local rewrite

For every a>=1,
 R_1(R_(a+2)(x))+1 = 2*(R_2(R_a(x))+1).
Consequently a positive odd source n with forward word (1,a+2) has the smaller positive odd source m=(n-1)/2 with forward word (2,a) and the same terminal state. To check legality, the two affine expressions have the stated relation; m is odd because n=3 mod 4. Integrality of an endpoint of a composition of inverse branches implies integrality of each intermediate inverse by reducing modulo successive powers of 3 and cancelling powers of 2. Integral inverses of positive odd integers are positive odd.

For an initial run of j>=1 unit exponents followed by a>=3, undo the preceding j-1 unit steps in shifted coordinates z+1. This gives a rewrite of the forward word (1^j,a) to (1^(j-1),2,a-2), starting at (n-1)/2, with the same endpoint. Hence a smallest counterexample must have its initial unit run terminated by exponent 2. Initial unit runs are finite since their length is v2(n+1)-1.

## 2. Encoding theorem

For a forward word w=(a_1,...,a_k) of positive exponents, let A=sum a_i and
 C=3^(k-1)+2^a_1*3^(k-2)+...+2^(a_1+...+a_(k-1)).
Then a legal source n reaching x after this word satisfies
 3^k*n=2^A*x-C.
Define D=2^A+C-3^k, so
 3^k*(n+1)=2^A*(x+1)-D.
Equivalently D is the nonnegative shifted inverse correction: process the word backwards, starting with D=0, applying D<-2^a D+(2^a-2)3^i at inverse index i starting from zero.

D=0 iff all exponents equal 1. Otherwise, if t is the length of the initial unit run of w, then
 v2(D)=t+1.
Indeed the last nonunit reverse step gives valuation exactly 1, since its first summand is divisible by 4 and its second has valuation 1. Each following unit reverse step multiplies D by 2.

For fixed k,A,C there is at most one word: subtract 3^(k-1) from C, recover a_1 as the valuation of the positive difference, divide by 2^a_1, and repeat. After k-1 steps the residual C must equal 1 and the remaining total exponent must be positive. This is an exact decoder, not an enumeration.

## 3. Complete normalized-correction collision classification

Consider a fixed legal word w with D>0 and initial unit run t. A word v of the same length k has identical normalized correction if D'/2^A'=D/2^A. Such words, if legal at the same endpoint x, have sources related by
 (m+1)/(n+1)=2^(A'-A).
To find every smaller source in this family set h=A-A'>0. Equality of normalized corrections and v2(D)=t+1 imply h=t-t', where t' is the initial unit run of v. Thus 1<=h<=t.

For each such h, set A'=A-h, D'=D/2^h and C'=D'-2^A'+3^k. Decode (k,A',C') as in section 2. Every successful decoding gives a legal smaller source m=(n+1)/2^h-1: because v2(n+1)=t+1 for a legal word containing a nonunit exponent, m is positive odd, and the exact affine identity gives endpoint integrality. Reduction modulo powers of 3 gives integrality of intermediate inverses. Conversely every same-length normalized-correction collision with a smaller source must occur in this list.

The algorithm tests at most t candidates and uses at most k-1 decoding iterations per candidate. This counts arithmetic operations, not bit complexity. It excludes only this specified family of collisions, not all possible inverse minima. In particular at the first nonunit step with exponent 2, the normalized correction is 1/2; a legal alternative inverse word must start with an even exponent (the terminal state is 1 mod 3). The first correction is then at least 1/2 and every other correction nonnegative, so equality requires first inverse exponent 2 and all subsequent exponents 1. There is no smaller same-depth normalized-correction collision at that checkpoint.

## 4. Computation

Run python src/dyadic_source_decoder.py.

For n=3,7,...,99999 (25000 starts) and forward prefix lengths 1..12:
  valid smaller-source witnesses (counting every prefix and h): 141560
  distinct starting values with a witness: 14009
  starts with initial unit run ending in exponent 2 and a later witness: 1514
Every decoded word was independently checked by direct forward iteration.

A second experiment for n=3,7,...,299999, at most 15 steps, stops as soon as the original orbit drops below n and restricts to initial unit runs ending with exponent 2. First witnessed reductions occurred at depths 12,13,14,15, with respective counts 5,4,4,4 (17 starts total).

Example: n=183295, w=(1^9,2,6,2), A=19,C=659441,D=652288. Two decoded sources are 91647 and 45823. Both reach 185797 after 12 odd steps, although the original path never drops below 183295 within those steps. All three trajectories checked directly. This also holds for the entire source cylinder n=183295 mod 2^20, n>0, since the forward word is fixed by the residue modulo 2^(A+1). Every prefix slope of the original word exceeds one.

## 5. Boundaries

The decoder handles equal normalized corrections, equal odd step counts and dyadic scaling of n+1 with total exponent difference h. It is not a complete search for arbitrary source collisions and does not show that every counterexample has a reducible prefix. The next question is whether nonzero normalized-correction differences can be controlled, or whether a smaller equivalent source is guaranteed for all unit runs ending in 2.

Related exploratory work (not independently refereed here):
https://rstation.ai/problems/collatz/papers/1
https://rstation.ai/problems/collatz/papers/21
No comprehensive novelty search or formal proof assistant verification.
