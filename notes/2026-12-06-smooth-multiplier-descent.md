# Smooth-multiplier descent: combining the semigroup proof with cyclotomic factorization

Partial result, not a proof of Collatz; no novelty claim. The goal is to lift a concrete ingredient of Applegate–Lagarias (2006) to an explicit criterion concerning actual convergence labels, not to confuse semigroup membership with convergence.

Source: D. Applegate and J. C. Lagarias, The 3x+1 Semigroup, J. Number Theory 117 (2006), https://arxiv.org/abs/math/0411140 , Section 2, Lemmas 2.1–2.3. The proof of Lemma 2.1 gives finite paths consisting only of ordinary shortcut T steps and multiplication by H={5,7,11,13,23,29,43}, reducing each n>1 with v2(n+1)<12 by a factor <=76/79. We use this explicit path assertion, not the weaker conclusion that a rational ratio belongs to the wild semigroup. The published finite table has not been independently replayed in this round.

## 1. Old path, new constraint

Write T(n)=n/2 on even inputs and (3n+1)/2 on odd inputs. For any odd j>=1 and n with 2^j|n+1, let m_j=(2^j+1)/3. Then
   T^j(m_j n)=n+(n+1)/2^j = z,
   v2(z+1)=v2(n+1)-j.
The first step is odd and the next j-1 are divisions by two, as follows directly from 3m_j n+1=2^j n+n+1. When j is coprime to 6, m_j is coprime to 6 as well. This is the identity of Applegate–Lagarias Lemma 2.2.

Their Lemma 2.3 gives an explicit descent for h=v2(n+1)>=12: choose j' in [h-10,h-5] with j'=1 mod6, use m_j', then the finite path from Lemma 2.1. The final state is <=1235/1264 n. In particular for h bounded by a fixed B, the list of multipliers used is bounded in terms of B alone. For n>1 with h<12 the factor 76/79 is even smaller. All these multipliers are odd and prime to 3.

## 2. Theorem: arbitrary subpower prime bound

For each epsilon>0, there exists C_epsilon such that every positive n>1 has a finite modified path to an integer less than n, using only ordinary T steps and multiplications by primes p with
   5<=p<=C_epsilon n^epsilon.
Every multiplier here is expanded into its prime factors. Equivalently, the largest prime required by such paths is n^{o(1)} in the sense that for each epsilon>0 the bound n^epsilon holds for all sufficiently large n (apply the theorem with epsilon/2). This is a statement about modified paths, not ordinary Collatz trajectories.

Proof. Fix an odd squarefree D made up of primes >=5, and put alpha=phi(D)/D. Euler's divergent prime reciprocal sum implies that D can be chosen so alpha<epsilon. If h=v2(n+1)<4D+7, simply use the old bounded-h procedure above. The multipliers are bounded by a constant depending only on D.

Otherwise choose j<=h the largest positive multiple D*k with k coprime to 6. Successive such j differ by at most 4D, so h-j<4D and j>=7. Because D is prime to 6, j is prime to 6. Multiplication by m_j followed by j ordinary steps reaches
   z=n+(n+1)/2^j <= (130/128)n,
   v2(z+1)=h-j<4D.
Apply the old bounded-h procedure to z. The resulting integer y satisfies
   y <= (1235/1264)*(130/128)*n < n.

It remains to bound prime factors of the potentially enormous first multiplier. Set X=2^k, so
   3m_j=X^D+1=product_{d|D} Phi_{2d}(X).
For each divisor d of the odd D, deg Phi_{2d}=phi(d)<=phi(D). From the roots-of-unity factorization,
   |Phi_{2d}(X)| <= (X+1)^phi(d) <= 2^phi(D) X^phi(D).
Since X^D=2^j<=n+1, every prime p dividing m_j satisfies
   p <= 2^phi(D) (n+1)^alpha.
All later multipliers come from the bounded-h procedure with h<4D+7. For example C_D=2^(4D+8) is a coarse bound dominating these later multipliers and the factor 2^phi(D)(1+1/n)^alpha. Hence every prime used is <=C_D n^alpha <=C_D n^epsilon. All are >=5. QED.

The result does not assert the modified steps commute with T. The prime bound is asymptotic and constants obtained in this proof can be enormous; it is not a practical algorithmic speedup.

## 3. Global consequences for true orbit labels

Let R(n) mean eventual arrival at 1. Ordinary T steps preserve R in both directions. Suppose N is the least nonconvergent integer. The above modified path begins at N (bad) and ends below N (good). At the first bad-to-good transition, an ordinary step is impossible. Thus there exist a prime p and a bad base x with R(px) true. Dividing x by its maximal power of 2 preserves both labels. Hence for every epsilon>0 there is such a failed reverse multiplication implication with odd x>=N and
   5<=p<=C_epsilon N^epsilon.

In particular it is sufficient to prove R(px)=>R(x) for all odd positive x and all primes p>=5. This reverse multiplication criterion differs from the earlier forward tripling criterion. One can further restrict the primes to H union {p>=5: ord_p(2)=2d, gcd(d,6)=1}: if p divides m_j for gcd(j,6)=1, ord_p(2)|2j but does not divide j, so it has exactly that form. The remaining multipliers are from H. Necessity of each such global criterion follows trivially from Collatz.

A more quantitative sufficient interface: suppose for some absolute K>0,A>=0, every failed reverse multiplication implication in this prime family at odd base x satisfies
   x <= K p^A.
Pick D as above with alpha A<1. Then any least counterexample N satisfies
   N <= x <= K C_D^A N^(alpha A)
and consequently
   N <= (K C_D^A)^(1/(1-alpha A)).
An effective such bound together with independent verification of convergence through the resulting cutoff would prove Collatz. A polynomial bound has not been obtained here, and the cutoff could be enormous. No assertion that this reduces the intrinsic difficulty of the conjecture is made.

## 4. Reproducible checks and limitations

This round actually ran an integer-arithmetic check of the central multiplier identity for every odd n from 3 through 199999 and every odd j in [1,v2(n+1)]. All assertions passed. The following is the exact core loop:

```python
for n in range(3, 200000, 2):
    h = ((n+1) & -(n+1)).bit_length()-1
    for j in range(1,h+1,2):
        m=(2**j+1)//3
        x=m*n
        for _ in range(j):
            x=(3*x+1)//2 if x%2 else x//2
        assert x==n+(n+1)//2**j
```

Also verified the descent constant inequality exactly with Fraction. These checks are not tests of the unproved reverse multiplication implications. The cyclotomic argument is an elementary deduction using published modified path lemmas. No independent replay of the 2006 finite path table, formal proof-assistant verification, or comprehensive novelty search has been performed. The genuine remaining target is a bound on actual reverse multiplication failures, not a more elaborate modified descent.
