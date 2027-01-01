"""Option B engine. Variables: one length per link and one clock rate per node (equivalently the two
echoes of each link, echo read at i = 2 l_ij N_i / mean(N_i,N_j)).
Rule: the sum over links of  (mean rate) x (length) x (gap angle around the link), minus
8 pi x sum of (mass x rate), does not change under small changes of any length or rate.
Gap angle = 2 pi minus the angles that the link's tetrahedra make around it; angles use lengths only.
Positions serve only to choose which nodes link and to supply flat starting lengths."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.spatial import Delaunay
PAIRS=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def points(n,kind,seed,shell=None):
    rng=np.random.default_rng(seed);R=1.
    k=shell or int(4*n**(2/3))
    i=np.arange(k)+.5;ph=np.arccos(1-2*i/k);th=np.pi*(1+5**.5)*i
    S=np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
    def ball(m):
        v=rng.normal(size=(m,3));return v/np.linalg.norm(v,axis=1)[:,None]*rng.random((m,1))**(1/3)*.95
    if kind=="even": P=ball(n)
    elif kind=="regular":   # jittered body-centred pattern: no nearly flat tetrahedra
        a=(8.4*.95**3/n)**(1/3);g=np.arange(-40,41)*a;G=np.stack(np.meshgrid(g,g,g),-1).reshape(-1,3)
        P=np.r_[G,G+a/2]+.06*a*rng.normal(size=(2*len(G),3));r=np.linalg.norm(P,axis=1);P=P[np.argsort(r)];P=P[:(r<.95-.3*a).sum()]
    else:            # most nodes in tight clumps
        c=ball(25)*.9;m=int(.8*n);P=np.r_[c[rng.integers(0,25,m)]+.07*rng.normal(size=(m,3)),ball(n-m)]
        r=np.linalg.norm(P,axis=1);P=P[r<.95]
    P[0]=0
    return np.r_[P,S],len(P)
class Net:
    def __init__(s,P,ninner):
        T=Delaunay(P).simplices
        s.P=P;s.n=len(P);s.T=T
        e=np.sort(np.stack([T[:,p] for p in PAIRS],1).reshape(-1,2),1)
        s.E,inv=np.unique(e,axis=0,return_inverse=True);s.TE=inv.reshape(-1,6)
        F=np.sort(np.concatenate([T[:,[a for a in range(4) if a!=b]] for b in range(4)]),1)
        f,c=np.unique(F,axis=0,return_counts=True);f=f[c==1]
        he=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[0,2]],f[:,[1,2]]]),1),axis=0)
        key=lambda a:a[:,0]*s.n+a[:,1]
        s.edge_out=np.isin(key(s.E),key(he));s.node_out=np.zeros(s.n,bool);s.node_out[f]=True
        s.l=np.linalg.norm(P[s.E[:,0]]-P[s.E[:,1]],axis=1)
        m=len(s.E);s.A=sp.csr_matrix((np.full(2*m,.5),(np.r_[np.arange(m),np.arange(m)],s.E.T.ravel())),(m,s.n))
def dihedral(L):      # L (...,6) lengths in PAIRS order -> angle at each link; works for complex input
    q=L**2;D=lambda a,b:q[...,PAIRS.index((min(a,b),max(a,b)))]
    out=[]
    for a,b in PAIRS:
        c,d=[x for x in range(4) if x not in(a,b)]
        # dot products from a
        bb=D(a,b);cc=D(a,c);dd=D(a,d);bc=(bb+cc-D(b,c))/2;bd=(bb+dd-D(b,d))/2;cd=(cc+dd-D(c,d))/2
        x=cd-bc*bd/bb;y=(cc-bc**2/bb)*(dd-bd**2/bb)
        out.append(np.arccos(x/np.sqrt(y)))
    return np.stack(out,-1)
def dangle(L,h=1e-30):   # d angle_p / d length_q, exact by complex step
    J=np.empty(L.shape+(6,))
    for q in range(6):
        Z=L.astype(complex);Z[...,q]+=1j*h;J[...,q]=dihedral(Z).imag/h
    return J
def gaps(net,l):
    s=np.bincount(net.TE.ravel(),dihedral(l[net.TE]).ravel(),len(l))
    return np.where(net.edge_out,np.pi,2*np.pi)-s
def M(net,l):            # d gap_e / d length_f, symmetric
    J=dangle(l[net.TE]);i=np.repeat(net.TE,6,1).ravel();j=np.tile(net.TE,(1,6)).ravel()
    return sp.csr_matrix((-J.ravel(),(i,j)),(len(l),)*2)
