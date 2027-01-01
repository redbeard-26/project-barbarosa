"""Option D without a grid. Input: which nodes form groups of four, and one length per link.
Frame changes sit between neighbouring groups; leftover twist is what remains on going around a shared link.
Unknowns: change of each link length, and each node's clock rate N = 1 + n (weak field, first order).
Rule at a node: half the sum of (link length x leftover twist) over its links = 8 pi G x mass.
Rule on a link (no stress): twist is balanced by the clock rates, H (dL + n_link L) = 0.
H[e, f] = change of the leftover twist at link e per change of length of link f, so twist = H dL.
Point positions make the starting network and label results. The solver does not use them."""
import numpy as np, sys, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import Delaunay
from scipy.optimize import curve_fit
PAIR=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)];OPP=[(2,3),(1,3),(1,2),(0,3),(0,2),(0,1)]
def angles(l):                         # six lengths of each group -> six dihedral angles
    q=l**2;D=np.zeros((len(l),4,4),l.dtype)
    for c,(i,j) in enumerate(PAIR): D[:,i,j]=D[:,j,i]=q[:,c]
    G=(D[:,0,1:,None]+D[:,0,None,1:]-D[:,1:,1:])/2;I=np.linalg.inv(G)
    P=np.vstack([-np.ones(3),np.eye(3)]);g=P@I@P.T
    return np.stack([np.arccos(-g[:,k,m]/np.sqrt(g[:,k,k]*g[:,m,m])) for k,m in OPP],1)
def network(kind,n,rng):
    X=rng.normal(size=(n,3));X=X/np.linalg.norm(X,axis=1)[:,None]*rng.random((n,1))**(1/3)
    if kind=="clumped":                # half the nodes in 40 clumps
        m=n//2;c=X[rng.integers(0,n,40)]*.9;X[:m]=c[rng.integers(0,40,m)]+rng.normal(size=(m,3))*.06
        X=X[np.linalg.norm(X,axis=1)<1]
    return X
def build(X):
    T=Delaunay(X).simplices
    V=np.abs(np.linalg.det(X[T[:,1:]]-X[T[:,:1]]))/6;T=T[V>1e-13]
    E=np.sort(np.stack([T[:,list(p)] for p in PAIR],1).reshape(-1,2),1)
    E,inv=np.unique(E,axis=0,return_inverse=True);te=inv.reshape(-1,6);L=np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1)
    l=L[te];r,c,v=[],[],[]
    for a in range(6):
        z=l.astype(complex);h=1e-20;z[:,a]+=1j*h;d=-angles(z).imag/h
        for b in range(6): r.append(te[:,b]);c.append(te[:,a]);v.append(d[:,b])
    H=sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(len(E),)*2)
    turn=2*np.pi-np.bincount(te.ravel(),angles(l).ravel(),len(E))
    inc=sp.csr_matrix((np.ones(2*len(E)),(E.T.ravel(),np.tile(np.arange(len(E)),2))),shape=(len(X),len(E)))
    ve=np.bincount(te.ravel(),np.repeat(V[V>1e-13]/6,6),len(E))   # volume share of each link
    return E,L,H,inc,turn,ve
