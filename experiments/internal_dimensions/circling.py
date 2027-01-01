"""Option C with a clock: every node state is one clock number, three labels and one internal circle.
Internal part: z = (v/w) exp(i w (t + r)), so v is the circling speed and v^2 = 2GM/r.
A link's delay T is the null condition on the plain difference of two states:
    T^2 = |x_j - x_i|^2 + |z_j(t+T) - z_i(t)|^2.
Clocks: a node's own clock runs at sqrt(1 - v^2), the same null rule applied to its own history.
Pass marks, set before running: echo distance and clock rate within 1% of GR's correction on short links;
curvature of space within 10%: 2, -1, -1 around one mass, and 1, 1, -2 between two at right angles."""
import numpy as np
from curvature_options import mds,turn,loop
def solve(dx2,zi,zj):                      # first crossing of the light condition, by bisection
    lo=np.sqrt(dx2);hi=lo*1.0+1e-15
    f=lambda T:T*T-dx2-np.abs(zj(T)-zi)**2
    step=lo*.02
    while np.any(f(hi)<0): hi=np.where(f(hi)<0,hi+step,hi)
    lo=np.maximum(hi-step,0)
    for _ in range(50):
        m=(lo+hi)/2;g=f(m)<0;lo=np.where(g,m,lo);hi=np.where(g,hi,m)
    return hi
def line_echo(x,masses,w,t0=0.):           # echo along a row of nodes x (n,3); masses: (position, GM, phase); w one rate or one per mass
    R=[np.linalg.norm(x-p,axis=1) for p,_,_ in masses];W=np.broadcast_to(w,len(masses))
    def z(k,t): return sum(np.sqrt(2*g/r[k])/q*np.exp(1j*(q*(t+r[k])+ph)) for (p,g,ph),r,q in zip(masses,R,W))
    n=len(x);t=t0
    for k in list(range(n-1))+list(range(n-1,0,-1)):
        j=k+1 if (t>=t0 and k<n-1 and not line_echo.back) else k-1
        d2=np.sum((x[j]-x[k])**2);t+=float(solve(np.array(d2),z(k,t),lambda T:z(j,t+T)))
        if j==n-1: line_echo.back=True
    line_echo.back=False
    return (t-t0)/2
line_echo.back=False
if __name__=='__main__':
    print('1. One mass, GM=0.01, row of linked nodes from r=1 to r=2. Extra half echo, far clock, over the plain distance')
    m=.01;ex=2*m*np.log((2-2*m)/(1-2*m));o=np.zeros(3)
    print(f'   GR (exact): {ex:.5f}')
    for n,w in((2,2000.),(20,2000.),(200,2000.),(2000,2000.),(20000,2000.),(2000,200.),(2000,20.),(2000,5.)):
        x=np.c_[np.linspace(1,2,n+1),np.zeros((n+1,2))];e=line_echo(x,[(o,m,0)],w)-1
        print(f'   links {n:6d}, rate w {w:6.0f}, w x link length {w/n:8.3f}: {e:.5f}, ratio to GR {e/ex:.3f}',flush=True)
    print('2. Sideways: nodes on a circle of r=1, one short link at a time. GR: far-clock time = length / sqrt(1-2GM/r)')
    a=1e-5;x=np.array([[1,0,0],[np.cos(a),np.sin(a),0]]);L=np.linalg.norm(x[1]-x[0]);e=line_echo(x,[(o,m,0)],2000.)/L-1
    print(f'   extra {e:.5f}, GR {1/np.sqrt(1-2*m)-1:.5f}')
    print('3. Clock rate at r=1: own ticks per far tick')
    w=2000.;dt=1e-7;z=lambda t:np.sqrt(2*m)/w*np.exp(1j*w*t);print(f'   {np.sqrt(dt**2-abs(z(dt)-z(0))**2)/dt:.6f}, GR {np.sqrt(1-2*m):.6f}')
    print('4. Many particles at the same place, each adding its own circle to the same internal plane (GM=0.0005 each)')
    rng=np.random.default_rng(0);x=np.c_[np.linspace(1,2,2001),np.zeros((2001,2))]
    for N in(1,4,16):
        mm=5e-4;rnd=[];
        for s in range(6):
            p=rng.normal(size=(N,3))*.02;rnd.append(line_echo(x,[(q,mm,rng.uniform(0,6.28)) for q in p],200.)-1)
        same=line_echo(x,[(o,mm,0.)]*N,200.)-1;one=2*mm*np.log(2)
        print(f'   {N:2d} particles: random phases {np.mean(rnd)/one:.2f} (sd {np.std(rnd)/one:.2f}) x one mass, equal phases {same/one:.2f} x',flush=True)
    print('5. Four particles at the same place with slightly different circling rates (sd 10%), echo averaged over 40 start times')
    x=np.c_[np.linspace(1,2,1001),np.zeros((1001,2))]
    for s in range(3):
        q=200*(1+.1*rng.normal(size=4));p=rng.uniform(0,6.28,4)
        e=[line_echo(x,[(o,mm,h) for h in p],q,t0=t)-1 for t in rng.uniform(0,20,40)]
        print(f'   set {s}: average {np.mean(e)/one:.2f} x one mass, single echoes vary by {np.std(e)/one:.2f}',flush=True)
