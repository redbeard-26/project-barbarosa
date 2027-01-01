"""Weak field. usage: weak.py kind n seed. Mass 1 (G=1) at node 0, outer nodes: rate change 0, outer lengths fixed."""
import sys;from regge import *
kind,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
P,k=points(n,kind,seed);net=Net(P,k);l=net.l;m=M(net,l)
L=sp.diags(l);A=net.A;r=np.linalg.norm(P,axis=1)
sym=abs(m-m.T).max()/abs(m).max();scale=abs(m@l)[~net.edge_out].max()
K=(A.T@L@m@L@A).tocsc()          # sum_{links at i} half l x gap = -K nu
inn=np.where(~net.node_out)[0]
lin=K@(P@[1.,2,-1]);loc=abs(K)@abs(P@[1.,2,-1])
print(f"{kind} n={net.n} links={len(l)} seed={seed}: links/node {2*len(l)/net.n:.1f}; M symmetric {sym:.1e}; all lengths scaled leaves gaps {scale:.1e}; straight-line rate change balances to {(abs(lin)/loc)[inn].max():.1e}")
b=np.zeros(net.n);b[0]=8*np.pi
# length equation gives dl = -nu l (up to flat relabelling), so gap = -M L A nu and  -K nu = 8 pi mass
nu=np.zeros(net.n);nu[inn]=sla.spsolve(-K[inn][:,inn],b[inn])
def report(nm,nu,amp=True):
    s=inn[(r[inn]>.15)&(r[inn]<.75)];
    gr=-(1/r[s]-1)
    best=None
    for p in np.arange(.2,3.01,.02):
        X=np.c_[r[s]**-p,np.ones(len(s))];c,res,*_=np.linalg.lstsq(X,nu[s],rcond=None)
        if best is None or res[0]<best[0]:best=(res[0],p,c)
    a=(nu[s]@gr)/(gr@gr);sc=np.sqrt(np.mean((nu[s]/a-gr)**2)/np.mean(gr**2))
    print(f"  {nm}: power of r {best[1]:.2f} (GR 1); "+(f"size {a:.3f} of GR; " if amp else "")+f"scatter about 1/r {100*sc:.1f}%")
report("rule on delays",nu)
lu=sla.splu(-K[inn][:,inn],permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0,options=dict(SymmetricMode=True));neg=int((lu.U.diagonal()<0).sum()) if (lu.perm_r==lu.perm_c).all() else -1
print(f"  negative directions of node equation: {neg} of {len(inn)}")
E=net.E;w=np.ones(len(E));W=sp.csr_matrix((np.r_[w,w],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(net.n,)*2)
G=(sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc();x=np.zeros(net.n);x[inn]=-sla.spsolve(G[inn][:,inn],b[inn]);report("equal spreading over links, for comparison",x,False)
# curvature of space from gap angles
g=-(m@(l*(A@nu)));t=P[E[:,1]]-P[E[:,0]];t/=np.linalg.norm(t,axis=1)[:,None]
mid=(P[E[:,1]]+P[E[:,0]])/2;rm=np.linalg.norm(mid,axis=1);c2=((t*mid).sum(1)/rm)**2
for lo,hi in((.2,.35),(.35,.55),(.2,.6)):
    q=(rm>lo)&(rm<hi)&~net.edge_out;I=4*np.pi*np.log(hi/lo)
    ac=(g*l*c2)[q].sum()/I;al=(g*l*(1-c2)/2)[q].sum()/I
    print(f"  space curvature, shell {lo}-{hi}: across {ac:.3f}, along {al:.3f} (GR 2, -1)")
