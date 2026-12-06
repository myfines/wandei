# First return to 20 mod 27: explicit clock, sharp height exponent, and expanding runs

Partial mathematics, not a proof of Collatz and no novelty claim.

Source: K. Monks et al., Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Mathematics 313 (2013), 468–489, Theorem 6.4, https://arxiv.org/abs/1204.3904. The theorem says every divergent positive shortcut orbit and every nontrivial positive cycle meets S={n:n=20 mod27}. The following quantitative analysis uses their residue graph.

Let T be the shortcut map, and stop at the first positive time at which the trajectory from n in S reaches S or {1,2}. Denote the clock by tau(n), and the largest state before or at stopping by P(n).

## 1. Explicit graph potential

The residue transitions on units mod27 are r->14r mod27 (even) and r->14(3r+1) mod27 (odd). Split 20 into a source S0 and a terminal S1, redirecting edges out of 20 from S0 and edges entering 20 to S1. Remove the odd self-loop at residue 26. Assign potentials:
  0: 1,4,5,7,10,14,16,19,23,25,S0
  1: 2,8,11,22
  2: 13,17
  3: 26,S1.
For each remaining edge r->z with parity b in {0,1}, direct check gives 2b-1 <= potential(z)-potential(r). Thus any path from S0 without a 26 loop has odd count o and length k with 2o-k<=3. Every input along an excursion before hitting {1,2} is >=3. An odd step multiplies height by at most 5/3; an even step by 1/2. Hence along any such initial loop-free segment
 T^k(n)/n <= (5/6)^(k/2)*(10/3)^(3/2) < 7*(5/6)^(k/2).
In particular height <=7n, and duration k<=2 ln(7n)/ln(6/5), since all states are positive.

A visit to the removed self-loop can only be one consecutive block: the only exit from 26 is its even edge to 13, and either edge from 13 returns to 20. If the block begins at z, all its h steps are odd, so 2^h divides z+1 and
 T^h(z)+1=(3/2)^h(z+1) <= (z+1)^log_2(3).
Both exit steps combined have factor <=5/6 and neither intermediate state exceeds the block's last state. Since z<=7n, every excursion terminates and satisfies
  tau(n) <= 2 ln(7n)/ln(6/5)+log_2(7n+1)+2,
  P(n) <= (7n+1)^log_2(3).
If it never enters the loop, the first contraction estimate alone forces termination. If it enters, the finite valuation of z+1 forces eventual exit. These bounds concern shortcut iteration clocks, not bit-operation complexity. They do not bound the number of excursions before convergence.

## 2. Sharpness

For every integer h>=4 choose an odd u in [1,108] satisfying
 2^h u = 21 mod27,   3^h u = 1 mod4.
Existence follows from CRT since these are prescribed unit classes modulo 27 and 4 (the first class is nonzero and divisible by 3). Set n=2^h u-1. It belongs to S and its first h steps are odd, followed by two even steps. The residues along this word are 20,17,26,26,...,26,13,20; there is no intermediate return or visit to 1 or 2 (all initial odd states increase, and the two final divisions return to a positive member of S). Its first return is y=(3^h u-1)/4, greater than n for h>=4. With u bounded above, y is bounded below by a fixed positive constant times n^log_2(3). Thus no smaller exponent than log_2(3) can bound all first-return heights or peaks.

## 3. Arbitrarily many consecutive expanding first returns

For h=4 the return word is OOOOEE, with affine map F(n)=(81n+65)/64 and F(n)+65/17=(81/64)(n+65/17). For each k>=1 choose positive n satisfying
 17n+65=0 mod64^k,  n=20 mod27.
CRT gives infinitely many. The parity vector of length 6k is exactly (OOOOEE)^k: its affine numerator has odd leading coefficient, hence determines a unique residue mod64^k, and the displayed congruence makes the formal k-fold composition integral. Equivalently verify one block then propagate the divisibility inductively using 17F(n)+65=81(17n+65)/64. Every block is a first return and increases height. Thus for any fixed k, there exist n in S whose first k returns all expand; their last height is at least (81/64)^k n. This is a finite-prefix obstruction, not a nonconverging orbit. For fixed positive n, repetition length is at most floor(v2(17n+65)/6), so this one word alone cannot persist forever.

## 4. Exact checks

Executed integer Python tests for all n=20 mod27 up to 1,000,000. 37,037 starts; 37,035 returned to S, 2 reached {1,2} before a return, and 12,538 had a first return strictly larger than n. Maximum clock observed: 40. Largest return ratio observed at n=196607, y=96855122, clock 18, ratio about 492.633. Verified the potential inequality on every relevant residue edge. Numerically checked the analytic height and clock inequalities (floating point evaluation of the real-valued bound, not a formal proof). Also generated exact CRT examples for h=4,8,16,32,64,128 and k=1,2,4,8,16,32, checked by ordinary integer iteration. Example n=399692495 has four consecutive OOOOEE returns ending at 1025524820. Example h=32, u=93: n=399431958527 returns to 43082719390805303 in 34 steps.

Reproduction core:
    def T(n): return (3*n+1)//2 if n%2 else n//2
    def ret(n):
        x=n; k=0; peak=n
        while True:
            x=T(x);k+=1;peak=max(peak,x)
            if x in (1,2) or x%27==20:return x,k,peak
    for h in (4,8,16,32,64,128):
        u=next(u for u in range(1,109,2) if (2**h*u-21)%27==0 and (3**h*u-1)%4==0)
        n=2**h*u-1
        assert ret(n)[:2]==((3**h*u-1)//4,h+2)
    for k in (1,2,4,8,16,32):
        m=64**k; r=(-65*pow(17,-1,m))%m
        n=r+m*((20-r)*pow(m,-1,27)%27)
        x=n
        for _ in range(k):
            y,h,_=ret(x);assert h==6 and y==(81*x+65)//64 and y>x
            x=y

## 5. Global relevance and limits

By Monks's theorem, every nonconverging orbit gives an infinite sequence of returns to S, whereas every finite bounded orbit eventually cycles. It would suffice to prove that any positive sequence of such returns eventually falls below its initial S-value or reaches {1,2}, then use strong induction on S. The explicit growth bound makes this induced map well-defined as a finite computation for each input. The sharp expansion examples rule out a uniform fixed-number-of-returns descent strategy. They do not rule out an adaptive Lyapunov function or a proof using the arithmetic coupling of successive different return words. Neither such a function nor the required descent has been proved. No independent formal verification or exhaustive novelty search.
