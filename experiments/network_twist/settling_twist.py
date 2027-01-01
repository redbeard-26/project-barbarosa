"""Closed twist in the network model (no space, no grid).
A_a : D Hermitian N x N matrices. Entry [i,j] is the link between nodes i and j; a = internal dimension.
Rule: total twist V = -1/4 sum_ab tr [A_a,A_b]^2 is made small."""
import numpy as np
rng=np.random.default_rng(0)
com=lambda x,y:x@y-y@x
def V(A): return -.25*sum(np.trace(com(a,b)@com(a,b)).real for a in A for b in A)
def F(A): # -dV/dA
    AA=np.einsum('bij,bjk->ik',A,A); return np.array([2*np.einsum('bij,jk,bkl->il',A,a,A)-AA@a-a@AA for a in A])
def rand(D,N,s=1):
    X=rng.normal(size=(D,N,N))+1j*rng.normal(size=(D,N,N)); X=(X+X.conj().transpose(0,2,1))/2
    return s*(X-np.einsum('dii->d',X)[:,None,None]*np.eye(N)/N)
ext=lambda A:np.linalg.eigvalsh(np.einsum('aij,bji->ab',A,A).real/A.shape[1])[::-1]
if __name__=="__main__":
    # 1 settling to least twist from random starts
    print("1 Settling to least twist, 9 internal dimensions, 6 nodes")
    A=rand(9,6); v0=V(A)
    t=0
    for k in range(10001):
        A=A+.004*F(A); t+=.004
        if k in(0,100,1000,10000): print(f"   time {t:8.2f}: twist left {V(A)/v0:.2e}, size {np.sqrt(ext(A).sum()):.3f}")
    # 2 spinning configurations: does internal circulation hold the twist?
    s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])/2
    def run(A,P,T,dt=.002,rec=200):
        o=[];f=F(A)
        for k in range(int(T/dt)):
            if k%rec==0:o.append((V(A),(np.abs(P)**2).sum()/2,ext(A)))
            P=P+dt/2*f;A=A+dt*P;f=F(A);P=P+dt/2*f
        return o
    def spin(N,D,r=1.):
        # planes (1,2) and (3,4) rotate at the same rate; 5 static-free. matrices = spin-j set
        j=(N-1)/2;m=j-np.arange(N);Lp=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1).astype(complex)
        L=[(Lp+Lp.T)/2,(Lp-Lp.T)/2j,np.diag(m).astype(complex)]
        A=np.zeros((D,N,N),complex);P=A.copy()
        for k in range(3): A[2*k]=r*L[k]
        # radial balance: F(A)= -w^2 A
        w=np.sqrt(-(np.einsum('aij,aji',F(A),A)/np.einsum('aij,aji',A,A)).real)
        for k in range(3): P[2*k+1]=w*r*L[k]
        return A,P,w
    print("2 Circulating closed twist, 9 internal dimensions. E = energy, J = total circulation")
    for N in(2,3,4):
        for r in(1.,1.5):
            A,P,w=spin(N,9,r);E=V(A)+(np.abs(P)**2).sum()/2;J=sum(np.trace(A[2*k]@P[2*k+1]).real for k in range(3))
            print(f"   nodes {N} size {r}: residual of balance {np.abs(F(A)+w*w*A).max():.1e}  E={E:.4f} J={J:.4f}  E/J^(4/3)={E/J**(4/3):.4f}")
    for eps in(0,1e-4,1e-2):
        A,P,w=spin(2,9);A=A+eps*rand(9,2);o=run(A,P,60)
        tw=[x[0] for x in o];e=[x[0]+x[1] for x in o]
        print(f"   nudge {eps}: twist over 60 time units min {min(tw):.3f} max {max(tw):.3f}; energy drift {max(e)-min(e):.1e}")
