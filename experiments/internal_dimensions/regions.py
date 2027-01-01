"""Curvature of space from echoes alone, same readout as curvature_options.py. Cases:
  circle    option C with the internal circle, one mass at distance 1
  two       the same with two equal masses at right angles
  sheet     one extra static dimension, height A/r (every node pulled equally by its linked neighbours)"""
import sys
from curvature_options import *
case=sys.argv[1];seed=int(sys.argv[2]);rng=np.random.default_rng(seed);m=1e-4
c0=np.zeros(3);rho,side,steps=.1,.24,3;n=6000
P=rng.normal(size=(n,3));P=P/np.linalg.norm(P,axis=1)[:,None]*.34*rng.random((n,1))**(1/3)
M={'circle':[[1.,0,0]],'two':[[1.,0,0],[0,1.,0]],'sheet':[[1.,0,0]]}[case];M=[np.array(q) for q in M]
gx,gw=np.polynomial.legendre.leggauss(5);gx=(gx+1)/2;gw=gw/2
def local(X,u):                       # half echo over a short link, on the local clock, per unit length; null rule solved exactly
    v2=[];c=[]
    for q in M:
        d=X-q;r=np.linalg.norm(d,axis=-1);v2.append(2*m/r);c.append((d*u).sum(-1)/r)
    a=1-sum(v2);b=sum(v*k for v,k in zip(v2,c));e=1+sum(v*k*k for v,k in zip(v2,c));s=np.sqrt(b*b+a*e)
    return ((b+s)/a+(-b+s)/a)/2*np.sqrt(a)
def circ(a,b):
    d=P[a][:,None]-P[b][None];L=np.linalg.norm(d,axis=2);u=d/np.maximum(L,1e-12)[...,None]
    return L*sum(w*local(P[b][None]+s*d,u) for s,w in zip(gx,gw))
h=np.sqrt(2*m)/np.linalg.norm(P-M[0],axis=1);X4=np.c_[P,h]
def sheet(a,b): return np.linalg.norm(X4[a][:,None]-X4[b][None],axis=2)
ball=lambda a,b:(lambda d,L:L*sum(w*(1-m/4*((P[b][None]+s*d)**2).sum(2)) for s,w in zip(gx,gw)))(P[a][:,None]-P[b][None],np.linalg.norm(P[a][:,None]-P[b][None],axis=2))
E=np.eye(3)
def signed(dist,e1,e2,ph):
    t=ph+2*np.pi*np.arange(3)/3;V=[side/3**.5*(np.cos(x)*e1+np.sin(x)*e2) for x in t]
    pts=np.array([V[i]+(V[(i+1)%3]-V[i])*s/steps for i in range(3) for s in range(steps)])
    reg=[np.where(np.linalg.norm(P-p,axis=1)<rho)[0] for p in pts];_,W,ch=loop(dist,reg)
    Q=turn(ch[0],P[reg[0]]);A=Q.T@(W-W.T)/2@Q;return e1@A@e2/(m*3**.5/4*side**2)
sg=np.sign(signed(ball,E[1],E[2],0));f=sheet if case=='sheet' else circ
k=[sg*np.mean([signed(f,a,b,ph) for ph in(0,.5,1.)]) for a,b in((E[1],E[2]),(E[0],E[1]),(E[0],E[2]))]
want={'circle':'2 -1 -1','two':'1 -2 1','sheet':'2 -4 -4 from the sheet formula; GR 2 -1 -1'}[case]
print(f"{case} seed {seed}: curvature in planes yz {k[0]:.3f}, xy {k[1]:.3f}, xz {k[2]:.3f}, total {sum(k):.3f} (expected {want})")
