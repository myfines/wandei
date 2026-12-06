# Paired inverse forests: polynomial amplification and a density obstruction

Partial unconditional deductions, not a proof of Collatz and no claim of novelty. This follows paired-prime-lifts.md. Let T be the shortcut positive Collatz map, U the odd-to-odd map, and R(n) the label of eventual convergence to 1.

For p in H={5,7,11,13,23,29,43}, use the previous exact paired parity words w,v of equal odd count s with C(v)=p C(w), where C(w)=sum_i 3^(s-1-i)2^w_i. Write m=3^s, C=C(w), P=2*3^(s-1), and let L be the smallest integer strictly above both final odd positions and satisfying 2^L>m+C. (Equivalently use the max of the final positions plus one and bit_length(m+C).)

For each positive odd unit x modulo 3 there is exactly one k0 in [L,L+P-1] with 2^k0 x=C mod m, because 2 generates the units modulo m. The three choices k0,k0+P,k0+2P give three integral y=(2^k x-C)/m, of which exactly two are units modulo 3: modulo 3m the three powers span the three lifts of the same unit mod m. The two unit children are odd, strictly larger than x, satisfy y<2^K x/m with K=L+3P-1, and T^k(y)=x,T^k(py)=px by the paired parity cylinder identity. In particular U^s(y)=x. A label mismatch at the parent propagates in the same orientation to each child.

## Polynomial amplification

Build the two-child tree recursively. Children of different parents cannot coincide since U^s is a function. No vertex repeats across depths: following U^s from a descendant to the root strictly decreases on the chosen edges, so the root cannot appear twice. Thus generation d contains 2^d distinct vertices below x(2^K/m)^d. If a mismatch occurs at x, its odd unit mismatch counting function satisfies for X>=x
  D_p(X) >= 2^floor(log(X/x)/log(2^K/m))
         >= (1/2)(X/x)^delta_p,
  delta_p=log(2)/log(2^K/m).
This is an unconditional consequence of a hypothetical mismatch, not evidence one exists.

Exact certificates and resulting approximate exponents:
 p   w              v               L   K    delta_p
 5   (0,2)          (0,5)           6   23   .05042845
 7   (0,1)          (0,5)           6   23   .05042845
 11  (0,1,2,4)      (0,3,6,9)      10  171   .00607311
 13  (0,2,3,6)      (0,4,8,10)     11  172   .00603645
 23  (0,1,4)        (0,6,9)        10   63   .01716882
 29  (0,1,2,4)      (0,1,3,11)     12  173   .00600023
 43  (0,1,2,3,5)    (0,4,5,8,13)   14  499   .00203635

## Weighted improvement for 5 and 7

Here m=9,P=6,L=6. The smaller child's clock is <=17, the larger child's <=23. Let alpha=1/17. The exact rational inequalities (14/25)^17<9/2^17 and (11/25)^17<9/2^23 hold. Assign probability 14/25 to the smaller child and 11/25 to the larger. For either edge x->y its probability is <=(x/y)^alpha. The probability of a path from root a to y is therefore <=(a/y)^alpha.

For X>=a stop each path at its first vertex >X. This frontier is finite: all edges have a uniform expansion lower bound >1, and the tree is binary. Its probabilities sum to one and each is <=(a/X)^alpha, so there are at least (X/a)^alpha frontier vertices. Their parents are distinct except for at most two frontier children per parent; parents are <=X. Consequently D_p(X)>= (1/2)(X/a)^(1/17). No independence assumption is used.

## Why repeating the same template cannot yield positive density

For p=5 or 7, consider the larger forest allowing ALL clocks k>=6 satisfying the congruence and unit condition, instead of just the first two. For each parent, the allowed clocks are a subset of k0+6j, j>=0. Each child satisfies y/x >= (2^k-7)/9, because C is at most 7 and x>=1. For alpha=1/4,

 sum_children (x/y)^alpha
 <= (9/57)^(1/4)/(1-2^(-6/4)) = q < 1.

The strict inequality follows from (9/57)^(1/4)<16/25 and 2^(-6/4)<9/25, both checkable by raising to integer powers. Induction gives sum over generation d of (a/y)^alpha <= q^d. Hence the union of all generations has finite sum of (a/y)^alpha, and its counting function is O_a(X^(1/4)), even if duplicate vertices are counted with multiplicity in the weight sum. It has zero natural density. This shows that the specific paired template cannot be amplified to positive density merely by allowing arbitrary clocks or iterating longer. It does NOT bound all multiplication mismatches or all paired inverse paths.

## Exact verification

Executed Python integer checks over each p and every positive odd representative x<2*3^(s+1) with 3∤x. For both selected children checked parity lists, endpoints, oddness, unit condition, strict growth and clock bound. 2124 paired lifts checked, zero failures. A complete eight-generation binary tree for p=5 starting at 7 had 511 distinct vertices including the root, with no cross-level repeats. These are structural checks; no actual plus-map label mismatch is asserted.

Core reproduction:
```python
W={5:((0,2),(0,5)),7:((0,1),(0,5)),11:((0,1,2,4),(0,3,6,9)),13:((0,2,3,6),(0,4,8,10)),23:((0,1,4),(0,6,9)),29:((0,1,2,4),(0,1,3,11)),43:((0,1,2,3,5),(0,4,5,8,13))}
def C(w): return sum(3**(len(w)-1-i)*2**t for i,t in enumerate(w))
def children(x,p):
    w,v=W[p]; m=3**len(w); c=C(w); P=2*m//3
    assert C(v)==p*c
    L=max(w[-1]+1,v[-1]+1,(m+c).bit_length())
    k=L
    while (pow(2,k,m)*x-c)%m:k+=1
    for h in (k,k+P,k+2*P):
        y=((1<<h)*x-c)//m
        if y%3:yield y,h
def trace(y,h):
    w=[]
    for i in range(h):
        if y%2:w.append(i);y=(3*y+1)//2
        else:y//=2
    return y,tuple(w)
checks=0
for p,(w,v) in W.items():
    m=3**len(w);c=C(w)
    L=max(w[-1]+1,v[-1]+1,(m+c).bit_length());K=L+2*m-1
    for x in range(1,2*3*m,2):
        if x%3==0:continue
        ys=list(children(x,p));assert len(ys)==2
        for y,h in ys:
            assert y>x and y%2 and h<=K
            assert trace(y,h)==(x,w) and trace(p*y,h)==(p*x,v)
            checks+=1
assert checks==2124
seen={7}; level=[7]
for d in range(1,9):
    new=[y for x in level for y,h in children(x,5)]
    assert len(set(new))==len(new)==2**d and not(set(new)&seen)
    seen.update(new);level=new
assert len(seen)==511
```

## Global strategy and limits

A subpolynomial upper bound on disagreements for a fixed p in H would now imply no disagreement on odd units for that p. But neither such upper bound nor a sufficient global reduction to just these unit comparisons has been established. Even a zero-density upper bound is compatible with the polynomial lower bound, and the one-template forest demonstrably cannot supply positive density. Thus further work should not simply deepen this forest. The published sufficient-set result of Monks et al., Discrete Mathematics 313 (2013), DOI 10.1016/j.disc.2012.11.019, supplies a stronger global target: it suffices to establish ordinary convergence on one entire infinite arithmetic progression. That is not implied by these paired lifts. Recent coalescence preprints also do not directly give the needed multiplicative comparison upper bound. No comprehensive novelty search, proof assistant verification, or global convergence proof.
