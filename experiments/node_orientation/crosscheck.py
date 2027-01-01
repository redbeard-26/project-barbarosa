"""B-TEST-004-50, cross-check: region/loop readout on unit-curvature space. Same nodes, two sets of delays: option E's links, and exact distances.
'relayed' = earliest arrival through links no longer than `cut`, as in EmergentSpace.echo."""
import numpy as np
from core import *
from curvature_options import loop
def relay(D,cut):
    A=np.where(D<=cut,D,np.inf);np.fill_diagonal(A,0)
    for _ in range(4):
        A=np.min([np.min(A[:,None,:]+A[None,:,:],2)] ,0) if len(A)<=400 else A
    return A
th=lambda l:.5*np.arccos(np.sin(l)/l)
for side in(.3,.6):
    out=[]
    for seed in range(8):
        r=np.random.default_rng(seed);c=np.array([1.2,0,0])+side*np.array([[0,0,0],[0,1,0],[0,.5,.866]]);c-=np.array([0,side/2,side*.289])
        b=side*.9;k=np.repeat(c,130,0);v=r.normal(size=k.shape);p=k+b*v/np.linalg.norm(v,axis=1)[:,None]*r.random(len(k))[:,None]**(1/3)
        l=np.linalg.norm(p,axis=1);X=np.c_[np.cos(l),np.sin(l)[:,None]*p/l[:,None]];G=np.arccos(np.clip(X@X.T,-1,1));np.fill_diagonal(G,0)
        U=hedgehog(th)(p);D=delay(p[:,None],U[:,None],p[None],U[None])
        L=np.linalg.norm(c,axis=1);C=np.c_[np.cos(L),np.sin(L)[:,None]*c/L[:,None]]
        a=np.arccos(np.clip([C[1]@C[2],C[0]@C[2],C[0]@C[1]],-1,1));s=a.sum()/2
        ar=4*np.arctan(np.sqrt(np.tan(s/2)*np.prod(np.tan((s-a)/2))))
        reg=[np.argsort(np.arccos(np.clip(X@q,-1,1)))[:150] for q in C]
        t=lambda M:loop(lambda i,j:M[np.ix_(i,j)],reg)[0]/ar
        iu=np.triu_indices(len(p),1);out.append([t(G),t(D),t(relay(D,.5*side)),t(relay(G,.5*side)),np.max(abs(D/np.where(G>0,G,1)-1)[iu])])
    o=np.array(out);print('side',side,'| exact distances mean %.3f range %.2f-%.2f'%(o[:,0].mean(),o[:,0].min(),o[:,0].max()),'| E direct mean %.3f range %.2f-%.2f'%(o[:,1].mean(),o[:,1].min(),o[:,1].max()),'| E relayed mean %.3f range %.2f-%.2f'%(o[:,2].mean(),o[:,2].min(),o[:,2].max()),'| exact relayed mean %.3f range %.2f-%.2f'%(o[:,3].mean(),o[:,3].min(),o[:,3].max()),'| largest delay error, direct %.4f'%o[:,4].max())
