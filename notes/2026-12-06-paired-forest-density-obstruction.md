# Paired inverse forests: power growth and finite-library obstruction

Partial unconditional statements about certificates, not a proof of Collatz or a novelty claim. R(n) denotes eventual arrival at 1 under shortcut T; U is the odd-only map. Builds on paired-prime-lifts.md.

## 1. Power growth for p=5

Fix an odd positive unit x modulo 3. For k>=6 with 2^k x=7 mod9 define y=(2^k x-7)/9. The two parity words with odd departure positions (0,2) and (0,5), followed by even steps, give T^k(y)=x and T^k(5y)=5x. Since both endpoints are odd, U^2(y)=x and U^2(5y)=5x. Hence if the labels differ at x and 5x, they differ in the same direction at y and 5y.

The first legal k>=6 lies in [6,11], and the next two choices are k+6,k+12. Exactly one of these three y is 0 mod3, by the order of 2 modulo 27. Retain the other two. For B=2^23/9, each retained y satisfies x<y<Bx. Distinct children and parents cannot collide at one depth because U^2 is a function. Distinct depths cannot collide either: the forward U^2 chains strictly decrease through every selected edge until the root. Thus at depth d there are exactly 2^d selected nodes, all <B^d x.

For X>=x, the number of distinct descendants <=X is at least (1/2)(X/x)^delta, where delta=ln 2/ln B=0.05042845... . Conditional on a mismatch at the root, this is an unconditional power-law lower bound on the number of mismatches. There is no claim that such a mismatch exists.

## 2. Upper bound for the full single-template tree

Now allow all legal k>=6, retaining only odd units. For a child y, y/x >= (2^k-7)/9 >= (57/64)*2^k/9. Therefore for a=1/4,

 sum_children (x/y)^a <= (9/57)^a/(1-2^(-6a)) = rho <1.

Here k is in a single residue class modulo 6; replacing its least value by 6 increases the geometric upper bound. Numerically rho=0.97512266...; the inequality rho<1 can also be proved by (3/19)^(1/4)<16/25<1-1/(2 sqrt(2)). By multiplying weights along edges, the sum of (x/z)^a over all depth-d descendants is at most rho^d. Consequently the count of all descendants <=X, including the root, is at most (X/x)^a/(1-rho). In particular this entire single-template tree has natural density zero, even though its size grows at least as a positive power of X.

## 3. Obstruction for any fixed finite library

Consider any finite library of paired parity templates for a fixed odd multiplier p>1 coprime to 3, as in the preceding note. A template consists of two finite lists of the same number s of odd-departure positions, beginning at 0, with offsets related by C(v)=p C(w). A lift may append arbitrarily many even steps, and its endpoints on both arms are required to be odd. Each template has s>=2, because the offset for a one-odd-departure word beginning at zero is 1 on each arm. The first odd-only exponent on the original arm is its fixed first gap between odd departures.

Let S be the largest number of odd departures in a template, and M the largest first gap on the original arm. Both finite. Consider the descendants of any fixed finite root set obtained by concatenating legal lifts from this library. Every block of a concatenated forward odd-only exponent word has length <=S and starts with an exponent <=M. Thus every S consecutive exponents wholly within the concatenation contains an exponent <=M.

For a uniform positive odd integer, a fixed finite list of odd-only exponents a_1,...,a_l has limiting frequency 2^(-sum a_i) among odd integers. This follows from the unique residue cylinder modulo 2^(1+sum a_i). Summing first over finite truncated lists and then letting the truncation grow gives the independent geometric distribution, since the total mass is one. Therefore the event that every disjoint group of S exponents among the first LS contains one exponent <=M has relative natural density (1-2^(-MS))^L.

Descendants using enough templates to have at least LS odd steps lie in this event. Descendants reaching the finite root set in fewer than LS odd steps have density zero: if U^j(y)=x, reverse branches R_a(z)=(2^a z-1)/3 >= 2^a z/6 for positive integer z, so y<=X implies sum a_i<=log_2(X/x)+j log_2(6). For fixed j and x this gives O((1+log X)^j) possible words, each with at most one starting integer. Sum over finitely many roots and j<LS. Hence the upper relative density of the full forest is at most (1-2^(-MS))^L for every L. Let L tend to infinity. Its density is zero.

This proves a genuine limitation of the fixed-template amplification method, NOT a density upper bound on all mismatches. It does not apply to an unbounded library, arbitrary lifts, or a growing root set.

## 4. Computation

Executed the following exact integer checks: all 6,666 retained child edges for odd units x<10000; additionally built a depth-10 binary tree at x=7, containing 2047 distinct nodes including root, with no collisions and both U^2 endpoint identities verified for each edge. At depth 10 the largest node has 153 bits. An initial test used a floating-point bound B*x and encountered a rounding assertion for large nodes; the corrected test uses the exact inequality 9*y<2^23*x and passed. This is a certificate-structure test, not a test of nonconvergence.

    def U(n):
        z=3*n+1
        return z//(z&-z)
    def kids(x):
        k=6
        while ((1<<k)*x-7)%9:k+=1
        out=[]
        for h in (k,k+6,k+12):
            y=((1<<h)*x-7)//9
            if y%3:
                assert x<y and 9*y<(1<<23)*x
                assert U(U(y))==x and U(U(5*y))==5*x
                out.append(y)
        assert len(out)==2
        return out
    assert sum(len(kids(x)) for x in range(1,10000,2) if x%3)==6666
    level=[7]; seen={7}
    for d in range(1,11):
        level=[y for x in level for y in kids(x)]
        assert len(set(level))==2**d and not seen.intersection(level)
        seen.update(level)
    assert len(seen)==2047

## 5. Strategic implications

A recent preprint, Petojevic–Tamura, https://arxiv.org/html/2611.39424v1, studies balanced translation coalescence, not the unequal multiplicative slopes here. The directed-separation manuscript https://rstation.ai/problems/collatz/papers/225/v1 concerns affine branches with slopes powers of 3; its conclusion cannot simply be applied to (x,5x). No independent proof audit of those manuscripts has been performed.

Do not try to infer positive-density disagreement by merely increasing a fixed finite library. A different global estimate is necessary, such as a return/renewal theorem for the full paired relation chain with unbounded words. Even a positive-density lower bound would need a separate upper bound for actual multiplicative disagreement; the existing translation result does not supply it. No complete proof or novelty search.
