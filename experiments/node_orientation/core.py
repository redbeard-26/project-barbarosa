"""Option E: node = three numbers x (traceless 2x2 Hermitian block) + orientation U (two orthonormal columns in C^M).
Link turn Q = unitary part of U_j^H U_i. Delay = |x_j - Q(x_i)|, as in ../emergent_metric_bathtub_test.py."""
import sys,pathlib,numpy as np
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'internal_dimensions')) # curvature_options.py: shared readout
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def orth(V):
    u,_,v=np.linalg.svd(V,full_matrices=False);return u@v
def blocks(*Z): return orth(np.concatenate([np.broadcast_to(np.eye(2)+0j,Z[0].shape),*Z],-2))
def turn3(Uj,Ui):
    Q=orth(np.swapaxes(Uj.conj(),-1,-2)@Ui)
    return .5*np.einsum('aij,...jk,bkl,...il->...ab',S,Q,S,Q.conj()).real
def delay(xj,Uj,xi,Ui): return np.linalg.norm(xj-np.einsum('...ab,...b->...a',turn3(Uj,Ui),xi),axis=-1)
def metric(f,p,d=2e-3):
    """Metric at points p (n,3) from delays of short links centred on p. f(p) -> (x,U)."""
    def D2(v):
        a=f(p+d*v/2);b=f(p-d*v/2);return (delay(*a,*b)/d)**2
    E=np.eye(3);dg=[D2(E[i]) for i in range(3)];g=np.zeros((len(p),3,3))
    for i in range(3):
        g[:,i,i]=dg[i]
        for j in range(i): g[:,i,j]=g[:,j,i]=(D2(E[i]+E[j])-dg[i]-dg[j])/2
    return g
def sectional(f,p0,frame=np.eye(3),h=.1,d=2e-3):
    """Curvatures of the planes (2,3),(1,3),(1,2) of `frame` at p0, from short-link delays only."""
    E=frame;o=[np.zeros(3)]
    F=lambda y:f(p0+y@E)
    idx=[(i,j) for i in range(-2,3) for j in range(3)]
    pts=np.array([[a,b,c] for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1)])*h
    G=metric(F,pts,d).reshape(3,3,3,3,3);g=G[1,1,1]
    def at(k,s,l=None,t=0):
        q=[1,1,1];q[k]+=s
        if l is not None:q[l]+=t
        return G[tuple(q)]
    d1=np.array([(at(k,1)-at(k,-1))/(2*h) for k in range(3)])
    d2=np.zeros((3,3,3,3))
    for k in range(3):
        for l in range(3):
            d2[k,l]=(at(k,1)+at(k,-1)-2*g)/h**2 if k==l else (at(k,1,l,1)-at(k,1,l,-1)-at(k,-1,l,1)+at(k,-1,l,-1))/(4*h*h)
    low=.5*(np.einsum('bac->abc',d1)+np.einsum('cab->abc',d1)-d1) # Gamma_{a,bc}
    gi=np.linalg.inv(g)
    def R(a,b,c,e): # R_abce
        r=.5*(d2[b,c][a,e]+d2[a,e][b,c]-d2[a,c][b,e]-d2[b,e][a,c])
        return r+low[:,b,c]@gi@low[:,a,e]-low[:,b,e]@gi@low[:,a,c]
    return np.array([R(a,b,a,b)/(g[a,a]*g[b,b]-g[a,b]**2) for a,b in[(1,2),(0,2),(0,1)]])
def hedgehog(theta): # orientation tilted by theta(r) into two extra wires, direction following the direction from the mass
    def U(p):
        r=np.linalg.norm(p,axis=-1);Z=1j*np.einsum('...a,abc->...bc',p*(np.tan(theta(r))/r)[...,None],S);return blocks(Z)
    return U
# proper distance from the radius where the state starts, Schwarzschild space, GM=m
m=.01;R0=1.
def prop(R): 
    k=lambda R:np.sqrt(R*(R-2*m))+2*m*np.arctanh(np.sqrt(1-2*m/R))
    return k(R)-k(R0)+R0
def area(l):
    R=l.copy()
    for _ in range(60): R=R-(prop(R)-l)*np.sqrt(1-2*m/R)
    return R
thm=lambda l:.5*np.arccos(np.minimum(1,area(l)/l)) # tilt that gives the space around the mass
