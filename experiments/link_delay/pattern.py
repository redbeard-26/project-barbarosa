"""Does the result need the nearest-neighbour link pattern? Links chosen after warping the points, flat lengths from the unwarped ones.
usage: pattern.py n seed strength"""
import sys;from regge import *
import regge
n,seed,a=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]);P,k=points(n,"even",seed);r=np.linalg.norm(P,axis=1)
W=P+a*(1-r**2)[:,None]*np.c_[np.sin(3*P[:,1]),np.sin(3*P[:,2]),np.sin(3*P[:,0])]
T0=Delaunay(P).simplices;T=Delaunay(W).simplices
vol=lambda X,T:np.linalg.det(X[T[:,1:]]-X[T[:,:1]])
s=vol(P,T)*np.sign(vol(W,T));bad=(s<=0).sum()
net=Net(W,k);net.l=np.linalg.norm(P[net.E[:,0]]-P[net.E[:,1]],axis=1);l=net.l
same=len(set(map(tuple,np.sort(T0,1)))&set(map(tuple,np.sort(T,1))))/len(T)
g0=abs(gaps(net,l)[~net.edge_out]).max();m=M(net,l);L=sp.diags(l);K=(net.A.T@L@m@L@net.A).tocsc();inn=np.where(~net.node_out)[0]
b=np.zeros(net.n);b[0]=8*np.pi;nu=np.zeros(net.n);nu[inn]=sla.spsolve(-K[inn][:,inn],b[inn])
q=inn[(r[inn]>.15)&(r[inn]<.75)];gr=-(1/r[q]-1);z=(nu[q]@gr)/(gr@gr)
print(f"warp {a}: tetrahedra shared with nearest-neighbour pattern {same:.2f}, turned inside out {bad}, largest starting gap {g0:.1e}; size {z:.3f} of GR, scatter {100*np.sqrt(np.mean((nu[q]/z-gr)**2)/np.mean(gr**2)):.1f}%")
