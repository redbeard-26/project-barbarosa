"""Small network, full solve, nothing assumed about the form of the answer.
1. Do the node rule and the link rule fix the twist and clock rates uniquely?
2. Does 'least squared twist' plus the node rule, with no clock rates, give the same curvature?
3. Two equal masses seen at right angles."""
from gridless_twist import *
import scipy.linalg as la
n=int(sys.argv[1]);seed=int(sys.argv[2]);rng=np.random.default_rng(seed)
X=network("even",n,rng);E,L,H,inc,turn,ve=build(X);R=np.linalg.norm(X,axis=1)
i=np.where(R<.85)[0];ie=np.where((R[E]<.85).any(1))[0]          # free nodes, and links touching a free node
Hd=H[ie][:,ie].toarray();B=(inc[i][:,ie]@sp.diags(L[ie])).toarray()/2
s=i[np.argmin(R[i])];m=np.zeros(len(i));m[i==s]=1;ni=len(i);ne=len(ie);I2=inc[i][:,ie].toarray()
sc=np.median(L)
# unknowns: dL on links, n on nodes; twist d = H dL
A=np.block([[B@Hd,np.zeros((ni,ni))],[Hd*sc,Hd@np.diag(L[ie])@I2.T/2*sc]]);b=np.r_[8*np.pi*m,np.zeros(ne)]
u,sv,vt=la.svd(A,full_matrices=False);k=(sv>1e-9*sv[0]).sum();x=vt[:k].T@(u[:,:k].T@b/sv[:k]);free=vt[k:].T
sH=la.svdvals(Hd);print(f"links {ne}, free nodes {ni}; length changes that make no twist {(sH<1e-9*sH[0]).sum()}, relabelings of free nodes {3*ni}")
print(f"undetermined combinations {ne+ni-k}; residual {abs(A@x-b).max():.1e}; largest twist in them {abs(Hd@free[:ne]).max()*sc:.1e}; largest clock change in them {abs(free[ne:]).max():.1e}")
d1=Hd@x[:ne];nn=x[ne:]
def read(d,c0,axes,lo,hi):
    c=(X[E[ie][:,0]]+X[E[ie][:,1]])/2-c0;rc=np.linalg.norm(c,axis=1);t=(X[E[ie][:,0]]-X[E[ie][:,1]])/L[ie][:,None]
    q=(rc>lo)&(rc<hi);u=((t*c).sum(1)/rc)**2;V=4*np.pi*np.log(hi/lo)
    return (d*L[ie]*u)[q].sum()/V,(d*L[ie]*(1-u)/2)[q].sum()/V
r=np.linalg.norm(X[i]-X[s],axis=1);w=(r>.2)&(r<.65)
print("GR                       across 2, along -1, clock 1")
print("node + link rules        across %.2f, along %.2f, clock %.3f"%(*read(d1,X[s],0,.25,.6),-np.linalg.lstsq(np.c_[np.ones(w.sum()),1/r[w]],nn[w],rcond=None)[0][1]))
# least squared twist subject to node rule
for nm,wt in(("every link equal",np.ones(ne)),("by length/area",L[ie]**2/(3*ve[ie]))):
    Z=la.null_space(B@Hd,rcond=1e-10);x0=la.lstsq(B@Hd,8*np.pi*m)[0];W=np.sqrt(wt)[:,None]*Hd
    y=la.lstsq(W@Z,-W@x0)[0];d=Hd@(x0+Z@y)
    print(f"least squared twist, {nm}: across %.2f, along %.2f; node rule error {abs(B@d-8*np.pi*m).max():.1e}"%read(d,X[s],0,.25,.6))
