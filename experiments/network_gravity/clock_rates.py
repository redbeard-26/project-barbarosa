"""Do linked clocks that share RATES settle into GR's weak-field clock pattern?  clock_rates.py SEED
Identical particles, equal links, network wired from the three-number states. Far particles tick at rate 1."""
import sys, time, numpy as np, scipy.sparse as sp
from scipy.spatial import cKDTree
seed = int(sys.argv[1]); rng = np.random.default_rng(seed); T0 = time.time()
K, R = 30, 12.0; rho = K/(4*np.pi/3); n = int(rho*4/3*np.pi*(R+1)**3)
x = rng.normal(size=(n, 3)); x *= ((R+1)*rng.random(n)**(1/3)/np.linalg.norm(x, axis=1))[:, None]
p = cKDTree(x).query_pairs(1.0, output_type="ndarray")
A = sp.coo_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), (n, n)).tocsr(); A = (A+A.T).tocsr()
r = np.linalg.norm(x, axis=1); fr = np.flatnonzero(r < R); fx = np.flatnonzero(r >= R)
kap = .5*rho*rho*(4*np.pi/5)/3                          # continuum conductance, no fit
def cluster(rad, frac=1.0):
    """link every pair inside the cluster (or a fraction of the missing pairs); returns new links and extra links per particle"""
    S = np.flatnonzero(r < rad); i, j = np.triu_indices(len(S), 1); w = np.asarray(A[S[i], S[j]]).ravel()
    k = (w == 0) & (rng.random(len(i)) < frac); i, j = S[i[k]], S[j[k]]
    E = sp.coo_matrix((np.ones(len(i)), (i, j)), (n, n)).tocsr(); E = (E+E.T).tocsr(); return S, E, np.asarray(E.sum(1)).ravel()
def settle(G, load, held=None, rate=0.0):
    """steady state of  sum_j G_ij (r_j - r_i) = load_i r_i ; far particles held at 1, optional cluster held at `rate`"""
    y = np.ones(n); free = r < R
    if held is not None: free[held] = False; y[held] = rate
    f = np.flatnonzero(free); d = np.flatnonzero(~free); M = (sp.diags(np.asarray(G.sum(1)).ravel()+load)-G).tocsr()
    Mf = M[f][:, f]; b = -(M[f][:, d]@y[d]); D = Mf.diagonal(); u = np.ones(len(f)); q = b-Mf@u; z = q/D; s = z.copy(); a = q@z; nb = np.linalg.norm(b)
    for it in range(4000):
        if np.linalg.norm(q) < 1e-11*nb: break
        v = Mf@s; t = a/(s@v); u += t*s; q -= t*v; z = q/D; c = q@z; s = z+c/a*s; a = c
    y[f] = u; return y
Rg = np.array([2.5, 3, 3.7, 4.5, 5.5, 6.7, 8]); sh = [np.abs(r-c) < .25 for c in Rg]; prof = lambda y: np.array([1-y[k].mean() for k in sh])
def amp(d):                                             # d = GM (1/r - 1/R), one parameter
    f = 1/Rg-1/R; a = f@d/(f@f); return a, 1-((d-a*f)**2).sum()/((d-d.mean())**2).sum()
S, E, m = cluster(1.5); print(f"seed {seed}: n={n}, cluster {len(S)}, extra links {int(m.sum()/2)}")
y = settle(A+E, 0*m); print(f"1 averaging only, extra links            : largest rate change anywhere {abs(y-1).max():.1e}")
y = np.ones(n); y[S] = .9; G = A+E; k = np.asarray(G.sum(1)).ravel()
for step in range(3000):
    y = y+.5*(G@y/k-y); y[fx] = 1
    if step+1 in (100, 1000, 3000): print(f"2 slow cluster released, step {step+1:5d}      : cluster rate change {1-y[S].mean():.2e} (started 1e-01)")
eps = 1e-4; y = settle(A+E, eps*m); a, q = amp(prof(y)); full = y
print(f"3 each extra link slows its particle     : GM(1/r-1/R) R2 {q:.5f}; GM/no-fit prediction {a/(eps*m.sum()/(4*np.pi*kap)):.3f}; rate change at r=2.5 {prof(y)[0]:.2e}")
print("   GM per extra link, varying link count at fixed size:", end=" ")
for fr_ in (.25, .5, 1): s, e, mm = cluster(1.5, fr_); print(f"{int(mm.sum()/2)}:{amp(prof(settle(A+e, eps*mm)))[0]/mm.sum()*1e6:.3f}", end="  ")
print("\n   GM per extra link, varying cluster size:", end=" ")
for rad in (1.0, 1.5, 2.0): s, e, mm = cluster(rad); print(f"radius {rad}:{amp(prof(settle(A+e, eps*mm)))[0]/mm.sum()*1e6:.3f}", end="  ")
print("\n4 cluster simply held 10% slow           :", end=" ")
for rad in (1.0, 1.5, 2.0): s, e, mm = cluster(rad); a4, q4 = amp(prof(settle(A+e, 0*mm, s, .9))); print(f"radius {rad}: {len(s)} particles, GM {a4:.4f}, GM/particle {a4/len(s):.2e}, R2 {q4:.4f}", end="; ")
print()
k0 = np.asarray(A.sum(1)).ravel()
for e_ in (1e-3, 1e-2, 1e-1):                           # honest count: every link slows, not just the extra ones
    base = settle(A, e_*k0); y = settle(A+E, e_*(k0+m)); d = prof(y)-prof(base); best = None
    for lam in np.geomspace(.3, 60, 400):                 # exact screened form in a box whose edge is held fixed
        f = np.sinh((R-Rg)/lam)/np.sinh(R/lam)/Rg; q = f@d/(f@f); e2 = ((d/d.max()-q*f/d.max())**2).sum()
        if best is None or e2 < best[0]: best = (e2, lam)
    print(f"5 every link slows, {e_:.0e} per link       : range of the mass's effect {best[1]:.2f} (screening formula sqrt(0.1/eps) = {np.sqrt(.1/e_):.2f}); rate far from any mass {np.mean(base[r<3]):.3f}")
# light: one hop takes a fixed number of local ticks, so path time = integral dl / rate. Compare with GR for the same measured GM.
H = 6.0; tr = cKDTree(x); s = (np.arange(240)+.5)/240*2*H-H; B = np.array([1.8, 2.3, 3, 3.9, 5, 6]); a = amp(prof(full))[0]; dl = []
for b in B:
    acc = []
    for ax in range(3):
        u, v, w = np.eye(3)[ax], np.eye(3)[(ax+1) % 3], np.eye(3)[(ax+2) % 3]
        for nn in (v, -v, w, -w): acc.append(np.mean(1/full[tr.query(b*nn+s[:, None]*u, k=8)[1]].mean(1)-1)*2*H)
    dl.append(np.mean(acc))
dl = np.array(dl); f = 2*np.log((np.hypot(H, B)+H)/B); L = np.c_[f, 1+0*B]; co = np.linalg.lstsq(L, dl, rcond=None)[0]; r2 = lambda q: 1-((dl-np.c_[q, 1+0*B]@np.linalg.lstsq(np.c_[q, 1+0*B], dl, rcond=None)[0])**2).sum()/((dl-dl.mean())**2).sum()
print(f"6 light delay: R2 log {r2(f):.5f}, straight line {r2(B):.4f}; log coefficient / GR's full value {co[0]/(2*a):.3f}   ({time.time()-T0:.0f}s)")
