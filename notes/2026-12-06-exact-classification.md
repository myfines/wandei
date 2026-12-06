# Exact fixed-excess classification and polynomial exception bound — 2026-12-06

Status: partial mathematics, not a proof of Collatz. No originality claim.
Uses the previous general-climb-stabilization theorem and excess-budget lemma.
Let N>=15 be an odd multiple of 3 and assume the first j>=1 odd-only forward
steps have exponent 1, so x_t+1=(3/2)^t(N+1).

## 1. Exact description, including noncontracting slopes

For a first smaller-source reverse path of depth j+s, strip all initial
undoing steps until the first deviation, at x_b (1<=b<=j).
Its suffix length is d=b+s, total excess E=sum(a_i-1), and first exponent is
odd >=3. The previous results give s>0, E< s*log(3/2)/log(31/16)<s,
and b<=V(E), where V is the exact finite valuation ceiling.
For D_0=0, D_i=2^{a_i}D_(i-1)+(2^{a_i}-2)3^{i-1}, one has

    3^(b+s)(y+1) = 2^(s+E)3^b(N+1)-D_d.

Reject the word if 3^b does not divide D_d. Otherwise put H=D_d/3^b,
P=2^(s+E), m=3^s. Then

    y+1 = (P(N+1)-H)/m.

The exact conditions are
    N = H*P^(-1)-1 mod m,
    (P-m)(N+1)<H.

Also require 3|N, N>=15, N=-1 mod 2^(j+1), and b<=j.
The last congruence is precisely the initial-climb condition. Endpoint
integrality implies all intermediate reverse steps integral by reducing the
full congruence modulo successive powers of 3. Each inverse of a positive
odd integer, if integral, is positive odd. Therefore these conditions are
sufficient as well as necessary for the existence of such a word.
A word included by the enumeration may reach a smaller state earlier; that
does not invalidate a within-depth existence certificate.

P=m is impossible. For P<m, H>0, so every legal starting value satisfies
the descent inequality. For P>m, the inequality gives a finite upper bound
N+1 < H/(P-m). All exceptional integers can be enumerated exactly by CRT.
For a fixed s and a residue q mod 3^s, store only the least b among
contracting words yielding q: larger b cannot enlarge the set of j for which
the residue works. For a fixed r, union these classes and finite exceptions
over 1<=s<=r. This is a complete classification for every finite r and
every j, under the initial-climb hypotheses, not merely a density estimate.

In particular the successful set is eventually periodic modulo
2^(j+1)*3^r for fixed j (and the odd-multiple-of-3 condition is already
included in these moduli). This concerns only ancestors of the initial
climb, not arbitrary later states.

## 2. Polynomial bound for noncontracting first-hit exceptions

For every input z>=N before the first smaller endpoint, the shifted inverse
identity and convexity give
    (R_(1+e)(z)+1)/(z+1)
      >= (2/3)*(2-1/(N+1))^e.
Multiply along the first-hit path, using the original climb's height:
    (y+1)/(N+1) >= (P/m)*(1-1/(2(N+1)))^E.
The left hand side is <1. Bernoulli's inequality yields, for P>m,
    N+1 < PE/(2(P-m)).
This holds for first hits; it is not a necessary condition for arbitrary
non-first-hit words that already passed below N. For fixed r maximize
the rational bound over all 1<=s<=r, 0<=E<s with P>m. This slightly
overestimates the range because some E are not in the exact budget.

An application of a fixed-base linear-forms-in-logarithms bound (e.g.
Matveev's multiplicative form) gives effective absolute c,C>0 with
    |3^s/2^(s+E)-1| >= c*(2s)^(-C).
The form is nonzero by unique prime factorization, and both coefficient
magnitudes are at most 2s. Thus any first hit with P>m satisfies
    N+1 < E*(2s)^C/(2c) <= const*r^(C+1).
Consequently noncontracting first-hit exceptions have a polynomial
height bound in the excess horizon; this does NOT bound the excess
horizon needed for a hit. No explicit optimized Baker constant is claimed.

Exact rational maxima (floors):
    r=15: 31; r=30: 344; r=100: 2947;
    r=300: 23828; r=1000: 290356.
If N is at least the displayed integer, N+1 exceeds the maximum and no
noncontracting first hit can occur in that horizon.

## 3. Reproducible computation

Run python src/climb_exact_classification.py 15.
The exhaustive suffix enumeration (using the previous valuation ceiling)
was executed locally; independent bounded reverse-tree tests for odd
multiples of 3 from 15 to 5997, initial checkpoints j<=6 and horizons
r=5..15 gave 10802 comparisons, zero mismatches. Exact rational maximum
calculation was also executed locally. No noncontracting exceptions were
found in the complete suffix enumeration through r=15.

Cumulative residue counts modulo 3^r for j=1, j=2, and j>=5 (the latter
saturates all valuation ceilings up to r=15):
    r   j=1    j=2    j>=5
    6     1      1       1
    7     8      8       8
    8    24     24      24
    9    92     93      93
   10   276    279     279
   11   923    940     940
   12  3254   3357    3358
   13  9762  10071   10074
   14 31381  32575   32596
   15 94143  97725   97788

Conditional density among odd multiples of 3 with the specified initial
climb is the count divided by 3^(r-1), by CRT. For j>=5 and r=15 this is
97788/4782969 = approximately 2.044504%. This is not density of convergent
integers or all eliminated minimum counterexamples.

## 4. Boundaries and literature

Terras's classical coefficient stopping time concerns forward affine
slopes; the separation of slope and constant term here concerns reverse
paths from the initial climb. See Lagarias's survey, and Rozier–Terracol,
Paradoxical behavior in Collatz sequences, Discrete Mathematics (2026).
Krasikov–Lagarias, Bounds for the 3x+1 problem using difference inequalities,
studies inverse-tree growth. For the fixed-base logarithmic-form bound
see Matveev's theorem as stated in https://doi.org/10.1007/s40993-021-00252-2 .

The computed coverage remains small and does not approach a contradiction
at these horizons. There is no claim that it converges to 1, no theorem
excluding a minimum counterexample globally, no completed novelty search,
and no independent proof-assistant verification.
