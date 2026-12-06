# Global density synthesis — 2026-12-06

Status: conditional deductions from published and recent preprint results, not a proof of Collatz. This note shifts from finite local inverse classifications to global density. No novelty claim.

Let U be the odd-only Collatz map and T the shortcut map on all positive integers. Write m(n)=min_{j>=0} T^j(n), P(a)={n: T^j(n)=a for some j>=0}, and B(R)={n:m(n)>=R}. A grand-orbit component consists of all starts whose forward orbits eventually meet. Its least positive integer M exists and is odd. Every member's entire trajectory stays >=M. Distinct components are disjoint.

## 1. Literature interfaces

* Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math Pi (2022), https://arxiv.org/abs/1909.03562. For every f(n)->infinity, m(n)<=f(n) on a set of logarithmic density one. The fixed-threshold version is NOT supplied.
* Monks (2006) and Monks et al. (2012), https://arxiv.org/abs/1204.3904 : every infinite arithmetic progression is sufficient. This is not a density-one assertion.
* Mazur (2026), https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ , and Lau (2026), https://hexagonmath.org/2610.00249v2 : positive lower natural density of P(a) for each fixed target 3∤a. Public formalization records exist; not independently replayed here.
* Stronger uniform hypothesis (L): lower natural density of P(a) >= c/a for all 3∤a, with one absolute c>0. A pointwise version is claimed in https://rstation.ai/problems/collatz/papers/10 (v3), with external joint mixing input. Also see Wirsching's program and the discussion https://rstation.ai/r/collatz/posts/16 . Not independently audited; treat as a hypothesis here.
* Upper hypothesis (U_beta): upper natural density of B(R) <= K R^(-beta) for all R>=1. Nashida (2026), https://doi.org/10.5281/zenodo.22986670 , reports an endpoint-uniform power saving with beta about 3.5e-6 and ineffective K, and a Lean formalization. Not independently replayed. This exponent is much smaller than 1.

## 2. Positive-density bridge

Assume fixed-target positive predecessor density. Any component contains a target a not divisible by 3: take a=U(M), with M odd. Then P(a) lies in that component, so every component has positive lower natural density. Thus if the basin of 1 has upper natural density one, it is the only component. The same follows if that basin has logarithmic density one, by the standard inequality upper logarithmic density <= upper natural density.

This known reduction is also discussed by Polson and Sokolov, https://vsokolov.org/books/collatz/results.html (Proposition 13.3). Tao's result with f(n)->infinity does not imply the needed fixed verified threshold.

## 3. Quantitative component budget

Assume (L). For a component with minimum M, a=U(M) is prime to 3 and a<2M. Thus its lower density is >=c/(2M). For any finite collection of distinct components with minima M_i>=R, their disjoint P(a_i) are subsets of B(R). Taking lower densities of finite disjoint unions gives

    (c/2) sum_i 1/M_i <= upper_density(B(R)).

Pass to the supremum over finite collections; no countable additivity of natural density is assumed. Consequently, assuming also (U_beta),

    sum_{component minima M>=R} 1/M <= (2K/c) R^(-beta).

In particular the number of components with minimum in [R,2R) is <= (4K/c) R^(1-beta). This is a deduction about component minima, not all points having infinite stopping time.

If beta>1, sufficiently large dyadic shells contain zero components; equivalently for any component minimum M, apply the single-component inequality at R=M:

    c/(2M) <= K M^(-beta)
    M <= (2K/c)^(1/(beta-1)).

An effective bound within an independently verified interval would prove Collatz, excluding nontrivial cycles and divergence at once. The stronger condition upper_density(B(R))=o(1/R) also implies only finitely many components, without an effective cutoff by itself. The currently reported beta≈3.5e-6 does NOT yield a height bound. Simply combining the current inequalities cannot give a contradiction for large M.

## 4. Moment formulation

For alpha>0 and finite set F of components, since m(n)>=M on each component, (L) yields

    liminf_{X->infinity} (1/X) sum_{n<=X} m(n)^alpha
      >= (c/2) sum_{M in F} M^(alpha-1).

A bounded first moment therefore implies finitely many components under (L), but does not imply there is just one. For R>=2, a sharper sufficient condition for Collatz is

    liminf_{X->infinity} (1/X) sum_{n<=X} m(n) 1_{m(n)>=2} < c/2.

Indeed any nontrivial component contributes at least c/2 to this nonnegative moment. This is a sufficient condition, not an established moment bound.

A uniform finite-X tail estimate of the form in (U_beta) bounds fractional moments of order alpha<beta by integration, but does not bound the first moment for beta<1. Conversely, a finite first moment of the limiting minimum distribution alone would not establish finite-X uniform integrability; keep the distinction.

## 5. Next research decision

Target either a much stronger fixed-barrier tail (effective above the verified range), a lower bound for the density of an exceptional component stronger than c/M, or a direct estimate of the truncated first moment. Stop treating fixed-depth residue coverage as a proxy for progress on this global gap. Current papers do not close it. No numerical experiment, full preprint audit, Lean replay or comprehensive novelty search performed in this round.
