import collections, json, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 100000
spf=list(range(N+2))
for i in range(2,int(N**0.5)+2):
    if spf[i]==i:
        for j in range(i*i,N+2,i):
            if spf[j]==j: spf[j]=i
def supp_small(m):
    s=[]
    while m>1:
        p=spf[m]; s.append(p)
        while m%p==0: m//=p
    return tuple(s)
def supp(m):
    s=set(); d=2
    while d*d<=m:
        if m%d==0:
            s.add(d)
            while m%d==0: m//=d
        d+=1 if d==2 else 2
    if m>1: s.add(m)
    return tuple(sorted(s))
# d(x,y)>=3 iff supp(x-1)=supp(y-1) and supp(x^2-1)=supp(y^2-1);
# supp(t^2-1)=supp(t-1) | supp(t+1). Group by (supp(x-1), supp(x^2-1)):
# grouping by supp(x+1) alone would be WRONG (differences inside
# supp(x-1) are invisible in the union).
groups=collections.defaultdict(list)
for x in range(2,N+1):
    groups[(supp_small(x-1),tuple(sorted(set(supp_small(x-1))|set(supp_small(x+1)))))].append(x)
coll=[v for v in groups.values() if len(v)>1]
pairs=[]
for v in coll:
    # d>=4 iff also supp(x^3-1) equal; supp(t^3-1)=supp(t-1)|supp(t^2+t+1)
    sig={x:tuple(sorted(set(supp_small(x-1))|set(supp(x*x+x+1)))) for x in v}
    assert len(set(sig.values()))==len(v), ("d>=4 pair found",v,sig)
    for i,a in enumerate(v):
        for b in v[i+1:]: pairs.append([a,b])
print(f"N={N} groups_with_d>=3={len(coll)} extremal_pairs_d=3: {len(pairs)}")
print(sorted(pairs))
print(f"D({N})=3" if pairs else f"D({N})<=2")
