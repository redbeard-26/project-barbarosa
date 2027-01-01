"""B-TEST-004-51: same orientations, all states shifted by D along the line to the mass, sideways or diagonally.
Then the repaired form, where states live in a larger flat space."""
import numpy as np
from core import *
k=area(np.array([3.]))[0]**3/m
for nm,v in(('sideways',np.array([0,1.,0])),('toward mass line',np.array([1.,0,0])),('diagonal',np.array([1.,1,1])/3**.5)):
    for D in(-30,-10,-3,-1,0,1,3,10,30):
        f=lambda p:(p+D*v,hedgehog(thm)(p));print(nm,'D',D,np.round(sectional(f,np.array([3.,0,0]))*k,2))
# Repaired form: states live in a larger flat space and orientation = the three directions the node's neighbours span
def sheet(p,h): return np.concatenate([p,h(p)[:,None]],1)
def frame(p,h,d=1e-4):
    J=np.stack([(sheet(p+d*e,h)-sheet(p-d*e,h))/(2*d) for e in np.eye(3)],-1);u,_,v=np.linalg.svd(J,full_matrices=False);return u@v
K=.04;h=lambda p:np.sqrt(1/K-np.sum(p**2,1))
for s in(.6,.3,.1):
    c=np.array([1.,.5,0])+s*np.array([[0,0,0],[1,0,0],[.5,.866,0]]);Y=sheet(c,h);F=frame(c,h)
    T=lambda j,i:(lambda M:(lambda u,_,v:u@v)(*np.linalg.svd(M)))(F[j].T@F[i])
    W=T(0,2)@T(2,1)@T(1,0);ang=np.arccos(min(1,(np.trace(W)-1)/2))
    L=np.linalg.norm(Y[[1,2,0]]-Y,axis=1);q=L.sum()/2;ar=np.sqrt(q*np.prod(q-L))
    dl=[np.linalg.norm(Y[j]-Y[i]) for j,i in((0,1),(1,2))];d2=[np.linalg.norm((Y[j]+7)-(Y[i]+7)) for j,i in((0,1),(1,2))]
    print('triangle side',s,'orientation turn/(K area) %.4f'%(ang/(K*ar)),'delay change under shift %.1e'%max(abs(np.array(dl)-d2)))
