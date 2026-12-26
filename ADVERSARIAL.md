# Adversarial review (second implementation / objections)

- Objection: grouping by (supp(x-1),supp(x+1)) might miss d≥3 pairs.
  Resolution: d≥3 ⇒ supp(x²-1)=supp(y²-1); supp(t²-1) is the union
  supp(t-1)∪supp(t+1), and supp(x-1)=supp(y-1) separately, hence
  supp(x+1)=supp(y+1) is NOT forced by union equality alone — wait:
  the grouping requires both coordinates equal, which is stronger.
  Recheck: d≥3 gives supp(x-1)=supp(y-1)=:A and
  A∪supp(x+1)=A∪supp(y+1). This does not imply supp(x+1)=supp(y+1)
  if the difference lies inside A. The compute script therefore
  could miss pairs where supp(x+1),supp(y+1) differ only inside A.
  This objection is VALID against the script as written; see
  README correction / regrouping by (supp(x-1), supp(x²-1)).
