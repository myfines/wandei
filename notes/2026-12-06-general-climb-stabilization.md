# General initial-climb stabilization — 2026-12-06

Partial result, not a proof of Collatz. Extends the previous excess-depth classification from depth nine to an arbitrary fixed depth. No novelty claim.

Let N>=15 be a positive odd multiple of 3 whose first j>=1 odd-only Syracuse steps have exponent 1. Write x_t+1=(3/2)^t(N+1). Suppose a legal reverse path from x_j first reaches a positive odd y<N at depth j+s, with s<=r.

The previous excess-budget lemma gives (31/16)^E < (3/2)^s, where E is the sum of (a_i-1) along the path. In particular s>0. Set E_max(r) to the largest nonnegative integer E satisfying 31^E 2^r < 16^E 3^r, for positive integer r.

The path must first deviate from undoing the original climb: otherwise it reaches N and stops, since 3|N. Remove the initial undoing steps. Let the remaining path start at x_b, with b>=1, and have length d=b+s. Its first exponent is odd and at least 3 (same parity as the original legal inverse exponent 1). Its total exponent A=d+E.

## Positive correction and integrality

In shifted coordinates R_a(z)+1=(2^a/3)(z+1)-(2^a-2)/3.
Define D_0=0 and
    D_i=2^{a_i} D_(i-1)+(2^{a_i}-2)3^{i-1}.
Then
    3^d(y+1)=2^(s+E) 3^b (N+1)-D_d.
In particular D_d>0 and 3^b divides D_d. Hence b<=v_3(D_d).

## Exact finite bound for the valuation

Define V(E) as the maximum v_3(D_d) over all finite formal words with first exponent odd >=3 and sum(a_i-1)<=E. Words need not be legal reverse paths; the bound applies to a superset. If E<2, no word exists.

An exponent-one step multiplies D by 2, preserving its valuation. Consider the last nontrivial exponent at position h and current positive D_h. If the next nontrivial exponent is at q>h with excess e>=1, then
    D_q=2^(q-h+e)D_h+(2^(1+e)-2)3^(q-1).
If q-1>v_3(D_h), the second term has strictly larger valuation and no cancellation is possible. Every later nontrivial exponent is even farther away, so the valuation can never change again. Therefore when maximizing the valuation it suffices to consider q<=v_3(D_h)+1.

This gives an exact finite search for V(E): start with all positive even first excesses <=E, then extend only at the finitely many positions q in [h+1,v_3(D_h)+1] and with remaining excess budget. Each extension spends at least one unit of budget. Record the maximum over all visited prefixes; trailing exponent-one steps and discarded distant events cannot improve it.

For an elementary explicit bound, if e_total is the excess through position h, expanding D_h and bounding each factor (2/3)^(h-i)<=1 gives
    D_h <= (2/3)3^h(2^e_total-1) < 3^(h+e_total).
Thus v_3(D_h)<=h+e_total-1. In a retained extension q<=h+e_total. Starting at h=1 and first excess >=2, successive used budgets are strictly increasing integers. Summing the maximum possible position increments and final valuation bound yields
    V(E)<=1+sum_{u=2}^{E-1}u+E-1 = E(E+1)/2-1.
This is a coarse upper bound; exact recursive enumeration is much sharper at small budgets.

## Stabilization theorem

For r>=1 with E_max(r)>=2, put B(r)=V(E_max(r)).
If a smaller positive odd ancestor of x_j exists within depth j+r, then a smaller ancestor already exists from x_min(j,B(r)) within depth min(j,B(r))+r.

Proof: take a first-hit prefix with depth j+s<=j+r. Strip original undoing steps as above. Its deviation starts at x_b with b<=v_3(D_d)<=B(r), b<=j. If needed prepend the original undoing steps from x_min(j,B(r)) to x_b. The resulting path has depth min(j,B(r))+s. Conversely any such smaller-source path from the shorter checkpoint extends to x_j by undoing the intervening original steps. QED.

For E_max(r)<2 no smaller ancestor is possible within the depth budget. Consequently every fixed excess-depth problem stabilizes for sufficiently long initial climbs, with a general O(r^2) checkpoint bound. This is not a uniform bound on r itself.

## Exact integer computation

Run python src/climb_stabilization.py.

Computed V(E) for E=2..12:
    E: 2 3 4 5 6 7 8 9 10 11 12
    V: 1 1 1 2 2 3 4 5  6  9  9

Computed B(r) for r=6..20:
    r: 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
    B: 1 1 1 2  2  2  3  3  4  5  5  6  9  9  9

Independent brute-force enumeration of all formal words of length 12 and excess at most E, first excess positive even, agreed with the recursive maxima for E=2..8. The counts were 1,12,79,376,1444,4744,13820 (20,476 total). This checks the valuation recursion, not all possible positive trajectories. For E=11, a formal word attaining valuation 9 is (5,4,2,1,2,2,2); it is not claimed to be a legal smaller-source witness.

## Limitations / related work

The theorem concerns initial exponent-one climbs of odd multiples of 3, not general post-climb trajectories. It bounds the location of the first deviation for fixed excess depth, not the minimum excess depth needed to find a smaller ancestor. The formal maximum need not be attained by any positive legal path. At larger r the excess budget can permit slopes >=1, so a residue-only classification must separately test the affine inequality y<N; the earlier depth-nine scan cannot be extended blindly. No independent proof-assistant verification or complete novelty search.

Related (working manuscripts, not independently certified here):
https://rstation.ai/problems/collatz/papers/1
https://rstation.ai/problems/collatz/papers/108
https://rstation.ai/problems/collatz/papers/149
