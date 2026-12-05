# Initial-climb reverse rigidity — 2026-12-06

Status: proved elementary lemma, checked by exact finite computation; no novelty or Collatz proof claim. Companion script: src/climb_reverse_rigidity.py.

Let U be the odd-only Syracuse map, R_a(z)=(2^a z-1)/3 a legal positive odd inverse, and N>=15 an odd multiple of 3. Suppose j>=1 and the first j forward exponents are all 1. Write x_t=(3/2)^t(N+1)-1 for 0<=t<=j.

**Theorem.** No odd ancestor y<N of x_j has reverse depth <=j+5. An ancestor y<N of depth <=j+6 exists if and only if N=273 mod 729. In that case its depth is j+6, its unique exponent word at that depth is (1 repeated j-1 times,3,2,1,1,1,1,1), and y=(512N-537)/729.

Proof. For positive z, R_a(z)+1 >= (2/3)(z+1). A path following the original all-one reverse word ends at N and cannot continue (3|N). A path yielding y<N must deviate at some reverse step h<=j. Let p=x_{j-h}>=N denote the original parent at that step. The new exponent is 1+2s, s>=1, and the alternative parent is 4^s p+(4^s-1)/3. This follows by substituting the original identity 2*x_{j-h+1}=3p+1. If h<j, then p=-1 mod 3; s=1 gives parent 4p+1 divisible by 3, hence cannot continue and is itself >N.

If s>=2, the new parent plus one is at least (16-10/(N+1))*(p+1). Since p+1=(3/2)^(j-h)*(N+1), after d-h more reverse steps, for d<=j+6 the endpoint satisfies
 y+1 >= (16-10/(N+1))*(2/3)^(d-j)*(N+1) > N+1.
The last inequality follows at N>=15 and d-j<=6. Thus the only possible deviation is h=j, s=1, giving 4N+1. This number is 1 mod 3, so the next exponent is even and at least 2. If there is no next step, the endpoint exceeds N. Otherwise after that step the state is at least (16N+3)/3. Write r=d-j>=1. For r<=5,
 y+1 >= (2/3)^(r-1)*(16N+6)/3 >= (2/3)^4*(16N+6)/3 > N+1,
since 13N>147. Therefore r=6.

For the six steps following 4N+1, the coordinatewise minimum word is (2,1,1,1,1,1). If any exponent is larger, the endpoint is at least the endpoint of (2,1,1,1,1,2), which is (1024N-831)/729>N. To see the lower bound, reduce all excess exponents except one unit; these affine comparisons are monotone for positive inputs, and the minimal comparison paths stay positive for N>=15. Moving that unit later decreases the result: for two adjacent positions with baseline exponents a,b, a>=b (the baseline is 2 followed by ones), the compositions R_b R_{a+1} and R_{b+1} R_a have the same slope and respective constants -(2^b+3)/9 and -(2^{b+1}+3)/9. The latter is smaller. Repeat until the unit is last. The displayed lower bound excludes every such word.

It remains to test the sole candidate (2,1,1,1,1,1) after 4N+1. Its endpoint equals (512N-537)/729. Integrality holds precisely when N=273 mod729 (512 invertible modulo729). Integral final numerator implies integrality of all intermediate reverse states, by successively reducing modulo powers of 3 and cancelling powers of 2. Positive odd input and integral reverse steps ensure positive odd outputs. For N>=15 the endpoint is positive and less than N. QED.

## Experiment

Exact integer bounded inverse search tested N=15,21,...,29997 and every initial exponent-one checkpoint j<=6. At each checkpoint:
* no smaller ancestor at depth <=j+5;
* a smaller ancestor at depth <=j+6 iff N=273 mod729;
* every returned witness matches the exact word and endpoint.

4920 checkpoints tested, 20 witnesses. First example N=1731, j=1, x_j=2597, y=1215, word (3,2,1,1,1,1,1).

The search is complete for the stated depth: a smaller odd endpoint has y+1<=N, and the inequality R_a(z)+1>=(2/3)(z+1) imposes a finite upper bound on every intermediate state, hence on each exponent. No arbitrary exponent cutoff.

## What this does and does not establish

In combination with the earlier v3(N) horizon lemma, for a smaller ancestor the excess depth d-j must be at least max(6,v3(N)+1); the value 6 is possible exactly on N=273 mod729. All other odd multiples of 3 in an initial climb require excess depth >=7. The congruence at excess depth 6 excludes the corresponding starting integers as minimum counterexamples (if j>=1). The result does not constrain the entire later forward trajectory or rule out any hypothetical divergent component.

Related working manuscripts (not independently verified here):
https://rstation.ai/problems/collatz/papers/1
https://rstation.ai/problems/collatz/papers/149
No full novelty search or formal proof assistant verification.
