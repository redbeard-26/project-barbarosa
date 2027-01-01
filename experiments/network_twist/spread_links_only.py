"""Do all internal dimensions spread equally? Sampling exp(-twist) with no direction favoured.
part A: links only.  part B: links + two-component spinor halves (6 internal dimensions, quaternion 2x2 matrices)."""
import numpy as np, sys, itertools
from multiprocessing import Pool
com=lambda x,y:x@y-y@x
def F(A):
    AA=(A@A).sum(0);c=np.zeros_like(A)
    for b in A:c+=b@A@b
    return 2*c-AA@A-A@AA
def V(A): return -.25*np.einsum('aij,aji',A,F(A)).real   # twist is quartic, so V = -A.F/4
def rn(rng,D,N):
    X=rng.normal(size=(D,N,N))+1j*rng.normal(size=(D,N,N));X=(X+X.conj().transpose(0,2,1))/2
    return X-np.einsum('dii->d',X)[:,None,None]*np.eye(N)/N
def hmc(a):
    D,N,seed,n=a;rng=np.random.default_rng(seed);A=rn(rng,D,N)*.3;ac=0;out=[];g=N;dt=.012
    for k in range(n):
        P=rn(rng,D,N);H0=(np.abs(P)**2).sum()/2+g*V(A);B=A.copy();P=P+dt/2*g*F(B)
        for s in range(20):
            B=B+dt*P;P=P+(dt if s<19 else dt/2)*g*F(B)
        dH=H0-(np.abs(P)**2).sum()/2-g*V(B)
        if np.isfinite(dH) and np.log(rng.random())<dH:A=B;ac+=1
        if k<200:
            dt*=1.03 if ac/(k+1)>.75 else .97
        if k>n//4:out.append(np.linalg.eigvalsh(np.einsum('aij,bji->ab',A,A).real/N)[::-1])
    return D,N,np.mean(out,0),ac/n
if __name__=="__main__":
    np.seterr(all="ignore")
    with Pool(3) as p:
        for D,N,e,ac in p.imap(hmc,[(6,4,1,1500),(6,8,2,1500),(6,16,3,1200),(9,16,6,1000),(3,16,7,1200)]):
            print(f"links only: dims {D} nodes {N}: share of spread per direction",np.round(e/e.sum(),3),f"accept {ac:.2f}",flush=True)
