from curvature_options import *
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def sphere(n,cap):                   # nodes on a unit 3-sphere within angle cap of the pole
    out=[]
    while len(out)<n:
        v=rng.normal(size=(200000,4));v/=np.linalg.norm(v,axis=1)[:,None];out+=list(v[v[:,3]>np.cos(cap)])
    return np.array(out[:n])
geo=lambda P:lambda a,b:2*np.arcsin(np.minimum(1,np.linalg.norm(P[a][:,None]-P[b][None],axis=2)/2))
cho=lambda P:lambda a,b:np.linalg.norm(P[a][:,None]-P[b][None],axis=2)
def tri(side,steps):                 # equilateral geodesic triangle round the pole in a random orientation
    Q=np.linalg.qr(rng.normal(size=(3,3)))[0]
    ca=np.cos(side);A=np.arccos(ca/(1+ca));R=np.arccos(1/np.tan(A/2)*1/np.tan(np.pi/3)) if side>0 else 0
    V=[np.r_[np.sin(R)*(Q@[np.cos(t),np.sin(t),0]),np.cos(R)] for t in 2*np.pi*np.arange(3)/3];pts=[]
    for i in range(3):
        a,b=V[i],V[(i+1)%3];L=np.arccos(a@b)
        pts+=[(np.sin((1-s)*L)*a+np.sin(s*L)*b)/np.sin(L) for s in np.arange(steps)/steps]
    return np.array(pts),3*A-np.pi    # leftover turn = excess angle = curvature x area
def noisy(f,eps):
    return lambda a,b:(lambda d:(lambda e:d*(a[:,None]!=b[None])+e)(np.triu(rng.normal(size=d.shape),1)*eps) )(f(a,b))
def sym(f,eps):
    def g(a,b):
        d=f(a,b)
        if eps:
            e=np.triu(rng.normal(size=d.shape),1)*eps;d=np.abs(d+e+e.T)
        return d
    return g
rho=.3;n=6000;cap=.95
S=sphere(n,cap)
F=S.copy();F[:,:3]=S[:,:3]/np.linalg.norm(S[:,:3],axis=1)[:,None]*np.arccos(S[:,3])[:,None];F[:,3]=0      # flat control: same nodes laid out flat
def regs(P,pts): return [np.where(np.linalg.norm(P-p,axis=1)<rho)[0] for p in pts]
print("constant curvature 1; loops are triangles; each row: mean leftover turn / (curvature x area) over 8 loops")
for side,steps in((.3,2),(.6,4),(.9,6)):
    L=[tri(side,steps) for _ in range(8)];t={k:[] for k in "ABCD"}
    for pts,ex in L:
        r=regs(S,pts);fp=pts.copy();h=np.linalg.norm(pts[:,:3],axis=1)[:,None];fp[:,:3]=pts[:,:3]/h*np.arccos(pts[:,3:]);fp[:,3]=0
        t["A"].append(loop(cho(F),regs(F,fp))[0]/ex);t["B"].append(loop(geo(S),r)[0]/ex);t["C"].append(loop(cho(S),r)[0]/ex)
    print(f"side {side}: area*K {L[0][1]:.4f}; nodes per region {np.mean([len(x) for x in r]):.0f}; "+"; ".join(f"{k} {np.mean(t[k]):.4f} (sd {np.std(t[k]):.4f})" for k in "ABC"),flush=True)
print("link error, side 0.6")
for eps in(1e-4,1e-3,3e-3,1e-2,3e-2):
    o={k:[] for k in "ABC"}
    for pts,ex in[tri(.6,4) for _ in range(8)]:
        r=regs(S,pts);fp=pts.copy();h=np.linalg.norm(pts[:,:3],axis=1)[:,None];fp[:,:3]=pts[:,:3]/h*np.arccos(pts[:,3:]);fp[:,3]=0
        o["A"].append(loop(sym(cho(F),eps),regs(F,fp))[0]/ex);o["B"].append(loop(sym(geo(S),eps),r)[0]/ex);o["C"].append(loop(sym(cho(S),eps),r)[0]/ex)
    print(f"error {eps/rho:.4f} of region size: "+"; ".join(f"{k} {np.mean(o[k]):.3f} (sd {np.std(o[k]):.3f})" for k in "ABC"),flush=True)
# can one state per node reproduce the delays over the whole patch?
i=rng.choice(n,500,replace=False)
for nm,f in(("B delays",geo(S)),("C delays, every pair linked directly",cho(S))):
    D=f(i,i);u=np.triu_indices(500,1)
    for k in(3,4,6,9):
        X=mds(D,k)[0];E=np.linalg.norm(X[:,None]-X[None],axis=2);print(f"{nm}: one state per node with {k} numbers, rms relative miss {np.sqrt(np.mean((E[u]/D[u]-1)**2)):.1e}")
