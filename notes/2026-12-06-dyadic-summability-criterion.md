# Global synthesis III: dyadic summability and a signed control

Partial conditional result, not a proof or novelty claim.

## A. Dyadic summability criterion

Let f:N-> {0,1} be the indicator of the basin of 1 for shortcut Collatz. Extend f(0)=0 solely for indexing. Exact invariance implies f(2n)=f(n), including n=0 under this extension.

For u in [0,1), define F_k(u)=f(floor(2^k u)). Then F_(k+1) agrees with F_k on the left half of each dyadic cell, and on the right half its value is f(2n+1) instead of f(n). Therefore

 e_k := ||F_(k+1)-F_k||_1
      = 2^(-k-1) sum_{0<=n<2^k} |f(2n+1)-f(2n)|.

If f has natural density delta, F_l converges weakly against every fixed interval to the constant delta, by subtracting the two counting functions at its endpoints. This also implies convergence against the fixed step function F_k. Since these functions take only 0 and 1,

 lim_(l->infinity) ||F_l-F_k||_1 = delta+(1-2delta)*delta_k,
 where delta_k=integral F_k.

The triangle inequality then gives the quantitative necessary condition

 sum_{i>=k} e_i >= delta+(1-2delta)*delta_k.

If sum e_k is finite, its tail tends to zero, and delta_k->delta, hence delta(1-delta)=0. Equivalently the L1 Cauchy property forces a binary-valued strong limit, whose weak limit is constant. No independence assumptions are used.

If natural density exists and every nonempty grand-orbit component has positive lower density (as reported in recent Collatz preprints), this summability condition for the basin of 1 proves Collatz: the density is positive, thus 1, and any counterexample component would contradict that. An estimate e_k=O(k^(-1-epsilon)) for any epsilon>0 suffices. The known balanced-coalescence estimate supplies only O(k^(-1/2)) via periodicity, not summability. Its sharp lower bound concerns the failure of balanced coalescence, NOT actual basin-label disagreement. No improved disagreement estimate is claimed.

For shortcut 3n+1, f(2n+1)=f(3n+2), so the same condition can be written entirely in terms of discrepancy between f(n) and f(3n+2). For 3n-1 the corresponding index is 3n+1. The proof of the summability criterion itself works for either sign.

## B. Signed control

The shortcut 3n-1 map has disjoint cycles through 1,5,17. The recent Petojevic–Tamura preprint (https://arxiv.org/html/2611.39424v1, Remark 8.6, Corollaries 12.15 and 12.34) reports reflected coalescence and density results for the minus map. Same Shadows, Different Forests (https://www.preprints.org/manuscript/202610.2552) also cites positive predecessor-density results for both signs, including El Jaouhari for the minus map. These recent results have not been independently audited here. Subject to these inputs, the minus map has natural basin densities strictly between 0 and 1, and its e_k series necessarily diverges. This prevents a sign-blind derivation of summability from the currently cited qualitative properties.

An exact finite experiment was executed using memoized integer iteration. For every n=1..524288, it reached one of the anchors 1,5,17, with counts 172547,169186,182555 respectively. These are finite proportions, not proven limiting densities. Code to reproduce:

```python
from collections import Counter
cache = {1:1,5:5,17:17}
def basin(n):
    trail=[]; seen=set()
    while n not in cache:
        if n in seen: raise ValueError("additional cycle",n)
        trail.append(n); seen.add(n)
        n=n//2 if n%2==0 else (3*n-1)//2
    b=cache[n]
    for m in trail: cache[m]=b
    return b
print(Counter(basin(n) for n in range(1,2**19+1)))
```

## C. Limits

This gives a different sufficient global interface from the previous density-tail or short-window variance criteria. It identifies a genuine additional estimate required, not a proof that the estimate holds for the plus map. The comparison with the minus map is a control against using sign-insensitive ingredients alone, not an obstruction to every possible analytic proof. No full audit of recent preprints, Lean replay or comprehensive novelty search was performed. Next: examine signed corrections in the renewal/Dirichlet identities of the coalescence preprint (Section 12.10), looking for a plus-specific upper bound on the cumulative disagreement.
