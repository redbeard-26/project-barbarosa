import json, sys, numpy as np
from collections import defaultdict
H=3.2; six=slice(0,6)
def r2(s,y):
    A=np.c_[s,np.ones_like(s)]; e=y-A@np.linalg.lstsq(A,y,rcond=None)[0]; return 1-(e@e)/((y-y.mean())@(y-y.mean()))
gx,gw=np.polynomial.legendre.leggauss(4000)
def cont(B,R):
    """exact Poisson solution in a grounded sphere; line average, tube average (delta=.3), clock"""
    G=lambda P,m: 1/np.linalg.norm(P-m,axis=-1)-(R/np.linalg.norm(m))/np.linalg.norm(P-m*R*R/(m@m),axis=-1)
    line=[];tube=[];clock=[]
    P=np.c_[H*gx,0*gx,0*gx]
    rng=np.random.default_rng(0); q=rng.normal(size=(6000000,3)); q*=(R*rng.random(len(q))**(1/3)/np.linalg.norm(q,axis=1))[:,None]
    a=np.array([H,0,0]); w=np.exp(-(np.linalg.norm(q-a,axis=1)+np.linalg.norm(q+a,axis=1)-2*H)/.3); k=w>1e-6;q=q[k];w=w[k]/w[k].sum()
    for b in B:
        m=np.array([0,0,b]); line.append(gw@G(P,m)/2); clock.append(G(a,m)); tube.append(w@np.minimum(G(q,m),1e3))
    return map(np.array,(line,tube,clock))
rows=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
B=np.array(rows[0]["B"]); LOG=np.log((np.sqrt(H*H+B*B)+H)/B)
g=B[6:]
def show(name,y):
    sl=np.gradient(y[6:],np.log(1/g))
    f=lambda b: np.interp(np.log(b),np.log(g),sl)
    print(f"{name:34s} surge {y[5]/y[0]:5.2f}  R2log {r2(LOG[six],y[six]):.4f}  R2lin {r2(B[six],y[six]):.4f} | dY/dln(1/b) at b=.3,.5,.8,1.2,2: "+" ".join(f"{f(b):5.2f}" for b in(.3,.5,.8,1.2,2)))
print("units: delay = 4h(2 link - clock) with potential 1/r; slope target 8 for pure log")
show("pure GR log (x8)",8*LOG)
C={}
for R in sorted({r["R"] for r in rows}):
    l,t,c=cont(B,R); C[R]=dict(line=4*H*(2*l-c),tube=4*H*(2*t-c),link=8*H*l)
    show(f"exact 1/r, line,       box {R}",C[R]["line"]); show(f"exact 1/r, tube .30,   box {R}",C[R]["tube"])
grp=defaultdict(list)
for r in rows: grp[r["op"],r["R"],-r["ell"]].append(r)
for (op,R,e),rs in sorted(grp.items()):
    print(f"--- {op} ell={-e} R={R} seeds={len(rs)} n={rs[0]['n']} neigh={rs[0]['neigh']:.0f} sink={np.mean([r['sink'] for r in rs]):.4f} screening length={rs[0]['lam']} its={rs[0]['its']} sec={rs[0]['sec']:.0f}")
    for k in("line","tube"):
        ys=np.array([4*H*(2*np.mean(r[k],0)-np.mean(r["clock"],0)) for r in rs]); y=ys.mean(0); show("   "+k,y)
        rr=np.array([[r2(LOG[six],q[six]),r2(B[six],q[six]),q[5]/q[0]] for q in ys]); ratio=(y/C[R][k])[six]
        print(f"      per-seed R2log {rr[:,0].min():.4f}-{rr[:,0].max():.4f} R2lin {rr[:,1].min():.4f}-{rr[:,1].max():.4f} surge {rr[:,2].min():.2f}-{rr[:,2].max():.2f}; sim/exact at six b:",np.round(ratio,3), "R2 vs exact 1:1 shape %.4f"%r2(C[R][k][six],y[six]))
