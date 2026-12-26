import json, subprocess, sys
data=json.load(open("data/results.json"))
def supp(m):  # independent trial-division implementation
    s=set(); d=2
    while d*d<=m:
        if m%d==0:
            s.add(d)
            while m%d==0: m//=d
        d+=1 if d==2 else 2
    if m>1: s.add(m)
    return sorted(s)
for e in data["extremal_pairs_d_eq_3"]:
    x,y=e["x"],e["y"]
    for n in (1,2,3):
        assert [supp(x**n-1),supp(y**n-1)]==e["supports"][str(n)],(x,y,n)
    assert supp(x-1)==supp(y-1) and supp(x*x-1)==supp(y*y-1) and supp(x**3-1)!=supp(y**3-1)
print(f"{len(data['extremal_pairs_d_eq_3'])} extremal pairs: d(x,y)=3 by direct factoring OK")
# negative control: (5,18) must distinguish at n=1
assert supp(5-1)!=supp(18-1); print("negative control (5,18) d=1 OK")
out=subprocess.run([sys.executable,"code/compute.py","100000"],capture_output=True,text=True)
print(out.stdout,end=""); assert "D(100000)=3" in out.stdout and "extremal_pairs_d=3: 17" in out.stdout
print("PASS")
