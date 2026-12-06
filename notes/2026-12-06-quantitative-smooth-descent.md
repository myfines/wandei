# Quantitative smooth descent and multiplicative comparison barrier

Partial results, not a proof of Collatz or novelty claim. Following smooth-multiplier-descent.md. Let T be shortcut Collatz, R(n) its convergence label.

## 1. Explicit asymptotic prime bound

Use the published modified paths in Applegate–Lagarias, The 3x+1 Semigroup, section 2, https://arxiv.org/abs/math/0411140 (Lemmas 2.1–2.3). They give descent by factor at most 1235/1264 using ordinary T and integer multipliers prime to 6, with all multipliers bounded by 2^(B+1)+43 when h=v2(n+1)<=B. For h<12 the finite table uses H={5,7,11,13,23,29,43}. This finite table is taken as a published input, not independently replayed here.

For n large put L=ln(n+1), z=(ln L)/4 and D=product_{5<=p<=z}p over primes. By the prime number theorem, D=L^(1/4+o(1)). By Mertens' third theorem,
 alpha=phi(D)/D=(3e^(-gamma)+o(1))/ln ln L.
 See https://terrytao.wordpress.com/2013/12/11/mertens-theorems/.

If h<4D+7 use the published bounded-h procedure: log of each prime multiplier is O(D)=o(L/ln ln L).
Otherwise choose j<=h maximal with j=Dk and gcd(k,6)=1. Then h-j<4D, j>=7 and gcd(j,6)=1. For m=(2^j+1)/3, ordinary iteration satisfies T^j(mn)=n+(n+1)/2^j=:w; v2(w+1)=h-j. The bounded-h procedure sends w below n since (1235/1264)*(130/128)<1. All later primes have log O(D).

By factoring 2^j+1=product_{d|D} Phi_{2d}(2^k), each prime divisor p of m satisfies ln p<=phi(D) ln 2 + alpha ln(n+1). Indeed deg Phi_{2d}=phi(d)<=phi(D), and the absolute value at X=2^k is at most (X+1)^phi(d). Thus every prime used in the modified descent satisfies
 ln p <= (3e^(-gamma)+o(1)) ln n / ln ln ln n.
 The little-o term is uniform over the primes of the constructed path. This is an asymptotic bound, not a practical small-prime guarantee. All primes used are >=5.

## 2. Consequence for actual reverse multiplication failures

If N is a least counterexample, some modified step x->px switches from R(x)=false to R(px)=true. Divide x by all its powers of 2; both labels persist and the resulting odd x>=N. Therefore a witness exists with ln p bounded as in section 1 (n=N).

In particular suppose for constants K>0 and 0<c<e^gamma/3, all such failed implications at odd x and primes p>=5 obey
 x<=K exp(c ln p * max(1,ln ln ln p)).
 Then for sufficiently large N we have p<=N, and
 ln N <= ln x <= ln K + (3ce^(-gamma)+o(1))ln N,
 impossible for arbitrarily large N. The same holds if restricted to the prime family from the preceding note. With effective constants and a cutoff inside a verified range this proves the conjecture. The proposed bound is weaker than any fixed polynomial height bound in the preceding note. Neither is proved here; asymptotic existence of a cutoff alone does not prove convergence.

## 3. Unconditional obstruction to affine short-clock comparisons

For every prime p>=5 and positive x, if T^i(x)=T^j(px) for i,j<=h, then x<3^h.

Proof: for any k>=0, the affine formula is 2^k T^k(y)=3^a y+C with a the odd-step count, 0<=C<=3^k-2^k. The bound follows inductively since an even step preserves C and an odd step replaces C by 3C+2^k. Put m=max(i,j). Clearing denominators in the purported equality gives
 (2^(m-i)3^a - p*2^(m-j)3^b)x = 2^(m-j)C_j - 2^(m-i)C_i.
 The integer coefficient is nonzero by unique factorization (p>=5), so has magnitude >=1. Both nonnegative terms on the right are strictly less than 3^m (including the zero-step case). Their difference has absolute value <3^m. Hence x<3^m<=3^h. QED.

More generally the proof works for any positive multiplier having a prime factor >=5. For fixed parity words, the compared affine functions cannot be identical even with different clocks. Thus no universal residue-cylinder identity of fixed length can certify such a multiplier comparison for arbitrarily large starts. This is only an obstruction to meeting certificates in short time, not to convergence, and does not prevent long-time analytic arguments.

## 4. Exact checks performed

Local Python integer checks: 14700 comparisons for p in H, h=1..7 and x=3^h+1 through 3^h+300, checking that the two finite state sets have empty intersection; 9760 tests of the multiplier identity, its valuation and gcd(m,6)=1 for h=1..120, j<=h coprime to 6 and n=2^h*u-1 with u in {1,3,5,17}. All passed. The descent factor inequality was also checked using Fraction. These are sanity checks, not proofs of asymptotic convergence.

Reproduce:
    from math import gcd
    def T(n): return (3*n+1)//2 if n%2 else n//2
    def trajectory(n,h):
        a=[n]
        for _ in range(h): a.append(T(a[-1]))
        return set(a)
    for p in (5,7,11,13,23,29,43):
        for h in range(1,8):
            for n in range(3**h+1,3**h+301):
                assert not (trajectory(n,h)&trajectory(p*n,h))
    for h in range(1,121):
        for j in range(1,h+1):
            if gcd(j,6)!=1: continue
            for u in (1,3,5,17):
                n=(1<<h)*u-1; m=((1<<j)+1)//3
                assert gcd(m,6)==1
                x=m*n
                for _ in range(j): x=T(x)
                assert x==n+(n+1)//(1<<j)
                assert ((x+1)&-(x+1)).bit_length()-1==h-j

No independent formal verification, comprehensive novelty search, or proof of the reverse multiplication height estimate. Strategic conclusion: the smooth-multiplier construction can make the missing hypothesis weaker but cannot supply it. A genuinely global mechanism controlling actual basin labels, rather than fixed-word affine manipulations, remains essential.
