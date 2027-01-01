"""Curvature in a small region at the corner point of a right angle to two equal masses."""
from gridless_twist import *
out=[]
for seed in range(int(sys.argv[1]),int(sys.argv[1])+3):
    rng=np.random.default_rng(seed);X=network("even",12000,rng);a=.45;ctr=np.zeros(3);pos=[np.array([a,0,0]),np.array([0,a,0])]
    E,L,H,inc,_,_=build(X);R=np.linalg.norm(X,axis=1);i=np.where(R<.93)[0];M=-H@sp.diags(L)@inc.T/2;A=(inc@sp.diags(L)@M/2)[i][:,i]
    b=np.zeros(len(X))
    for p in pos: b[i[np.argmin(np.linalg.norm(X[i]-p,axis=1))]]+=8*np.pi
    nn=np.zeros(len(X));nn[i]=sl.spsolve(A.tocsc(),b[i]);d=M@nn
    c=(X[E[:,0]]+X[E[:,1]])/2;w=np.maximum(1-(np.linalg.norm(c,axis=1)/.3)**2,0)**2;t=(X[E[:,0]]-X[E[:,1]])/L[:,None];V=4*np.pi*.3**3*8/105
    out.append([(w*d*L*t[:,k]**2).sum()/V*a**3 for k in range(3)])
print("two masses at right angles, curvature about the three axes, GR 1, 1, -2:");print(np.round(out,2));print("mean",np.round(np.mean(out,0),2),"sd",np.round(np.std(out,0),2))
