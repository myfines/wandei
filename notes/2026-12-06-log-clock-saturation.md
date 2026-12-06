# Logarithmic-clock saturation of independent coalescence

Partial conditional deduction and finite experiment; not a proof of Collatz or a novelty claim. Follows independent-matching-equivalence.md.

## 1. Input and clock conversion

Let T be shortcut Collatz, U odd-to-odd Syracuse, and C_X(h) the probability that two independent uniform positive integers <=X have a common state at possibly different clocks <=h under T. C_X(infinity) is the probability of eventual coalescence.

A 2026 preprint, J. Allikvere, Almost all Collatz orbits attain almost bounded values in natural density, v2 (22 July), DOI https://doi.org/10.5281/zenodo.21499244, is reported to give timed fixed-barrier descent; the primary DOI link was inaccessible in this session. The precise version used here is the stated Theorem 7 in https://rstation.ai/problems/collatz/papers/7 (v3, section 4), and its discussion of Allikvere Thm 1.3 and Cor 1.4. For each fixed sufficiently large B, outside an exceptional set of odd starts of upper natural density at most eta(B), where eta(B)->0, first arrival under U to <=B takes at most ln(n/B)/ln(4/3)+o(ln n) odd steps. This is an external preprint input, not independently verified here.

If the landing is y<=B after s odd steps from an odd n>B, the sum A of the odd exponents is the number of shortcut steps. The exact identity is
 A ln 2 = ln(n/y)+s ln 3+sum_{i<s} ln(1+1/(3 U^i(n))).
All inputs before the landing exceed B. Consequently A <= c_B ln n+o(ln n), where
 c_B = [1+(ln 3+ln(1+1/(3B)))/ln(4/3)]/ln 2
 tends to c_*=2/ln(4/3)=6.95211899... as B tends to infinity.
This conversion accounts for the constant terms, rather than simply doubling the odd clock. To transfer to even starts n=2^v m with m odd, first spend v steps and apply the same estimate to m. Since c_*>1/ln2, the resulting clock is <=c ln n for any fixed c>c_* and sufficiently large fixed B, outside an exceptional set of upper density tending to zero with B. For the counting transfer split by v up to a fixed J, use the odd-start bound on m<=X/2^v, and bound the remaining starts by X/2^(J+1). Then let J grow. Finite starting values and the o(ln n) allowance are harmless for the uniform clock c ln X.

Thus for any c0>c_* there is eta'(B)->0 as B grows, such that, for all sufficiently large fixed B,
 limsup_X Pr(no arrival <=B by floor(c0 ln X)) <= eta'(B).
The density constants may depend on B.

## 2. Saturation lemma

For a fixed B, define D(B) as the maximum, over all ordered pairs of positive integers <=B which eventually coalesce, of the least clock needed for both to exhibit a common state. This is finite because the set of pairs is finite, and the diagonal pairs ensure it is nonempty. This existence assertion does not require Collatz, nor is D(B) claimed computable without further information.

Fix c>c0>c_*. Whenever floor(c ln X)>=floor(c0 ln X)+D(B), any two eventually coalescing starts which both reach <=B by floor(c0 ln X) have a common state by floor(c ln X). Indeed their landing states belong to the same coalescence component, and have a meeting within D(B) additional steps.

Hence
 0<=C_X(infinity)-C_X(floor(c ln X))
 <=2 Pr(no arrival <=B by floor(c0 ln X)).
First take X to infinity for fixed B; then B to infinity. Under the input of section 1,
 C_X(infinity)-C_X(floor(c ln X)) ->0
 for every c>c_*. The same argument works for uniform starts on [X,2X), since exceptional counts on [1,2X] also bound shell counts and ln(2X)=ln X+O(1).

In particular no additional joint first-passage mixing theorem is needed to show saturation of the eventual merger probability by a long logarithmic clock. It IS still needed, or some different arithmetic argument is needed, to show that eventual merger probability tends to 1.

If one additionally uses the reported positive predecessor density theorem (https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/), then Collatz is equivalent to C_X(floor(c ln X))->1 for any fixed c>c_*. Sufficiency follows from the independent labels inequality C_X(infinity)<=1-2d_X(1-d_X) and positive lower densities of both labels if a counterexample exists. Necessity follows from saturation and C_X(infinity)=1 if Collatz holds. This is a conditional equivalence, not a proof of either direction's missing convergence assertion.

Related: Inselmann 2024, https://arxiv.org/abs/2402.03276 proves natural-density trajectory approximation to subpower heights at the same leading shortcut clock, not by itself the fixed-barrier input used above. Tao's original 2022 theorem is logarithmic-density almost boundedness, not this timed natural-density statement.

## 3. Exact finite test

Executed Python 3 integer experiments using seed 20261206. For B=1024 every n<=B was directly verified to reach 1, and its maximum shortcut stopping time was 113. This gives a computable upper bound D(B)<=113 for this B. For 2000 independent uniform pairs in each dyadic shell [2^k,2^(k+1)), the counts were:

 k   pairs meeting by 5k   pairs meeting by 8k   individual hits of 1 by 5k (out of 4000)   by 8k   pairs with >=1 member missing B by 8k-113
 40   968  1957  2334 3929 417
 80   925  1995  2445 3989 52
 160  932  2000  2521 4000 0
 320  926  2000  2634 4000 0

All assertions passed: if both starts reached B by h-113 then both reached 1 by h and their prefixes shared a state. Prefixes stop early at 1, so the reported meeting counts are for prefixes truncated at their first 1; any counted meeting is an actual meeting by the clock. This convention can omit meetings with a post-1 state before the other orbit reaches 1, so the reported counts are conservative. No asymptotic inference from these samples.

Reproduction:
```python
import random
B=1024
def T(n):return (3*n+1)//2 if n&1 else n//2
def tau(n):
    k=0
    while n!=1:
        n=T(n);k+=1
        assert k<10000
    return k
D=max(tau(n) for n in range(1,B+1));assert D==113
rng=random.Random(20261206)
for k in (40,80,160,320):
    n=2000;h=8*k;h2=5*k
    meet5=meet8=late=hit5=hit8=0
    def trace(x):
        d={x:0};t1=0 if x==1 else h+1;tb=0 if x<=B else h+1
        for i in range(1,h+1):
            x=T(x)
            if x not in d:d[x]=i
            if x<=B and tb==h+1:tb=i
            if x==1:t1=i;break
        return d,t1,tb
    for _ in range(n):
        a,b=[trace((1<<k)+rng.getrandbits(k)) for _ in range(2)]
        w=min((max(i,b[0][x]) for x,i in a[0].items() if x in b[0]),default=h+1)
        meet5+=w<=h2;meet8+=w<=h
        hit5+=(a[1]<=h2)+(b[1]<=h2);hit8+=(a[1]<=h)+(b[1]<=h)
        late+=a[2]>h-D or b[2]>h-D
        if a[2]<=h-D and b[2]<=h-D:assert w<=h
    print(k,meet5,meet8,hit5,hit8,late)
```

## 4. Limitations

The saturation lemma is elementary once the fixed-barrier time input holds. It does not improve the actual probability of eventual merger. In particular the unknown finite D(B) cannot be exchanged with a growing B(X) without control, and the order of the limits in the proof is essential. Even very high finite merger probabilities cannot exclude a second component with tiny positive density. The positive-density source and preprint statements were inspected; no independent full proof audit, Lean replay, or novelty check. The project should now focus on a positive-map-specific proof that the mass of all other components is zero, rather than increasing the clock or solving a more complicated matching problem.
