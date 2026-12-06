# Paired prime lifts: an obstruction to a finite disagreement height bound

Partial unconditional result, not a proof of Collatz or a novelty claim. Following quantitative-smooth-descent.md. Source for the choice of H={5,7,11,13,23,29,43}: Applegate–Lagarias, The 3x+1 Semigroup (2006), https://arxiv.org/abs/math/0411140. The present argument does not require the modified descent theorem.

Let T be the shortcut Collatz map and R the eventual-arrival-at-1 label. For a parity word of length k with odd departure positions w=(t_0,...,t_(s-1)), zero-based, put C(w)=sum_i 3^(s-1-i) 2^t_i. The affine expression is T^k(y)=(3^s y+C(w))/2^k on its parity cylinder. The parity cylinder is exactly the congruence 3^s y+C(w)=0 mod 2^k. Indeed parity words are in bijection with residues modulo 2^k, by induction using the affine formula, and the odd coefficient gives a unique solution of the congruence.

## Paired lift theorem

Suppose p is an odd positive integer coprime to 3, and there are two lists w,v of the same positive length s, strictly increasing nonnegative positions, both beginning at 0, with C(v)=p C(w). Then for every positive odd x coprime to 3 there exist arbitrarily large positive odd y coprime to 3 and clocks k with T^k(y)=x and T^k(py)=px.

Proof: C=C(w) is odd and a unit modulo 3 (its last term is a power of 2). The order of 2 modulo 3^s is 2*3^(s-1), by LTE, so 2 is a generator of the unit group and 2^k x=C mod 3^s has a solution class of k. Choose k greater than both last positions. Set y=(2^k x-C)/3^s, a positive odd integer for sufficiently large k. The parity cylinder congruences hold both for y with w and for py with v, since 3^s py+pC=2^k px. The asserted endpoints follow. Among each three consecutive choices of k in its solution class, exactly one gives y divisible by 3: the order modulo 3^(s+1) is three times the order modulo 3^s. Thus arbitrarily large choices also have 3∤y. QED.

For H, explicit certificates obtained by finite enumeration of position sets:
 p | w | v | C(w) | C(v)
 5 | (0,2) | (0,5) | 7 | 35
 7 | (0,1) | (0,5) | 5 | 35
 11 | (0,1,2,4) | (0,3,6,9) | 73 | 803
 13 | (0,2,3,6) | (0,4,8,10) | 151 | 1963
 23 | (0,1,4) | (0,6,9) | 31 | 713
 29 | (0,1,2,4) | (0,1,3,11) | 73 | 2117
 43 | (0,1,2,3,5) | (0,4,5,8,13) | 227 | 9761

Hence any mismatch R(x)!=R(px) on positive odd 3-adic units for a fixed p in H propagates to arbitrarily large odd units, preserving orientation. For each such prime, an eventual one-sided implication on odd units is equivalent to the corresponding everywhere implication there. In particular a finite-height bound for reverse multiplication failures would already imply no reverse multiplication failure on odd units for these seven primes. This does not exclude failures at multiples of 3, or cover every possible prime of the modified descent. The propagated family may have zero density. No mismatch in the actual plus-map has been found.

## Reproducible checks

Python 3 exact integer verification was executed for x=1,3,...,999, excluding multiples of 3, for every p in H. At each x and p, find the smallest k above both last positions with 2^k x=C mod 3^s; test the first three choices k+i*2*3^(s-1), retaining y>x and y mod 3 nonzero. Check both entire parity lists and both endpoints. 4662 retained paired lifts, all assertions passed. Each base/prime had at least one retained lift. Example p=5,x=7: k=6 gives y=49, k=12 gives y=3185.

Core reproduction:
    WORDS={5:((0,2),(0,5)),7:((0,1),(0,5)),11:((0,1,2,4),(0,3,6,9)),13:((0,2,3,6),(0,4,8,10)),23:((0,1,4),(0,6,9)),29:((0,1,2,4),(0,1,3,11)),43:((0,1,2,3,5),(0,4,5,8,13))}
    def C(w): return sum(3**(len(w)-1-i)*2**t for i,t in enumerate(w))
    def forward(y,k):
        w=[]
        for i in range(k):
            if y%2: w.append(i); y=(3*y+1)//2
            else: y//=2
        return y,tuple(w)
    count=0
    for p,(w,v) in WORDS.items():
        s=len(w); assert C(v)==p*C(w)
        for x in range(1,1001,2):
            if x%3==0: continue
            k=1+max(w[-1],v[-1])
            while (2**k*x-C(w))%3**s:k+=1
            found=0
            for i in range(3):
                h=k+i*2*3**(s-1)
                y=(2**h*x-C(w))//3**s
                if y<=x or y%3==0:continue
                assert y%2 and forward(y,h)==(x,w) and forward(p*y,h)==(p*x,v)
                found+=1;count+=1
            assert found
    assert count==4662

No independent formal verification or comprehensive novelty search. The result is a diagnostic of the previous height-bound approach, not a solution to the remaining convergence problem. A potentially useful next objective is the growth of the entire paired inverse forest: find whether the lift mechanism can be amplified from sparse families to positive-density disagreements, and combine that with an independently established zero-density estimate, if available. Neither of these required ingredients is established here.
