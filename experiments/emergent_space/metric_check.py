"""Check the definition of the region metric on a space whose answer is known.
Nodes: random points on a 3-sphere of radius 1 (curvature 1), used only to generate link delays.
Every delay gets an independent random error of size eps. The fit sees only delays and clock ticks.
Labels come from the round trips alone (classical scaling, three numbers) plus the clock reading."""
import numpy as np
rng=np.random.default_rng(1)
def run(r,eps,n=150):
    # n nodes uniform within distance r of a centre
    u=rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]
    d=r*rng.random(n)**(1/3)
    P=np.c_[np.cos(d),np.sin(d)[:,None]*u]
    D=2*np.arcsin(np.clip(np.linalg.norm(P[:,None]-P[None],axis=2)/2,0,1))
    out=D+eps*rng.normal(size=D.shape); np.fill_diagonal(out,0)      # one-way delays, messy
    E=(out+out.T)/2                                                 # half round trip
    J=np.eye(n)-1/n; w,V=np.linalg.eigh(-J@E**2@J/2)
    X=V[:,-3:]*np.sqrt(w[-3:])
    i,j=np.where(~np.eye(n,dtype=bool))
    v=np.c_[out[i,j],X[j]-X[i]]; s=np.zeros(len(v))                  # flashes: squared interval 0
    tick=r*rng.random(n); v=np.r_[v,np.c_[tick,np.zeros((n,3))]]; s=np.r_[s,tick**2]
    nf=len(i); W=np.r_[np.full(nf,1/nf),np.full(n,1/n)] if EQUAL else np.full(nf+n,1/(nf+n))
    a,b=np.triu_indices(4); M=v[:,a]*v[:,b]*np.where(a==b,1,2)
    g,*_=np.linalg.lstsq(M*np.sqrt(W)[:,None],s*np.sqrt(W),rcond=None); G=np.zeros((4,4)); G[a,b]=g; G[b,a]=g
    eta=np.sqrt(W@(M@g-s)**2/W.sum())/r**2
    return eta,np.abs(G-np.diag([1,-1,-1,-1])).max(),np.linalg.eigvalsh(G),w[-4]/w[-3]
for EQUAL in (False,True):
  print("WEIGHTS:","flashes as a group = ticks as a group" if EQUAL else "every statement the same")
  for eps in (0.003,0.0003):
    print(f" link error {eps}:  r   misfit/r^2   max|g-det form|   signs")
    for r in (0.005,0.01,0.02,0.05,0.1,0.2,0.4,0.8,1.2):
        R=[run(r,eps) for _ in range(6)]; q=R[0][2]
        print(f"   {r:6.3f}   {np.mean([x[0] for x in R]):.4f}   {np.mean([x[1] for x in R]):.4f}   {''.join('+' if x>0 else '-' for x in q)}")
