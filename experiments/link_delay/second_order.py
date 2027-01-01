"""Second order in the empty shell 0.35 < r < 1 around a mass. Values inside and at the edge are set from GR
(isotropic labels: lengths l0 f_i f_j, f = 1 + y/2, rate (1 - y/2)/(1 + y/2), y = GM(1/r - 1)). The rule fills the shell.
Fit: second-order rate = c y^2 + const y + const. GR c = 0.5. usage: second_order.py kind n seed"""
import sys;from regge import *
kind,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
P,k=points(n,kind,seed);net=Net(P,k);l0=net.l;A=net.A;ne=len(l0);r=np.linalg.norm(P,axis=1);E=net.E
fix=net.node_out|(r<.35);ef=net.edge_out|(fix[E[:,0]]&fix[E[:,1]])
ei=np.where(~ef)[0];ni=np.where(~fix)[0];nE,nN=len(ei),len(ni);y=1/np.maximum(r,.15)-1
m0=M(net,l0);J11=m0[ei][:,ei];J12=(m0@sp.diags(l0)@A)[ei][:,ni]
def F(l,N):
    g=gaps(net,l);nb=A@N;return np.r_[(nb*g+M(net,l)@(nb*l))[ei],(A.T@(l*g))[ni]]
u=(P[E[:,1]]-P[E[:,0]])/l0[:,None];pos=-np.ones(net.n,int);pos[ni]=np.arange(nN)
i,j,v=[],[],[]
for s,c in((-1,0),(1,1)):
    q=pos[E[ei,c]];w=np.where(q>=0)[0]
    for a in range(3):i+=list(w);j+=list(3*q[w]+a);v+=list(s*u[ei[w],a])
D=sp.csr_matrix((v,(i,j)),(nE,3*nN))
Z=sp.bmat([[J11+10*D@D.T,J12],[J12.T,None]]).tocsc();lu=sla.splu(Z)
sol=lambda f:(lambda x:x+lu.solve(f-Z@x))(lu.solve(f))
K=(A.T@sp.diags(l0)@m0@sp.diags(l0)@A).tocsr();fi=np.where(fix)[0]
v1=-y.copy();v1[ni]=-sla.spsolve(K[ni][:,ni].tocsc(),K[ni][:,fi]@v1[fi]);L1=-(A@v1)*l0
yb=y*fix;N2=.5*yb**2;L2=np.where(ef,y[E[:,0]]*y[E[:,1]]/4,0)*l0
h=1e-4;st=lambda h:F(l0+h*L1+h*h*L2,1+h*v1+h*h*N2)
f1=(st(h)-st(-h))/2/h;f2=(st(h)+st(-h)-2*st(0))/2/h**2
x=sol(-f2);v2=x[nE:]
w=sla.lsqr(D,f2[:nE],atol=1e-9,btol=1e-9,iter_lim=2000)[0]
mid=np.linalg.norm((P[E[ei,0]]+P[E[ei,1]])/2,axis=1)
Y=y[ni];X=np.c_[Y**2,Y,np.ones(nN)];q,*_=np.linalg.lstsq(X,v2,rcond=None);e=v2-X@q;cov=np.linalg.inv(X.T@X)*e.var()
print(f"{kind} nodes in shell {nN} seed {seed}: first-order imbalance {abs(f1).max():.0e}; c = {q[0]:.3f} +- {cov[0,0]**.5:.3f} (GR 0.5); error against GR y^2/2: {np.sqrt(np.mean((v2-Y**2/2)**2)/np.mean(Y**4/4)):.3f}; left over along relabelling {np.linalg.norm(D@w)/np.linalg.norm(f2[:nE]):.3f}")
