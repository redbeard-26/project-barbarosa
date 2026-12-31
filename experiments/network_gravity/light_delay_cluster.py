"""One refinement run: python3 light_delay_cluster.py ELL SEED OP R CHORDS FRACTION RADIUS DENSITY   OP = source | massless
Delay per round trip, weak field: 4h(2*link - clock), in units where the point potential is 1/r."""
import os, ctypes, sys, time, json, numpy as np
from scipy.spatial import cKDTree
from numpy.ctypeslib import ndpointer as P
lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "libnet.so"))
D8 = P(np.float64, flags="C"); I8 = P(np.int64, flags="C")
lib.build.argtypes = [ctypes.c_longlong, D8, I8, P(np.int32, flags="C"), ctypes.c_int] + [ctypes.c_double]*3 + [D8]
lib.build.restype = ctypes.c_longlong
lib.cg.argtypes = [D8, P(np.uint8, flags="C"), D8, D8, ctypes.c_double, ctypes.c_int]
ell, seed, op, R = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
chords = int(sys.argv[5]) if len(sys.argv) > 5 else 3
K, H, CUT = 0.15, 3.2, 3.0
RHO = 1600/(4/3*np.pi*7.5**3) * (1.35/ell)**3          # neighbours per grain held at the source's value
B = np.r_[3.2, 2.2, 1.5, 1.0, 0.65, 0.40, np.geomspace(0.2, 3.2, 17)]
t = time.time(); rng = np.random.default_rng(seed)
Rs = R + (CUT*ell if op == "massless" else 0)
n = int(round(RHO*4/3*np.pi*Rs**3))
def ball(m):
    p = rng.normal(size=(m, 3)); return p*(Rs*rng.random(m)**(1/3)/np.linalg.norm(p, axis=1))[:, None]
F, SIG, CON = map(float, sys.argv[6:9])   # clustered fraction, clump radius, mean clump density / average density
x = ball(n)
if F:
    M = max(1, int(round(F*4/3*np.pi*Rs**3/(CON*(2*np.pi)**1.5*SIG**3)))); cen = ball(M)
    k = int(F*n); y = cen[rng.integers(M, size=k)]+SIG*rng.normal(size=(k, 3))
    bad = np.linalg.norm(y, axis=1) >= Rs; y[bad] = ball(bad.sum()); x[:k] = y
c = CUT*ell; nc = int(2*Rs/c)+1; cell = ((x+Rs)/c).astype(np.int32)
cid = (cell[:, 0].astype(np.int64)*nc+cell[:, 1])*nc+cell[:, 2]; o = np.argsort(cid, kind="stable")
x, cell, cid = x[o].copy(), cell[o].copy(), cid[o]
start = np.searchsorted(cid, np.arange(nc**3+1)).astype(np.int64)
deg = np.zeros(n); nnz = lib.build(n, x, start, cell, nc, ell, c, K, deg); assert nnz > 0
r = np.linalg.norm(x, axis=1)
if op == "massless": free = (r < R).astype(np.uint8); diag = np.maximum(deg, 1e-12)
else: free = np.ones(n, np.uint8); diag = np.maximum(deg, np.percentile(deg, 80))+1e-3
inner = r < R-3*ell
sink = float((diag-deg)[inner].mean()/deg[inner].mean())
u = np.linspace(0, CUT, 20001); f = np.exp(-u*u/2)
D = 0.5*K*RHO*ell**5*4*np.pi/3*np.trapezoid(f*u**4, u)
tree = cKDTree(x)
def gather(pts):                                       # passive probe node: rows of link weights
    out = []
    for p, nb in zip(pts, tree.query_ball_point(pts, c)):
        nb = np.array(nb); g = np.exp(-((x[nb]-p)**2).sum(1)/(2*ell*ell)); out.append((nb, g/g.sum()))
    return out
def solve(w):
    y = np.zeros(n); it = lib.cg(diag, free, w, y, 1e-7, 5000); return y, it
res = {k: [] for k in ("line", "tube", "clock")}; its = []
for ax in range(chords):
    e = np.eye(3)[ax]; e1 = np.eye(3)[(ax+1) % 3]; e2 = np.eye(3)[(ax+2) % 3]
    w = {k: np.zeros(n) for k in res}
    s = (np.arange(256)+.5)/256*2*H-H
    for nb, g in gather(s[:, None]*e): w["line"][nb] += g/256
    for nb, g in gather(np.array([H*e, -H*e])): w["clock"][nb] += g/2
    sl = np.linalg.norm(x-H*e, axis=1)+np.linalg.norm(x+H*e, axis=1)-2*H
    w["tube"] = np.exp(-sl/0.30); w["tube"] /= w["tube"].sum()
    az = np.arange(8)*np.pi/4
    pts = (B[:, None, None]*(np.cos(az)[:, None]*e1+np.sin(az)[:, None]*e2)).reshape(-1, 3); G = gather(pts)
    for k in res:
        y, it = solve(w[k]); its.append(it)
        res[k].append((np.array([g@y[nb] for nb, g in G]).reshape(len(B), 8).mean(1)*4*np.pi*D*RHO).tolist())
print(json.dumps(dict(F=F, SIG=SIG, CON=CON, ell=ell, seed=seed, op=op, R=R, n=n, nnz=int(nnz), neigh=nnz/n, sink=sink,
      lam=float(np.sqrt(D/(sink*deg[inner].mean()))) if sink > 0 else None, B=B.tolist(), its=max(its), sec=time.time()-t, **res)))
