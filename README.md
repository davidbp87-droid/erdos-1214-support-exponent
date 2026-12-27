# Erdős #1214 — distinguishing exponent for the support problem, D(100000)=3

## Problem and status (not untouched)

Erdős problem #1214 (support problem): if x,y≥1 satisfy
supp(x^n-1)=supp(y^n-1) for all n≥1 (supp = set of prime divisors),
must x=y? Yes — Corrales-Rodrigáñez & Schoof (1997); a Lean
formalisation was registered 24 Dec 2026 (Palomar
PALOMAR-2026-12-24-000152). This package computes a finite
quantitative version; no complete-solution or prize claim.

Define d(x,y)=min{n≥1: supp(x^n-1)≠supp(y^n-1)} for x≠y, and
D(N)=max{d(x,y): 2≤x<y≤N}.

## Result

**D(N)≤2 for N≤16, and D(N)=3 for 17≤N≤100000.**
Exactly 17 pairs with 2≤x<y≤100000 have d(x,y)=3:
(5,17), (11,161), (13,55), (13,97), (55,97), (19,49), (23,485),
(29,449), (41,251), (61,1921), (79,1249), (125,7937), (151,721),
(151,2431), (721,2431), (253,32257), (545,9827).
Supports at n=1,2,3 for each pair are in `data/results.json`.
No pair ≤100000 needs n≥4.

## Method

d(x,y)≥3 iff supp(x-1)=supp(y-1) and supp(x²-1)=supp(y²-1).
Since supp(t²-1)=supp(t-1)∪supp(t+1), group x∈[2,N] by the signature
(supp(x-1),supp(x²-1)) (SPF sieve); only 13 groups have >1 element at
N=100000. Within a group, d(x,y)≥4 iff supp(x³-1)=supp(y³-1), i.e.
supp(x-1)∪supp(x²+x+1) agrees; direct factoring shows all signatures
in each group are distinct, so every such pair has d=3 exactly, and
all other pairs have d≤2. `code/compute.py` reproduces this;
`code/verify.py` rechecks the 17 pairs by direct factoring of
x^n-1,y^n-1 (n=1,2,3), runs a negative control, and reruns the
grouping. Note the union with supp(x-1) in the n=3 signature is
essential (quadratic supports alone could differ inside supp(x-1)).

## Novelty check (2026-12-26, before computing; rechecked by values)

OEIS by description (supp(x^n-1) support problem) and values: no
matching sequence/b-file/Links located. Zenodo/DataCite by problem
number: no record with D(N)/d(x,y) values located (Palomar Lean
formalisation of the 1997 theorem declared above).
erdosproblemaday Dec-2026 claims: none located for #1214.
Negative searches are not a priority proof.

## Reviewer note (2026-12-27)
The reviewer (VERIFIED, 2026-12-27) pointed out the infinite family
x=2^(k+2)-3, y=2^(2k+3)-2^(k+3)+1 (k>=1), with d(x,y)>=3, explaining
six of the 17 pairs above (k=1..6) and showing there are infinitely
many such pairs. We verified this independently: x-1=4(2^k-1) and
y-1=2^(k+3)(2^k-1) have the same prime support, and x+1=2(2^(k+1)-1)
while y+1=2(2^(k+1)-1)^2, also with the same support; hence
supp(x-1)=supp(y-1) and supp(x^2-1)=supp(x-1)cup supp(x+1) agrees with
supp(y^2-1), so d(x,y)>=3. This does not affect D(N)=3 for
17<=N<=100000 above; whether any pair anywhere has d>=4 remains open
here.
