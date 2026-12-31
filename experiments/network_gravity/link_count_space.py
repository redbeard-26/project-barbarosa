"""Identical particles, equal links. Mass = a neighbourhood with extra links. Usage: link_count_space.py SEED
Distances come from the links only; 3-D labels (torus) are used to wire one family and to pick which pairs to compare."""
import sys, time, numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import dijkstra, breadth_first_order
from scipy.spatial import cKDTree
seed=int(sys.argv[1]); rng=np.random.default_rng(seed); t0=time.time()
def graph(n,i,j):
    k=i!=j; A=sp.coo_matrix((np.ones(k.sum()),(i[k],j[k])),(n,n)).tocsr(); A=A+A.T; A.data[:]=1; return A
def balls(A,src,hmax=40):
    n=A.shape[0]; out=[]
    for s in src:
        seen=np.zeros(n,bool); seen[s]=1; f=np.array([s]); v=[1]
        while len(f) and len(v)<hmax:
            f=np.unique(A[f].indices); f=f[~seen[f]]; seen[f]=1; v.append(seen.sum())
        out.append(v)
    m=max(map(len,out)); return np.mean([v+[v[-1]]*(m-len(v)) for v in out],0)
L=34.; K=30; rho=K/(4*np.pi/3); n=int(rho*L**3)
x=rng.random((n,3))*L; tree=cKDTree(x,boxsize=L); p=tree.query_pairs(1.0,output_type="ndarray"); G3=graph(n,p[:,0],p[:,1])
stub=rng.permutation(np.repeat(np.arange(n),K)); RR=graph(n,stub[::2],stub[1::2])
# preferential attachment: new particle links to ends of random existing links (counts of links attract links)
m=K//2; ends=np.empty(2*m*n,np.int64); e=0; I=[];J=[]
r=rng.random((n,m))
for v in range(m+1,n):
    t=(np.arange(m) if e==0 else ends[(r[v]*e).astype(np.int64)]); ends[e:e+m]=t; ends[e+m:e+2*m]=v; e+=2*m; J.append(t)
BA=graph(n,np.repeat(np.arange(m+1,n),m),np.concatenate(J))
src=rng.integers(n,size=5)
for name,A in (("3-D labelled links",G3),("random links",RR),("links attract links",BA)):
    v=balls(A,src); h=np.arange(len(v)); 
    print(f"[dim] {name:20s} n={n} mean links={A.nnz/n:.1f} reached within h hops:",[int(a) for a in v[1:9]], " local dimension dlnV/dlnh:",[round(float(np.log(v[q+1]/v[q])/np.log((q+1)/q)),1) for q in range(2,min(9,len(v)-1)) if v[q+1]<.5*n])
# --- mass: every pair of particles within 2 links of a centre becomes linked
c=int(tree.query([L/2]*3)[1]); S=np.unique(np.r_[c,G3[G3[c].indices].indices]); Kq=np.ones((len(S),len(S)))-np.eye(len(S))
D=sp.lil_matrix((n,n)); D[np.ix_(S,S)]=Kq-G3[S][:,S].toarray(); D=D.tocsr()       # added links
inS=np.zeros(n,bool); inS[S]=1
C=G3[S].tocoo(); out=(~inS[C.col])&(rng.random(C.nnz)<.5); rem=sp.coo_matrix((-np.ones(out.sum()),(S[C.row[out]],C.col[out])),(n,n)).tocsr()
D2=D+rem+rem.T                                                                      # same, but cluster drops half its outside links
print(f"[mass] {len(S)} particles, links per particle {G3[S].sum()/len(S):.0f} -> {(G3+D)[S].sum()/len(S):.0f}; time {time.time()-t0:.0f}s")
lap=lambda A: (sp.diags(np.asarray(A.sum(1)).ravel())-A).tocsr()
def cg(M,b,tol=1e-7):
    b=b-b.mean(); d=M.diagonal(); y=np.zeros(n); r=b.copy(); z=r/d; q=z.copy(); rz=r@z; bb=np.sqrt(b@b)
    for it in range(1500):
        w=M@q; a=rz/(q@w); y+=a*q; r-=a*w
        if np.sqrt(r@r)<tol*bb: break
        z=r/d; s=r@z; q=z+s/rz*q; rz=s
    return y-y.mean()
deg=np.asarray(G3.sum(1)).ravel(); inv=deg>0
big=np.flatnonzero(inv); assert len(big)==n
L0=lap(G3); L1=lap(G3+D); L2=lap(G3+D2); d1=L1-L0; d2=L2-L0
rad=np.linalg.norm(x-x[c],axis=1); Rg=[3.,4.,5.3,7.]; dirs=np.vstack([np.eye(3),-np.eye(3)])[:4]
kap=.5*rho*rho*(4*np.pi/5)/3      # conductivity of the network: G ~ 1/(4 pi kap d)
A1=G3+D; A1.data[:]=1
res=[]
phi=cg(L1,np.asarray(D.sum(1)).ravel())   # rule B: extra links act as a source
for R in Rg:
    acc=[]
    for u in dirs:
        i=int(tree.query(x[c]+R*u)[1]); g0=cg(L0,np.eye(1,n,i).ravel()); a=-cg(L1,d1@g0); b=-cg(L2,d2@g0)
        near=(abs(rad-R)<.5)&(np.linalg.norm(x-x[i],axis=1)>.7*R)&(np.linalg.norm(x-x[i],axis=1)<R)     # same-shape triangles
        dij=np.linalg.norm(x[near]-x[i],axis=1); f=4*np.pi*kap*dij
        h0=dijkstra(G3,indices=i,unweighted=True); h1=dijkstra(A1,indices=i,unweighted=True)
        opp=(abs(rad-R)<.5)&(((x-x[c])@u)<-.97*R)
        acc.append([-(a[near]*f).mean(),-(b[near]*f).mean(),phi[near].mean(),(h1[near]!=h0[near]).mean(),(h1[opp]-h0[opp]).mean()])
    res.append(np.mean(acc,0)); print(f"r={R}: relative change of network distance: extra links {res[-1][0]:+.2e}; with outside links dropped {res[-1][1]:+.2e}; links-as-source potential {res[-1][2]:+.3e}; hop distance changed for {100*res[-1][3]:.2f}% of side pairs; mean hop change through the mass {res[-1][4]:+.2f}")
res=np.array(res)
for k,nm in enumerate(["extra links","links dropped outside"]):
    print(f"[tail] {nm}: falls as r^{np.polyfit(np.log(Rg),np.log(abs(res[:,k])),1)[0]:.2f}  (GR: r^-1)")
A=np.c_[1/np.array(Rg),np.ones(4)]; co,rs,*_=np.linalg.lstsq(A,res[:,2],rcond=None); print(f"[tail] links as source: fit a/r + const, R2 {1-rs[0]/((res[:,2]-res[:,2].mean())**2).sum():.5f}, a/(expected Q/4 pi kap) {co[0]/(D.sum()/(4*np.pi*kap)):.3f}")
print(f"time {time.time()-t0:.0f}s")
