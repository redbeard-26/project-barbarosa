import numpy as np
from settling_twist import *
def mats(N):
    j=(N-1)/2;m=j-np.arange(N);Lp=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1).astype(complex)
    return [(Lp+Lp.T)/2,(Lp-Lp.T)/2j,np.diag(m).astype(complex)]
def make(N,n):
    L=mats(N)[:n];A=np.zeros((9,N,N),complex);P=A.copy()
    for k in range(n):A[2*k]=L[k]
    w=np.sqrt(-(np.einsum('aij,aji',F(A),A)/np.einsum('aij,aji',A,A)).real)
    for k in range(n):P[2*k+1]=w*L[k]
    return A,P,w
def go(a):
    N,n,eps=a;A,P,w=make(N,n);r=np.abs(F(A)+w*w*A).max();E=V(A)+(np.abs(P)**2).sum()/2
    J=np.einsum('aij,bji->ab',A,P).real;J=J-J.T;js=np.linalg.svd(J)[1][::2].sum()
    pert=eps*rand(9,N);gs=np.abs(sum(com(x,y) for x,y in zip(A,P))).max();A=A+pert
    e0=ext(A);dt=.005;f=F(A);hist=[];off=[]
    for k in range(16000):
        P=P+dt/2*f;A=A+dt*P;f=F(A);P=P+dt/2*f
        if k%400==0:hist.append(V(A));off.append(ext(A))
    off=np.array(off)
    return f"nodes {N}, {n} twist directions using {2*n} dims: balance {r:.0e} E/J^(4/3)={E/js**(4/3):.4f} nudge {eps}: twist range {min(hist)/hist[0]:.2f}-{max(hist)/hist[0]:.2f}; spread at end per dim {np.round(off[-1]/off[-1].sum(),3)}"
if __name__=="__main__":
    from multiprocessing import Pool
    with Pool(2) as p:
        for l in p.imap(go,[(N,n,1e-2) for N in(2,3) for n in(2,3)]):print(l,flush=True)
