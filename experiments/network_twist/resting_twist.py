"""Do uniform resting twists survive a nudge when links are length-preserving (unitary)?
Settles by steepest descent of the squared loop twist, from clock-and-shift arrays."""
import numpy as np, sys
from scipy.linalg import expm
rng=np.random.default_rng(0)
def S(U):return sum(np.linalg.norm(U[a]@U[b]-U[b]@U[a])**2 for a in range(len(U)) for b in range(a))
def grad(U):
    G=[]
    for a in range(len(U)):
        g=0
        for b in range(len(U)):
            if a!=b:
                W=U[a]@U[b]@U[a].conj().T@U[b].conj().T;W2=U[b].conj().T@U[a]@U[b]@U[a].conj().T
                g=g+W-W2
        G.append((g-g.conj().T)/2)
    return G
def her(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (x+x.conj().T)/2
def run(n,k,D,eps,steps=6000,dt=.05):
    w=np.exp(2j*np.pi*k/n);U=[np.diag(w**np.arange(n)),np.roll(np.eye(n),1,0).astype(complex)]+[np.eye(n,dtype=complex)]*(D-2)
    s0=S(U);U=[expm(1j*eps*her(n))@u for u in U]
    for i in range(steps):
        # exact sign: d/dt lowers S
        U=[expm(-dt*g)@u for g,u in zip(grad(U),U)]
        if i%500==0:
            s=S(U)
            if s<1e-8:break
    return s0,S(U)
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(n,1,D,.02) for n in range(2,9) for D in(2,3,4)]+[(7,2,2,.02),(8,2,2,.02),(9,2,2,.02)]
    with Pool(3) as p:
        for j,r in zip(J,p.starmap(run,J)):print("size %d, twist step %d, %d dims, nudge %.2f: squared twist %.4f -> %.4f   (4n sin^2(pi k/n)=%.4f)"%(*j,*r,4*j[0]*np.sin(np.pi*j[1]/j[0])**2))
    for n in (5,6,8):
        for eps in (.1,.3): print("size %d, twist step 1, 3 dims, nudge %.1f: squared twist -> %.4f"%(n,eps,run(n,1,3,eps,4000)[1]))
