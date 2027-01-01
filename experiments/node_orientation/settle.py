"""B-TEST-004-52: the lining-up rule on even and clumped networks. Mass = nodes within 1 of the centre, held tilted; far nodes held at the
common orientation. Small tilts, so the rule (least total squared difference of orientation over links) is a linear solve.
Two ways of holding: every mass node tilted the same way, or tilted according to direction from the centre."""
import numpy as np
from core import S
def net(seed,clump,N=3000,R=10.):
    r=np.random.default_rng(seed);x=r.normal(size=(N,3));x*=(R*r.random(N)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    if clump:
        c=x[:60];k=r.integers(0,60,N);x=np.where((r.random(N)<.5)[:,None],c[k]+1.2*r.normal(size=(N,3)),x);x=x[np.linalg.norm(x,axis=1)<R]
    n=r.normal(size=(12,3));return np.concatenate([.9*n/np.linalg.norm(n,axis=1)[:,None],x])
def fit(r,y,n0): # y = A (r^-n - edge term); power by scan. n0: growing solution power
    b=min((np.linalg.lstsq(np.c_[r**-n,r**n0],y,rcond=None)[1][0],n) for n in np.arange(.2,4,.05));return b[1]
for clump in(False,True):
    for seed in range(4):
        p=net(seed,clump);r=np.linalg.norm(p,axis=1);d=np.linalg.norm(p[:,None]-p[None],axis=-1)
        g=np.exp(-.5*(d/.8)**2)*(d<2.4);np.fill_diagonal(g,0);L=np.diag(g.sum(1))-g
        fx=(r<1)|(r>9);fr=~fx;th=.3
        uni=np.broadcast_to(np.eye(2)*1j*th,(len(p),2,2)).copy();hed=1j*th*np.einsum('ia,abc->ibc',p/r[:,None],S)
        out=[]
        for nm,Z0,n0 in(('same way',uni,0),('by direction',hed,1)):
            Z=Z0*(r<1)[:,None,None];Z=Z.reshape(len(p),4).astype(complex)
            Z[fr]=np.linalg.solve(L[np.ix_(fr,fr)],g[np.ix_(fr,fx)]@Z[fx]);Z=Z.reshape(-1,2,2)
            a=np.sqrt(np.sum(abs(Z)**2,(1,2))/2) if n0==0 else np.einsum('iab,iab->i',Z,(1j*np.einsum('ia,abc->ibc',p/r[:,None],S)).conj()).real/2
            q=(r>1.5)&(r<8);V=np.concatenate([np.broadcast_to(np.eye(2)+0j,Z.shape),Z],1);u,_,v=np.linalg.svd(V,full_matrices=False);U=u@v
            rng=np.random.default_rng(0);tw=[]
            for i in rng.choice(np.where((r>1)&(r<3))[0],60,replace=False):
                j,k=rng.choice(np.argsort(d[i])[1:12],2,replace=False)
                Q=lambda a,b:(lambda s:s[0]@s[2])(np.linalg.svd(U[a].conj().T@U[b]))
                W=Q(i,k)@Q(k,j)@Q(j,i);tw.append(np.linalg.norm(W/np.sqrt(np.linalg.det(W)+0j)*1-np.eye(2)) if np.trace(W).real>0 else np.nan)
            out.append('%s: tilt falls as r^-%.2f, largest triangle twist near mass %.1e'%(nm,fit(r[q],a[q],n0),np.nanmax(tw)))
        print('clumped' if clump else 'even',seed,len(p),'|',' | '.join(out))
