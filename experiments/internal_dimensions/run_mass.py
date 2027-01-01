from curvature_options import *
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0);m=1e-4;c0=np.array([1.,0,0]);rho,side,steps=.1,.24,3
n=6000;P=rng.normal(size=(n,3));P=c0+P/np.linalg.norm(P,axis=1)[:,None]*.34*rng.random((n,1))**(1/3)
gx,gw=np.polynomial.legendre.leggauss(6);gx=(gx+1)/2;gw=gw/2
def line(f):                                   # integral of f(r) along the straight path between nodes
    def g(a,b):
        d=P[a][:,None]-P[b][None];L=np.linalg.norm(d,axis=2)
        return L*sum(w*f(np.linalg.norm(P[b][None]+s*d,axis=2)) for s,w in zip(gx,gw))
    return g
N=lambda r:1-m/r;rate=N(np.linalg.norm(P,axis=1))
light=line(lambda r:1+2*m/r)                   # one-way light time on a far clock
mine=lambda a,b:light(a,b)*rate[a][:,None]     # half echo, read on the sender's own clock
direct=lambda a,b:(mine(a,b)+mine(b,a).T)/2    # one long link per pair
chain=line(lambda r:1+m/r)                     # the same echoes, added up over many short links
r=np.linalg.norm(P,axis=1);R=r+m;X4=np.c_[P/r[:,None]*R[:,None],np.sqrt(8*m*(R-2*m))]
sheet=lambda a,b:np.linalg.norm(X4[a][:,None]-X4[b][None],axis=2)
def states(a,b): return np.linalg.norm(P[a][:,None]-P[b][None],axis=2)
E=np.eye(3)
ball=lambda a,b:(lambda X:(lambda d,L:L*sum(w*(1-m/4*((X[b][None]+s*d)**2).sum(2)) for s,w in zip(gx,gw)))(X[a][:,None]-X[b][None],np.linalg.norm(X[a][:,None]-X[b][None],axis=2)))(P-c0)   # known curvature +m, sets the sign
def signed(dist,e1,e2,ph):
    t=ph+2*np.pi*np.arange(3)/3;V=[c0+side/3**.5*(np.cos(x)*e1+np.sin(x)*e2) for x in t]
    pts=np.array([V[i]+(V[(i+1)%3]-V[i])*s/steps for i in range(3) for s in range(steps)])
    reg=[np.where(np.linalg.norm(P-p,axis=1)<rho)[0] for p in pts];_,W,ch=loop(dist,reg)
    Q=turn(ch[0],P[reg[0]]);A=Q.T@(W-W.T)/2@Q;tr=3**.5/4*side**2
    # expected: curvature of space averaged over the triangle
    return e1@A@e2/(m*tr)
sg=signed(ball,E[1],E[2],0);print(f"control, known curvature +1: {abs(sg):.3f}");sg=np.sign(sg)
print("mass at distance 1; curvature of space from leftover turn, in units of GM/r^3. GR: across 2, along -1, -1, total 0")
for nm,f in(("A node states",states),("B link delays, one long link per pair",direct),("B link delays, many short links",chain),("C four-number states, direct",sheet)):
    k=[np.mean([signed(f,a,b,ph) for ph in(0,.5,1.)]) for a,b in((E[1],E[2]),(E[0],E[1]),(E[0],E[2]))]
    k=[x*sg for x in k]
    print(f"{nm}: across {k[0]:.3f}, along {k[1]:.3f} {k[2]:.3f}, total {sum(k):.3f}, along/across {0 if abs(k[0])<1e-6 else (k[1]+k[2])/2/k[0]:.3f}",flush=True)
# clock rates from echoes alone: the two ends read the same round trip differently
out=[]
for rad in(.1,.2):
    a=np.where(np.linalg.norm(P-c0,axis=1)<rad)[0];c=a[:1];ok=a!=c[0];lam=np.zeros(len(a));lam[ok]=np.log(mine(a[ok],c)[:,0]/mine(c,a[ok])[0])
    Y=mds(chain(a,a))[0];Q=turn(Y,P[a]);Y=(Y-Y.mean(0))@Q;iu=np.triu_indices(3)
    M=np.c_[np.ones(len(a)),Y,np.array([Y[:,i]*Y[:,j] for i,j in zip(*iu)]).T,np.array([Y[:,i]*Y[:,j]*Y[:,k] for i in range(3) for j in range(i,3) for k in range(j,3)]).T]
    z=np.linalg.lstsq(M[ok],lam[ok],rcond=None)[0]/m;H=[2*z[4],2*z[7],2*z[9]]
    print(f"clock rates from echo differences, region {rad}: slope {z[1]:.3f} (GR 1); second changes along {H[0]:.3f}, across {H[1]:.3f} {H[2]:.3f} (GR -2, 1, 1), total {sum(H):.3f}")
