"""Mass as twist. Links of a near-flat cubic network each carry a small rotation (3 numbers). The leftover twist of a unit
loop is the lattice curl. A point particle fixes its TOTAL leftover twist (sum over the three loop planes); every other link
settles to the least sum of squared leftover twist. Solved by conjugate gradients on the links themselves."""
import sys, time, numpy as np
from scipy.fft import rfftn, irfftn
N = int(sys.argv[1]) if len(sys.argv) > 1 else 64; t0 = time.time()
d = lambda f, i: np.roll(f, -1, i)-f                    # forward difference
b = lambda f, i: f-np.roll(f, 1, i)
def curl(w): return np.stack([d(w[(i+2) % 3], (i+1) % 3)-d(w[(i+1) % 3], (i+2) % 3) for i in range(3)])   # links -> loops
def curlT(B): return np.stack([b(B[(i+1) % 3], (i+2) % 3)-b(B[(i+2) % 3], (i+1) % 3) for i in range(3)])  # loops -> links
def settle(load):                                       # least-twist links given a load on loops: curlT curl w = curlT load
    r = curlT(load); w = 0*r; q = r.copy(); a = (r*r).sum(); a0 = a
    for it in range(4000):
        v = curlT(curl(q)); t = a/(q*v).sum(); w += t*q; r -= t*v; c = (r*r).sum()
        if c < 1e-20*a0: break
        q = r+c/a*q; a = c
    return curl(w)
c = N//2
def load(axis, cells):                                  # total twist in a cell = mean over the cell's two opposite faces
    L = np.zeros((3, N, N, N))
    for (x, m) in cells:
        e = np.eye(3, dtype=int)[axis]; L[(axis, *x)] += m/2; L[(axis, *(np.array(x)+e))] += m/2
    return L
centre = lambda B: np.stack([(B[i]+np.roll(B[i], -1, i))/2 for i in range(3)])
def network(cells, axes=(0, 1, 2)):
    out = np.zeros((3, 3, N, N, N))
    for a in axes: out[a] = centre(settle(load(a, cells)))
    return out                                          # [rotation axis][loop normal]
K1 = network([((c, c, c), 1.0)]); g = np.indices((N, N, N))-c; r = np.sqrt((g**2).sum(0)); r[c, c, c] = 1; n = g/r
r0 = np.sqrt((g**2).sum(0)); tr = np.trace(K1); T = tr[r0 < 3.5].sum(); K1 /= T   # the lattice smears a point over adjacent cells: count them all
def parts(K):
    Kn = np.einsum("abxyz,bxyz->axyz", K, n); across = (Kn*n).sum(0)     # loop facing the particle (plane perpendicular to the line)
    return across, (np.trace(K)-across)/2                                 # mean of the two loops containing the line
ac, al = parts(K1); R = np.array([4, 5, 6, 7.5, 9, 11]); R = R[R < N/5]
sh = [(abs(r-q) < .5) for q in R]; A = np.array([ac[s].mean() for s in sh]); B = np.array([al[s].mean() for s in sh])
tr = np.trace(K1); print(f"N={N}^3; share of total twist in centre cell {tr[c,c,c]:.3f}, within 1 cell {tr[r0 < 1.1].sum():.3f}, within 2.5 cells {tr[r0 < 2.5].sum():.3f}; largest total twist in any cell beyond 4: {np.abs(tr[r0 > 4]).max():.1e}, against single-loop twist there {ac[sh[0]].mean():.1e}")
print(f"asymmetry of the twist matrix {np.abs(K1-K1.transpose(1,0,2,3,4))[:, :, r > 3].max()/np.abs(K1[:, :, r > 3]).max():.1e}")
print("r        ", R); print("across*4 pi r^3 (GR 1)   ", (A*4*np.pi*R**3).round(3)); print("along *4 pi r^3 (GR -0.5)", (B*4*np.pi*R**3).round(3)); print("along/across (GR -0.5)   ", (B/A).round(4))
print("falls as r^%.3f (GR -3)" % np.polyfit(np.log(R), np.log(A), 1)[0]); print("direction spread at each r: ", [f"{ac[s].std()/ac[s].mean():.2f}" for s in sh])
K2 = network([((c-4, c, c), 1.0), ((c+4, c, c), 2.0)])/T; s1 = np.roll(K1, -4, 2)+2*np.roll(K1, 4, 2); print(f"two particles add up: max difference {np.abs(K2-s1).max()/np.abs(s1).max():.1e}")
K3 = network([((c, c, c), 1.0)], (2,)); a3, _ = parts(K3); q = sh[2]; z = np.abs(n[2]); print(f"control, twist about one axis only: across-loop curvature near the axis {a3[q&(z>.9)].mean()/ac[q].mean():+.2f}, near the equator {a3[q&(z<.1)].mean()/ac[q].mean():+.2f} (relative to the first case)")
print(f"{time.time()-t0:.0f}s")
