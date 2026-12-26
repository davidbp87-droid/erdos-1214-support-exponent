# Submission — Erdős problem #1214

Finite quantitative support problem. With
d(x,y)=min{n≥1: supp(x^n-1)≠supp(y^n-1)} and
D(N)=max{d(x,y):2≤x<y≤N}: D(N)≤2 for N≤16 and D(N)=3 for
17≤N≤100000, with exactly 17 extremal pairs d(x,y)=3 up to 100000
(first (5,17); largest (253,32257); full list and n=1,2,3 supports
in the repository). Proof: d≥3 iff (supp(x-1),supp(x²-1)) signatures
agree (13 colliding groups at N=100000, SPF sieve); within groups
the n=3 signatures supp(x-1)∪supp(x²+x+1) are pairwise distinct by
direct factoring, so no pair needs n≥4. Independent direct-factoring
verification and negative control included. The problem itself was
solved by Corrales-Rodrigáñez–Schoof (1997; Lean formalisation
registered 24 Dec 2026, declared). Novelty searches 2026-12-26:
OEIS, Zenodo/DataCite, erdosproblemaday Dec-2026 — no matching
values located.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository: https://github.com/davidbp87-droid/erdos-1214-support-exponent
