"""Links that are 2x2 quaternion matrices (6 internal dimensions) plus two-component halves.
Halves contribute a complex determinant. Sample with its size, then weight by its phase."""
import numpy as np
from multiprocessing import Pool
s=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
G=[np.kron(s[1],s[k]) for k in(1,2,3)]+[np.kron(s[2],s[0]),np.kron(s[3],s[0]),1j*np.eye(4)]; G=np.array(G)
def basis(N):
    b=[]
    for i in range(N):
        for j in range(i):
            m=np.zeros((N,N),complex);m[i,j]=m[j,i]=1;b.append(m/2**.5)
            m=np.zeros((N,N),complex);m[i,j]=1j;m[j,i]=-1j;b.append(m/2**.5)
    for k in range(1,N):
        d=np.zeros(N);d[:k]=1;d[k]=-k;b.append(np.diag(d/np.sqrt(k*(k+1))).astype(complex))
    return np.array(b)
def go(a):
    N,seed,ch,st=a;rng=np.random.default_rng(seed);T=basis(N);n=len(T)
    f=np.einsum('aij,bjk,cki->abc',T,T,T);f=(-1j*(f-f.transpose(1,0,2))).real   # [Ta,Tb]=i f Tc
    M0=np.einsum('dxy,ibc->dixbyc',G,1j*f.transpose(0,1,2)).reshape(6,n,4*n,4*n)
    def lw(x):
        c=np.einsum('hai,hbj,ijk->habk',x,x,f,optimize=True)
        S=N*.25*(c**2).sum((1,2,3)); sg,l=np.linalg.slogdet(np.einsum('hdi,dixy->hxy',x,M0,optimize=True)); return l-S,sg
    x=rng.normal(size=(ch,6,n))*.6;w,sg=lw(x);e=.12;L=[];P=[]
    for k in range(st):
        y=x+e*rng.normal(size=x.shape)*(rng.random((ch,6,1))<.5)
        w2,s2=lw(y);ok=np.log(rng.random(ch))<w2-w
        x[ok]=y[ok];w[ok]=w2[ok];sg[ok]=s2[ok]
        if k<st//4:e*=np.exp(.05*(ok.mean()-.3))
        elif k%5==0:L.append(np.linalg.eigvalsh(np.einsum('hai,hbi->hab',x,x))[:,::-1]/N);P.append(sg.real.copy())
    return N,np.concatenate(L),np.concatenate(P)
if __name__=="__main__":
    import sys
    N,ch,st=map(int,sys.argv[1:])
    with Pool(2) as p:R=p.map(go,[(N,i,ch,st) for i in range(2)])
    B=[]
    for tag,wt in(("size only",lambda c:np.ones_like(c)),("with phase",lambda c:c)):
        q=[(wt(c)[:,None]*l).sum(0)/wt(c).sum() for _,l0,c0 in R for l,c in zip(np.array_split(l0,2),np.array_split(c0,2))]
        L=np.concatenate([r[1] for r in R]);C=wt(np.concatenate([r[2] for r in R]));m=(C[:,None]*L).sum(0)/C.sum()
        print(f"nodes {N} {tag}: spread",np.round(m,3),"+/-",np.round(np.std(q,0)/2,3),"mean weight %.3f"%C.mean(),flush=True)
