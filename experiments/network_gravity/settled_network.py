"""Near-equilibrium network. Each particle's 2x2 state = clock number t + three numbers x. Links are at rest (equilibrium);
a cluster gets extra links. settled_network.py SEED"""
import sys,time,numpy as np,scipy.sparse as sp
from scipy.spatial import cKDTree
s=int(sys.argv[1]); rng=np.random.default_rng(s); T=time.time()
Lb=28.;K=30;rho=K/(4*np.pi/3);n=int(rho*Lb**3);x=rng.random((n,3))*Lb
tr=cKDTree(x,boxsize=Lb);p=tr.query_pairs(1.,output_type="ndarray")
d=x[p[:,1]]-x[p[:,0]];d-=Lb*np.round(d/Lb);l=np.linalg.norm(d,axis=1);e=d/l[:,None];m=len(p)
r_=np.arange(m)
B=sp.csr_matrix((np.r_[-e.ravel(),e.ravel()],(np.tile(np.repeat(r_,3),2),np.r_[(3*p[:,[0]]+np.arange(3)).ravel(),(3*p[:,[1]]+np.arange(3)).ravel()])),(m,3*n))  # link stretch
H=(B.T@B).tocsr(); I=sp.csr_matrix((np.r_[-np.ones(m),np.ones(m)],(np.r_[r_,r_],np.r_[p[:,0],p[:,1]])),(m,n)); Lap=(I.T@I).tocsr()
c=np.array([Lb/2]*3); y=x-c; R=np.linalg.norm(y,axis=1); S=np.flatnonzero(R<1.5)
# extra links pull every cluster pair together with unit tension
F=np.zeros((n,3)); z=y[S]; dz=z[None]-z[:,None]; q=np.linalg.norm(dz,axis=2)+np.eye(len(S)); F[S]=(dz/q[...,None]).sum(1)
def cg(M,b,tol=1e-6):
    D=M.diagonal();D[D<=0]=1;u=0*b;r=b.copy();w=r/D;q=w.copy();a=r@w;bb=np.sqrt(b@b)
    for k in range(3000):
        v=M@q;t=a/(q@v);u+=t*q;r-=t*v
        if np.sqrt(r@r)<tol*bb:break
        w=r/D;aa=r@w;q=w+aa/a*q;a=aa
    return u,k
u,k=cg(H,F.ravel());u=u.reshape(-1,3);u-=u.mean(0)
Q=np.zeros(n);Q[S]=len(S)-1.;Q-=Q.mean();ph,k2=cg(Lap,Q);ph-=ph.mean()          # clocks: linked clocks pull on each other, cluster runs with a steady offset push
ur=(u*y).sum(1)/R; Rg=np.array([2.5,3,3.7,4.5,5.5,6.7]); sh=[np.abs(R-r)<.25 for r in Rg]
U=np.array([ur[k].mean() for k in sh]); P=np.array([ph[k].mean() for k in sh])
def fit(f,g,v):
    A=np.c_[f,g];co,*_=np.linalg.lstsq(A,v,rcond=None);return co,1-((v-A@co)**2).sum()/((v-v.mean())**2).sum()
print(f"seed {s} n={n} cluster={len(S)} cg {k},{k2}  net force {np.linalg.norm(F.sum(0)):.1e}")
print(" states: relative distance change u/r by r:",dict(zip(Rg.tolist(),(U/Rg/abs(U[0]/Rg[0])).round(4).tolist())))
Z=Lb**3
for nm,w in(("1/r^3",Rg**-2-4*np.pi*Rg/3/Z),("1/r",Rg**0)): co,q2=fit(w,0*Rg,U);print(f"   one-parameter fit, distances ~{nm}: R2 {q2:.4f}")
print(f"   slope of u/r on log-log {np.polyfit(np.log(Rg),np.log(abs(U/Rg)),1)[0]:.2f} (r<=4.5: {np.polyfit(np.log(Rg[:4]),np.log(abs(U/Rg)[:4]),1)[0]:.2f})")
print(f" clock readings: 1/r + const R2 {fit(1/Rg,1+0*Rg,P)[1]:.5f}")
# waves: switch the extra links on at t=0
uu=np.zeros(3*n);v=np.zeros(3*n);f=F.ravel();dt=.06;tr_=[]
yh=(y/R[:,None]);
for it in range(260):
    v+=dt*(f-H@uu);uu+=dt*v
    vr=(v.reshape(-1,3)*yh).sum(1);tr_.append([vr[k].mean() for k in sh])
tr_=np.array(tr_);Rs=[];ts=[]
for j in range(len(Rg)):
    a=np.abs(tr_[:,j]);ts.append(dt*(1+np.argmax(a>.5*a.max())))
co=np.polyfit(ts,Rg,1);print(" wave arrival times:",np.round(ts,2)," speed %.2f, straight-line R2 %.4f"%(co[0],np.corrcoef(ts,Rg)[0,1]**2),f" time {time.time()-T:.0f}s")
