# Height-sensitive transfer on arbitrary unit runs — 2026-12-06

Partial result, not a proof of Collatz. This generalizes the initial-climb stabilization lemma to any unit run, whether or not its starting point is divisible by 3.

Let N>=15 be an integer target and p>=N a positive odd integer. Suppose the next j>=0 odd-only Syracuse steps from p all have exponent 1; denote their states by x_t, so x_t+1=(3/2)^t(p+1). Let H_r(j) mean that some positive odd inverse ancestor of x_j is strictly below N at depth <=j+r, for integer r>=0.

## 1. Height-sensitive budget

If H_r(j) holds, truncate a witnessing path at its first endpoint y<N. Let its depth be d=j+s<=j+r and its total excess E=sum(a_i-1). Every inverse input z is >=N. By the shifted inverse formula and convexity,
 (R_(1+e)(z)+1)/(z+1) >= (2/3)*(2-1/(N+1))^e.
Multiply over the path and use the run's exact height:
 (y+1)/(N+1) >= (2/3)^s*(2-1/(N+1))^E*(p+1)/(N+1).
Since y<N,
 (2-1/(N+1))^E < (3/2)^s*(N+1)/(p+1)
                    <= (3/2)^r*(N+1)/(p+1).
Thus s>0. If the right hand side is <=1 no hit is possible. Otherwise define E_max to be the largest nonnegative integer satisfying the strict inequality with r. It is computable using integer powers without logarithmic rounding.

## 2. Transfer theorem

Use the formal valuation ceiling V(E) defined and proved finite in the previous general-climb-stabilization note. Set V(E)=0 for E<2. Let B=min(j,V(E_max)), or B=0 if no E is allowed.

Then H_r(j) iff H_r(B).

Proof. One direction follows by prepending the j-B original unit inverse steps to a witness at x_B.

For the other direction, take a first-hit witness as above. If the path follows the original inverse steps all the way to p, the remaining depth is s<=r, giving H_r(0) and hence H_r(B). This is the additional case that was unnecessary when 3 divided p.

Otherwise strip the original inverse steps before its first deviation, which takes place at x_b with 1<=b<=j. The first exponent of the suffix is odd >=3 because the known legal exponent 1 fixes the parity. The suffix length is b+s and the excess is unchanged. Define D_0=0 and D_i=2^a_i D_(i-1)+(2^a_i-2)3^(i-1). Its exact identity is
 3^(b+s)(y+1)=2^(s+E)3^b(p+1)-D_(b+s).
Therefore 3^b divides the positive integer D_(b+s) and b<=V(E)<=V(E_max). Consequently b<=B. Prepend B-b original unit inverse steps to the suffix, giving a valid witness from x_B of depth B+s<=B+r. QED.

The events H_r(j) are monotone along a run: any successful witness can be extended by undoing more unit steps. The theorem gives stabilization after a finite cutoff depending only on N,p,r. It applies to every maximal unit run along any orbit, including after a non-unit transition. It does not prove that any such event must eventually occur.

## 3. Exact experiments

Run python src/global_run_transfer.py. Executed locally using integer arithmetic. It compares direct bounded inverse-tree searches at the full and reduced checkpoints. The search is complete for a finite horizon because R_a(z)+1 >= (2/3)(z+1); if a first hit y<N occurs with at most D-h remaining steps then the current state plus one is at most (3/2)^(D-h)*N. This gives a finite bound on every candidate next state and exponent.

For p=15,19,...,8191, every checkpoint of its initial unit run, targets N in {p,max(15,floor(p/2)),max(15,floor(p/4))}, and r=1..10:
  comparisons: 122590
  positive outcomes: 23935
  strictly reduced checkpoints: 87835
  mismatches: 0

These are comparisons of two searches, not 122590 distinct integers or a proof of the full conjecture. Starting points include all residue classes modulo 3. Example p=8191 has a unit run of length 12. For N=8191,r=9, E_max=5,V(5)=2; direct searches at x_12 with depth 21 and x_2 with depth 11 both find a smaller ancestor. For N=4095 instead, E_max=4,V(4)=1, and both searches give no hit within their respective horizons.

Additional exact valuation ceilings computed through E=18:
 E: 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18
 V: 1 1 1 2 2 3 4 5  6  9  9 12 13 13 14 15 17
These are formal maxima from the finite recursion, not guaranteed legal-path maxima. No independent brute-force cross-check was performed for the newly extended E range.

## 4. Obstacle to general arbitrary-word stabilization

For a general forward block, comparing two inverse words requires signed differences of their normalized corrections rather than a single positive correction. Exact cancellation can occur: reverse words (1,2) and (3,1) have D/2^A=3/4 in both cases, although their total exponents are 3 and 4. Thus a naive extension of the positive valuation ceiling to arbitrary forward blocks is invalid. This suggests studying affine merging identities separately from nonzero signed differences.

Related literature: Tao, Almost all orbits of the Collatz map attain almost bounded values (Forum of Mathematics, Pi, 2022); Applegate–Lagarias and Krasikov–Lagarias inverse tree work; the working manuscript https://rstation.ai/problems/collatz/papers/1 discusses inverse minima and affine merging identities. No completed novelty search, independent formal verification, or global convergence proof. The open target is a transfer principle through non-unit transitions that guarantees a hit, rather than only pruning the search.
