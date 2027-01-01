"""B-TEST-004-50: known curved spaces, and which falloffs of the tilt give the GR pattern."""
import numpy as np
from core import *
from curvature_options import loop
ax=np.eye(3)
def at(f,r,h=.1): return sectional(f,np.array([r,0,0]),h=h)   # across, along, along
print('constant curvature K=0.04: cos(2 tilt)=sin(.2 l)/(.2 l)')
th=lambda l:.5*np.arccos(np.sin(.2*l)/(.2*l));f=lambda p:(p,hedgehog(th)(p))
for r in(1.,2.,4.): print('  r',r,'curvatures/K',np.round(at(f,r)/.04,4))
print('space around a mass, GM=.01: cos(2 tilt)=R(l)/l; units GM/R^3, GR = 2 -1 -1')
f=lambda p:(p,hedgehog(thm)(p))
for r in(3.,5.,8.): print('  r',r,'read',np.round(at(f,r)*area(np.array([r]))[0]**3/m,3),'tilt deg %.2f'%np.degrees(thm(np.array([r]))[0]))
print('region-and-loop readout at weak curvature, K=.04, centre r=2.5')
th=lambda l:.5*np.arccos(np.sin(.2*l)/(.2*l))
for seed in range(10):
    rng=np.random.default_rng(seed);s=.6;c=np.array([2.5,0,0])+s*np.array([[0,0,0],[0,1,0],[0,.5,.866]])
    p=c.mean(0)+(rng.random((420,3))-.5)*1.8;U=hedgehog(th)(p)
    D=delay(p[:,None],U[:,None],p[None],U[None])
    reg=[np.argsort(np.linalg.norm(p-k,axis=1))[:110] for k in c]
    print('  seed',seed,'echo turn/(K area) %.3f'%(loop(lambda i,j:D[np.ix_(i,j)],reg)[0]/(.04*s*s*.433)))
print('tilt falling as r^-n, tilt .1 at r=1: curvatures at r=3 and 6, and the power with which they fall')
for n in(.5,1.,2.):
    f=lambda p:(p,hedgehog(lambda l:.1*l**-n)(p));a,b=at(f,3.),at(f,6.)
    print('  n',n,'r=3',a,'r=6',b,'power',np.round(-np.log2(np.abs(b/a)),2))
print('rule on the square: 1-cos(2 tilt)=c/r exactly, c=.02')
f=lambda p:(p,hedgehog(lambda l:.5*np.arccos(1-.02/l))(p));print('  r=3',at(f,3.),' GR size at GM=.01: %.2e'%(.02/27))
