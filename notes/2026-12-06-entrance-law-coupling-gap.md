# Entrance laws and the independent-coupling gap

Status: elementary deductions from Tao's published Proposition 1.11, and conditional deductions using the reported 2026 positive-predecessor-density theorem. Not a proof of Collatz, and no novelty claim.

Sources:
- Terence Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum of Mathematics, Pi 10 (2022), https://doi.org/10.1017/fmp.2022.8 ; in particular Remark 1.4, Proposition 1.11, and Theorem 3.1. The proposition and remark were checked against the published HTML.
- Kenny Lau/Axiom Math, Explicit positive lower density for the Collatz Conjecture, https://github.com/AxiomMath/CollatzPositiveDensity ; and Lech Mazur, https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/. The public statements and verification records were consulted, not independently replayed.
- Related contemporary work includes https://rstation.ai/problems/collatz/papers/12 (First-landing bounds and canonical inverse laws for Collatz) and https://www.preprints.org/manuscript/202610.2552 (Same Shadows, Different Forests). Thus an entrance-law perspective is not asserted to be new.

## 1. Definitions and the exact transport input

Let U be the odd-to-odd Collatz map on positive odd integers. For real B>=1, let P_B(n) be the first state <=B along the orbit, including the starting state, or a cemetery state * if no such state exists. Set P_B(*)=*.

For fixed alpha=1.001, let N_y have probability proportional to 1/n on odd integers n in [y,y^alpha]. Tao's Proposition 1.11 states that for large x the probability of missing x from either N_(x^alpha) or N_(x^(alpha^2)) is O(x^-c), and the two first-passage laws at x are within O((log x)^-c) in total variation, for some absolute c>0. Tao uses 1 as a default location when the passage fails. Replacing it by the cemetery state changes the distributions in TV by at most the respective failure probabilities. Use TV=one half L1 here; conventions only change constants.

Define x_j=x_0^(alpha^j) for x_0 sufficiently large and Z_j=N_(x_(j+1)). The sum over j>=J of (log x_j)^-c is a geometric series bounded by C(log x_J)^-c.

## 2. Exact limits on a scale chain

For fixed B, whenever x_j>=B, P_B(P_(x_j)(n))=P_B(n) for starting n>x_j, including passage failure. Applying the contraction of TV under deterministic maps to Proposition 1.11 yields
  TV(Law(P_B(Z_j)), Law(P_B(Z_(j+1)))) <= C(log x_j)^-c.
Hence these probability measures converge in total variation to a probability measure lambda_B on the finite set of odd integers <=B plus *. For J with x_J>=B, the approximation error is O((log x_J)^-c), uniform in B<=x_J. For B' >= B the exact compatibility is
  (P_B)_* lambda_(B') = lambda_B.
This is an entrance law on this chosen chain; independence of x_0 (the phase) is not proved here.

There are two further countable-valued maps:
  m(n)=min_{k>=0} U^k(n);
  K(n)=the least positive odd integer in the entire coalescence component of n.
Here coalescence means that some forward iterate of one start equals some forward iterate of the other, not necessarily at the same clock. It is an equivalence relation, and K is exactly invariant along the orbit. The map m is NOT invariant in general, but on successful passage to x from a start >x it satisfies m(n)=m(P_x(n)), since all preceding states exceed x. Define both labels arbitrarily on * and charge failure probabilities as errors.

Consequently the laws of m(Z_j) and K(Z_j) also converge in total variation on the positive odd integers, with rate O((log x_j)^-c). Denote the limits by pi and nu respectively. Completeness of the countable l1 space ensures these are probability distributions, not subprobabilities. In particular
  lambda_B(*)=pi({m>B}).
For any large B choose j with x_(j+2)<=B<x_(j+3). Then m(Z_j)<=B identically and summing the TV errors gives lambda_B(*)=O((log B)^-c), consistent with Tao's Theorem 3.1. This does not imply lambda_B(*)=0 for a single fixed B.

## 3. Positive component masses (conditional on 2026 result)

Assume the reported positive lower natural density of odd starts reaching every fixed odd target a coprime to 3. The Axiom public theorem states such a lower bound with explicit, extremely large constants. Any component contains such an a, by taking U(n) of a member. All of those starts lie in that same component.

If A(t)>=d*t for sufficiently large t counts these odd predecessors, partial summation gives sum_{y<=n<=y^alpha, n in A} 1/n >= d*(alpha-1)*log y-O(1). The denominator over odd integers is (alpha-1)*log y/2+O(1). Therefore every component has strictly positive nu mass. In particular the component of 1 has positive mass, and any counterexample creates another positive atom.

Thus on any fixed scale chain, conditional on the density input:
  Collatz <=> nu is a point mass <=> nu({1})=1
          <=> lambda_B(*)=0 for a fixed B through which all positive integers are already verified convergent.
The last equivalence uses the orbit-minimum law. This is not a proof of any of the zero-mass statements.

## 4. Quantifying the coupling distinction

Let Z_j and Z_(j+1) be sampled independently from their respective log windows. Their probability of eventual orbit coalescence is exactly
  sum_a Pr(K(Z_j)=a) Pr(K(Z_(j+1))=a).
It converges to sum_a nu(a)^2 by TV convergence. Conditional on the density input, this limit equals 1 if and only if Collatz holds. If there are two components with masses p,q>0 the deficit is at least 2pq.

In contrast, Tao's TV estimate gives a possibly HIGHLY DEPENDENT coupling of the same two marginals such that their first-passage locations at x_j coincide with probability 1-O((log x_j)^-c); failure at the cemetery adds only O(x_j^-c). This makes eventual coalescence very likely under that coupling, even if multiple components exist.

For any coupling of the two window marginals, let I be their mutual information in nats, and let e be its probability of failure of eventual coalescence. Relative entropy contracts under taking component labels; Pinsker's inequality (TV<=sqrt(I/2)) also gives directly
  1-e <= Pr_independent(eventual coalescence) + sqrt(I/2).
So for any sequence of couplings with e->0,
  liminf I >= 2*(1-sum_a nu(a)^2)^2.
A sharper binary-label bound: take a fixed component C with mass p in (0,1), label membership by A,B in {0,1} on the coupled inputs. P(A!=B)<=e. For e<=1/2,
  I(Z_j;Z_(j+1)) >= I(A;B) >= h(Pr(A=1))-h(e),
where h is binary entropy. The last step uses H(A|B)<=H(A xor B)<=h(e). Thus liminf I>=h(p)>0 if there is a nontrivial component. All entropies use natural logs.

It follows that an asymptotically successful merger coupling with I=o(1) is a sufficient condition for Collatz under the density input. Conversely if Collatz holds, independent sampling itself gives eventual merger with I=0. This is a diagnostic, not a claim that Tao's coupling has vanishing information cost. In particular matching exact first-landing locations may require substantial information even in a single component. The criterion is about arbitrary-time merger, not equal first-landing locations.

## 5. Limits and decision

Tao explicitly anticipated the fixed-threshold difficulty in Remark 1.4. The preceding derivations clarify why simply improving a one-marginal transport error will not eliminate components: coupling may match component labels at the price of dependence. An arithmetic estimate controlling the independent merger probability, or directly bounding the mass of bad components at a fixed verified threshold, is still needed. The limiting laws and the entropy inequalities do not supply such an estimate. No numerical experiment, independent Lean replay, or comprehensive originality check was performed this round. The new statements here are deductions from existing results, and are not evidence that the conjecture is close to proof.
