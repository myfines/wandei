# Global synthesis IV: short-interval coverage criteria

Status: conditional reduction, not a proof of Collatz; no novelty claim. The aim is to isolate a route that could reuse the recent explicit predecessor theorem rather than refine local inverse path classifications.

Sources:
- Mazur, Positive Lower Density of Collatz Predecessors (2026-09-06), https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ .
- Petojevic–Tamura, Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps (2026-11-29), https://arxiv.org/html/2611.39424v1 . Remark 12.14 attributes the uniform square-root logarithmic displacement bound to Leen (Theorem 2.11); Theorem 13.19 gives such a bound in the canonical coalescing setting. Proposition 12.13 alone is weaker in its dependence on displacement.
- Axiom Math, Collatz: The Long Way Home, https://axiommath.ai/research/collatz-the-long-way-home/ ; formalization https://github.com/AxiomMath/CollatzPositiveDensity . This establishes a positive global proportion with a logarithmic-time clock; it does not give short-interval coverage.

The external results are cited as inputs; no independent Lean replay or complete preprint audit was performed.

## 1. Two inputs

Let f(n)=1 if n reaches 1, and 0 otherwise, for the positive shortcut Collatz map. Exact invariance gives f(T(n))=f(n).

(P) If any counterexample exists, the set of counterexamples has positive lower natural density rho>0. This follows from Mazur's positive predecessor density for each fixed target coprime to 3, since any counterexample orbit reaches such a target.

(C) The fraction of residue classes modulo 2^m for which starts n,n+h have not balanced-coalesced by time m is at most C sqrt((1+log(1+h))/m), uniformly for positive h. Balanced coalescence means equality at the same time with the same number of odd steps, so the event depends only on the two starts' residues modulo 2^m.

For X sufficiently large and m=floor(log_2 X/2), split [1,X] into complete residue blocks and a remainder. From (C),
 D_X(h):=X^(-1)sum_{n<=X}|f(n+h)-f(n)|
 <= C_1 sqrt(log(2+h)/log X)+X^(-1/2).
Constants are absolute after fixing the map. No natural density limit for f is assumed.

## 2. Polylogarithmic gap criterion

Let Q(X,H) count n<=X whose interval [n,n+H-1] contains no convergent integer. If f(n)=0 and the interval has a convergent integer, there is an adjacent label change inside that interval. By a union bound,
 Q(X,H) >= sum_{n<=X}(1-f(n)) - (H-1)sum_{u<=X+H}|f(u+1)-f(u)|.
For 1<=H<=X, (C) with h=1 therefore implies
 Q(X,H)/X >= X^(-1)sum_{n<=X}(1-f(n))-C_2 H/sqrt(log X)
for all sufficiently large X, after absorbing the remainder and factor (X+H)/X.

Consequences under (P),(C):
* If H(X)=o(sqrt(log X)) and Q(X,H(X))=o(X), then Collatz is true. This requires only one convergent integer in almost every such window, not a positive local proportion.
* If there is a counterexample with lower density rho, choose a positive c sufficiently small relative to rho/C_2. For H=floor(c sqrt(log X)), liminf Q(X,H)/X>=rho/2. Thus a nontrivial basin would force not merely arbitrarily long bad intervals, but a positive fraction of starting positions with wholly bad intervals on a quantitative growing scale.
* It suffices to establish the first coverage property for any explicitly certified subset of the basin of 1 (for example starts reaching 1 within a specified logarithmic-time budget).

## 3. Power-window lower-density tradeoff

Let H=floor(X^eta), where 0<eta<1, and
 A_H(n)=H^(-1)sum_{h=0}^{H-1}f(n+h).
The mean of |A_H-f| is bounded by the mean of D_X(h), hence is <=C_1 sqrt(eta)+o(1) for fixed eta as X tends to infinity. Let p>0. Every n with f(n)=0 and A_H(n)>=p contributes at least p to this mean. Therefore, if a counterexample exists,
 liminf_{X->infinity} X^(-1)# {n<=X: A_H(n)<p}
 >= rho-C_1 sqrt(eta)/p.

Suppose for a sequence eta_i->0 of fixed positive exponents there exist p_i>0 with p_i/sqrt(eta_i)->infinity and, for each i separately,
 # {n<=X: A_floor(X^eta_i)(n)<p_i}=o(X).
The previous inequality gives rho<=C_1 sqrt(eta_i)/p_i for every i, contradiction. Thus this almost-everywhere local lower bound would prove Collatz, even without establishing an exact local density, uniformity at every location, or existence of the global density of f. A fixed positive p_i is sufficient but not necessary. In all these statements the certified logarithmic-time subset can be used in place of f in the assumed local lower bound, since its window mean is no larger than A_H.

## 4. Strategic next step and limitations

The explicit global lower-density result for the logarithmic-time certified set does not imply either local condition. One cannot translate a count on [1,X] to arbitrary short intervals, nor infer local equidistribution from residue equidistribution. Alternating long blocks can be globally positive-density and locally empty. Under the reported coalescence and positive-density results for the minus map, any corresponding local coverage claim about one of its three known basins is false, so a successful local lower bound must use plus-specific arithmetic.

This note provides quantitative necessary conditions for a hypothetical counterexample and sufficient local targets for the full conjecture; it does not establish those targets. No new numerical experiments, independent formal verification, or exhaustive novelty search were performed. A concrete next task is to inspect the backward-tree weighted counting proof of Axiom/Mazur and test whether its estimates survive localization to [x,x+X^eta] for almost every x, with a lower bound p(eta) that decays more slowly than sqrt(eta). The possibility of such an extension remains open here.
