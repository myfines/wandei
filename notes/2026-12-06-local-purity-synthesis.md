# Global synthesis II: local purity and short-window variance

Partial conditional deductions, not a proof of Collatz. No novelty claim.
Sources: Petojevic–Tamura, Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps (2026-11-29), https://arxiv.org/abs/2611.39424; Mazur, Positive Lower Density of Collatz Predecessors (2026-09-06), https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/; Same Shadows, Different Forests (2026-11-27 version), https://www.preprints.org/manuscript/202610.2552. These are recent preprints, not independently audited here.

## 1. From balanced coalescence to short-window purity

Let T be the shortcut Collatz map on positive integers. Let f be the indicator of any completely invariant set, e.g. the basin of 1; f(T(n))=f(n). Assume the reported uniform balanced-coalescence estimate: among residues x modulo 2^m, the fraction of pairs (x,x+h) not meeting within m steps at a common time with the same number of odd steps is at most C sqrt((1+log(2+h))/(m+1)).

The balanced event is periodic modulo 2^m. Indeed the first m parity vectors of each start depend only on those residues. The affine formula at a common time j<=m is T^j(x)=(3^s x+C_w)/2^j. If the two odd counts agree, equality depends only on the shift h and the two offsets, not on x within the residue class.

If the pair coalesces, f(x)=f(x+h). Hence for all integer X>=4, h>=1 and m>=1,
 (1/X) sum_{x<=X}|f(x+h)-f(x)| <= C sqrt((1+log(2+h))/(m+1)) + 2^m/X.
The last error counts an incomplete residue block. Set m=floor((log_2 X)/2). Absorb constants to obtain O(sqrt(log(2+h)/log X)+X^(-1/2)), uniformly in h.

For H>=1 put A_H(x)=(1/H) sum_{h=0}^{H-1} f(x+h).
Averaging the preceding bound gives
 (1/X) sum_{x<=X}|A_H(x)-f(x)| <= O(sqrt(log(2+H)/log X)+X^(-1/2)).
In particular for H=X^{o(1)} the left side tends to zero. This is a claim about averaging the invariant label, not an approximation of the actual numerical dynamics.

Assume f has natural density delta (reported for completely invariant sets in the recent basin-density manuscript, conditional on transport preprints).
Since |(a-delta)^2-(b-delta)^2|<=2|a-b| on [0,1],
 (1/X) sum_{x<=X}(A_H(x)-delta)^2 -> delta(1-delta)
for every subpower window H. Also the mean of A_H(1-A_H) tends to zero.
For H=floor(X^eta) with fixed 0<eta<1, the same argument gives
 liminf variance >= delta(1-delta)-C' sqrt(eta)
with C' independent of eta.

For H=o(sqrt(log X)), a union bound on the H-1 adjacent pairs inside each window shows that the proportion of nonconstant windows tends to zero. If both the set and its complement have positive density, the proportions of all-one and all-zero windows tend to delta and 1-delta, respectively. Thus each contains arbitrarily long intervals of consecutive integers. This is not the statement that any fixed infinite arithmetic progression is monochromatic.

## 2. Conditional global criterion

Take f to be the basin of 1. Under fixed-target positive lower predecessor density for every 3-adic unit, both convergence and nonconvergence have positive lower density if any counterexample exists: every positive orbit reaches a unit (a step from any odd number reaches a unit), and all predecessors of a counterexample are counterexamples. Therefore delta is strictly between 0 and 1 in that case.

A sufficient new interface is to establish
 liminf_{X->infty} (1/X) sum_{x<=X} (A_{H(X)}(x)-delta)^2=0
for even one subpower window H(X). Combined with the identity above, this forces delta in {0,1}; positivity of the basin of 1 forces delta=1; positivity for any hypothetical counterexample then proves the full conjecture, including exclusion of other cycles.
An alternative sufficient condition is that the liminf variance tend to zero as eta decreases to zero for H=floor(X^eta), using the quantitative lower bound.

No known result proving this short-window variance condition for the basin of 1 has been identified here. Equidistribution in fixed arithmetic progressions, natural density existence and fixed-shift coalescence do not prove it. Indeed those estimates predict nearly pure local windows rather than local mixing if delta is intermediate.

## 3. Countermodel to a purely statistical shortcut

Let g(n)=floor(sqrt(n)) mod 2. Blocks [k^2,(k+1)^2) alternate labels. This sequence has density 1/2: adjacent full blocks have lengths 2k+1 and 2k+3, whose difference is 2, and the incomplete final block contributes O(sqrt X). Its number of changes up to X is O(sqrt X). For h<=X, the fraction of x<=X with g(x+h)!=g(x) is O(min(1,h/sqrt X)), by counting the starts of windows crossing any boundary <=X+h.

It satisfies an upper bound of the same functional form O(sqrt(log(2+h)/log X)+X^(-1/2)) for all h>=1: if h<=X^(1/4) the boundary estimate is O(X^(-1/4)); if h>X^(1/4) the logarithmic ratio is bounded below by 1/4. Its density is nontrivial. It is NOT a Collatz-invariant set and therefore not a counterexample to the conjecture. It refutes the inference from natural density plus the quantitative shift estimate alone to density zero or one.

## 4. Next target

Look for genuine arithmetic input that controls correlations of the convergence label at subpower displacement scales, rather than adding more fixed-residue or density-existence statements. The related predecessor-potential literature also exposes the independent difficulty of controlling upward returns after first descent. This round contains no new numerical experiment, independent formal verification, complete novelty search, or global proof.
