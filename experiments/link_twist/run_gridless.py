from gridless_twist import *
n=int(sys.argv[1]);kind=sys.argv[2];seed=int(sys.argv[3]);rng=np.random.default_rng(seed)
X=network(kind,n,rng);E,L,H,inc,turn,_=build(X);R=np.linalg.norm(X,axis=1);inside=R<.88
ie=inside[E].all(1)
print(f"{kind} seed {seed}: nodes {len(X)}, links {len(E)}; no mass: largest twist {abs(turn[ie]).max():.1e}; asymmetry of H {abs(H-H.T).max()/abs(H).max():.1e}; H.L {abs(H@L)[ie].max()/abs(H).max():.1e}")
DL=sp.diags(L);M=-H@DL@inc.T/2            # twist produced by clock rates n
ops={"length-weighted twist":inc@DL@M/2,"plain twist":inc@M/2,
     "equal spreading over links":sp.diags(np.asarray((inc@inc.T).sum(1)).ravel())-inc@inc.T}
i=np.where(inside)[0];src=i[np.argsort(R[i])[:8]];f=lambda r,a,b,p:a-b*r**-p
for nm,A in ops.items():
    lu=sl.splu(A[i][:,i].tocsc());G=[];P=[];K=[]
    for s in src:
        b=np.zeros(len(X));b[s]=8*np.pi;nn=np.zeros(len(X));nn[i]=lu.solve(b[i])
        r=np.linalg.norm(X-X[s],axis=1);w=(r>.2)&(r<.65)
        G.append(-np.linalg.lstsq(np.c_[np.ones(w.sum()),1/r[w]],nn[w],rcond=None)[0][1])
        try: P.append(curve_fit(f,r[w],nn[w],p0=(1,G[-1],1),maxfev=5000)[0][2])
        except Exception: P.append(np.nan)
        if nm[0]=="l":
            d=M@nn;c=(X[E[:,0]]+X[E[:,1]])/2-X[s];rc=np.linalg.norm(c,axis=1);t=(X[E[:,0]]-X[E[:,1]])/L[:,None]
            u=((t*c).sum(1)/rc)**2;q=(rc>.2)&(rc<.6);Vol=4*np.pi*np.log(3)   # integral of 1/r^3
            K.append([(d*L*u)[q].sum()/Vol,(d*L*(1-u)/2)[q].sum()/Vol])
    G=np.array(G);print(f"  {nm}: strength mean {G.mean():.3f}, spread between 8 masses {G.std()/abs(G.mean()):.3f}; fall-off power {np.nanmean(P):.2f} +- {np.nanstd(P):.2f}")
    if K: K=np.array(K);print(f"    curvature across {K[:,0].mean():.3f}+-{K[:,0].std():.3f} (GR 2), along {K[:,1].mean():.3f}+-{K[:,1].std():.3f} (GR -1)")
