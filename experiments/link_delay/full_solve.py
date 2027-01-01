"""Beyond weak field: solve the full rule for all lengths and rates together (no split into conformal parts).
usage: full_solve.py kind n seed CUT MASS. Directions weaker than CUT are left alone: 1e-9 keeps nearly
all of them, 1e-5 leaves out flat relabelling. Checks (1) the delays follow from the rule from a scrambled start;
(2) the second-order part of the clock slowing. GR: N = 1 - U + U^2/2 with U = GM/r in the labels used here."""
import sys;from regge import *;import scipy.linalg as la
kind,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);rng=np.random.default_rng(99+seed)
P,k=points(n,kind,seed);net=Net(P,k);l0=net.l;A=net.A.toarray();ne=len(l0);r=np.linalg.norm(P,axis=1)
ei=np.where(~net.edge_out)[0];ni=np.where(~net.node_out)[0]
def d2(l,w):       # d(M w)/dl at fixed w
    L=l[net.TE];W=w[net.TE];H=np.empty((len(L),6,6))
    for q in range(6):
        h=1e-5*L[:,q];a=L.copy();b=L.copy();a[:,q]+=h;b[:,q]-=h
        H[:,:,q]=-(np.einsum('tpq,tp->tq',dangle(a),W)-np.einsum('tpq,tp->tq',dangle(b),W))/(2*h)[:,None]
    i=np.repeat(net.TE,6,1).ravel();j=np.tile(net.TE,(1,6)).ravel();return sp.csr_matrix((H.ravel(),(i,j)),(ne,ne)).toarray()
def F(l,N,m):
    g=gaps(net,l);mm=M(net,l);nb=A@N;b=np.zeros(net.n);b[0]=8*np.pi*m
    return np.r_[(nb*g+mm@(nb*l))[ei],(A.T@(l*g)-b)[ni]],g,mm.toarray(),nb
def solve(m,l,N,it=12,show=False):
    l=l.copy();N=N.copy();best=np.inf
    for s in range(it):
        f,g,mm,nb=F(l,N,m);e=abs(f).max()
        if show:print(f"    step {s}: largest imbalance {e:.1e}")
        if e<1e-11 or (s>3 and e>best/1.5):break
        best=min(best,e);J11=nb[:,None]*mm+d2(l,nb*l)+mm*nb
        J12=g[:,None]*A+mm@(l[:,None]*A);J=np.block([[J11[np.ix_(ei,ei)],J12[np.ix_(ei,ni)]],[J12[np.ix_(ei,ni)].T,np.zeros((len(ni),)*2)]])
        x=la.lstsq(J,-f,cond=CUT,lapack_driver='gelsd')[0]
        l[ei]+=x[:len(ei)];N[ni]+=x[len(ei):]
    return l,N,e
CUT=float(sys.argv[4])
print(f"{kind} n={net.n} links={ne} seed={seed}")
mm=M(net,l0).toarray()[np.ix_(ei,ei)];w=la.eigvalsh(mm);t=1e-9*abs(w).max()
print(f"  rule's second-order form on lengths: {(w>t).sum()} up, {(w<-t).sum()} down, {(abs(w)<=t).sum()} flat; free links {len(ei)}, free nodes {len(ni)} (3 x nodes = {3*len(ni)})")
h=float(sys.argv[5]);one=np.ones(net.n)
lp,Np,e1=solve(h,l0,one,show=True);lm,Nm,e2=solve(-h,l0,one)
n1=(Np-Nm)/2/h;n2=(Np+Nm-2)/2/h**2
s=ni[(r[ni]>.25)&(r[ni]<.8)];gr=-(1/r[s]-1)
print(f"  imbalance left {e1:.1e} {e2:.1e}; first order: size {(n1[s]@gr)/(gr@gr):.3f} of GR")
X=np.c_[n1[s]**2,n1[s]];c=np.linalg.lstsq(X,n2[s],rcond=None)[0];print(f"  second order of clock rate: {c[0]:.3f} (GR 0.5), leftover {np.std(n2[s]-X@c)/np.std(n2[s]):.3f}")
# delays: one-way light time on far clock = l/Nbar.  first-order change should be -2 nu l, up to flat relabelling
dl=(lp-lm)/2/h;nb=A@n1;G=M(net,l0);a=G@dl;b=-(G@(nb*l0));print(f"  stretch of space / clock slowing (GR 1): {(a[ei]@b[ei])/(b[ei]@b[ei]):.4f}")
for amp in(h,):
    ls=l0.copy();ls[ei]*=1+amp*rng.normal(size=len(ei));Ns=one.copy();Ns[ni]+=10*h*rng.normal(size=len(ni))
    lq,Nq,e=solve(h,ls,Ns);print(f"  scrambled start ({amp:g} in lengths, {10*h:g} in rates): imbalance left {e:.1e}; clock rates differ from first run by {abs(Nq-Np).max()/abs(Np-1).max():.1e} of the effect")
