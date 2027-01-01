"""Twist carried by 2x2 matrix links. usage: matrix_links.py N
 particle   : P = sum of massless links psi psi^dagger (momentum cancels -> P = m I)
 space link : displacement Delta (Hermitian) and twist U in SU(2);   tick link (a site to its own next tick): tilt T = exp(a.sigma/2), Hermitian
 loop       : ordered product of link matrices; what remains is the leftover twist."""
import sys, time, numpy as np
from scipy.fft import fftn, ifftn
N = int(sys.argv[1]); t0 = time.time(); rng = np.random.default_rng(0); c = N//2
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); I2 = np.eye(2)
# --- the particle: massless links in random opposite pairs
v = rng.normal(size=(6, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; w = rng.random(6); w /= 2*w.sum(); P = 0; dets = []
for e, u in zip(np.r_[w, w], np.r_[v, -v]): L = e*(I2+np.einsum("a,aij", u, S)); dets.append(abs(np.linalg.det(L))); P = P+L
m = np.sqrt(np.linalg.det(P).real); print(f"particle: 12 links, largest single det {max(dets):.1e}; det of the sum {np.linalg.det(P).real:.4f}, so mass {m:.4f}; P - m I {abs(P-m*I2).max():.1e}")
# --- clock speed = sqrt(det)/(trace/2), spatial speed = |traceless part|/(trace/2), for light links wound at angle al around a tube
def speeds(Q): E_ = np.trace(Q).real/2; return np.sqrt(max(np.linalg.det(Q).real, 0))/E_, np.linalg.norm([np.trace(Q@x).real/2 for x in S])/E_
for al in (0, 30, 60, 90):
    A = np.radians(al); ph = np.arange(24)*2*np.pi/24; Q = sum(I2+np.sin(A)*(np.cos(f)*S[0]+np.sin(f)*S[1])+np.cos(A)*S[2] for f in ph)/24
    ck, sp = speeds(Q); print(f"winding angle {al:2d} deg: clock speed {ck:.3f}, spatial speed {sp:.3f}, squares add to {ck**2+sp**2:.3f}")
# --- settle: least squared leftover twist with the particle's total fixed (exact solution by Fourier transform)
q = 2*np.pi*np.fft.fftfreq(N); f1 = np.exp(1j*q)-1; F = np.stack(np.meshgrid(f1, f1, f1, indexing="ij")); lap = (abs(F)**2).sum(0); lap[0, 0, 0] = 1
Z = np.zeros((N, N, N)); d = lambda f, i: np.roll(f, -1, i)-f
def solve(MB, ME):
    om = np.zeros((3, 3, N, N, N)); a = np.zeros((3, N, N, N))      # om[axis][link direction], a[axis]
    for k in range(3):
        L = Z.copy(); e = np.eye(3, dtype=int)[k]; L[c, c, c] = .5; L[tuple(np.array([c]*3)+e)] = .5   # loops with normal k (two faces)
        h = MB*fftn(L)/lap; h[0, 0, 0] = 0
        for i, s in (((k+1) % 3, 1), ((k+2) % 3, -1)): om[k][i] = s*ifftn(np.conj(F[(k+2) % 3 if s == 1 else (k+1) % 3])*-1*h).real*-1
        L = Z.copy(); L[c, c, c] = .5; L[tuple(np.array([c]*3)-e)] = .5                                # tick loops along k
        h = ME*fftn(L)/lap*np.conj(F[k]); h[0, 0, 0] = 0; a[k] = ifftn(h).real
    return om, a
def expm(x, kind):                                                  # 2x2 exponentials: rotation exp(i x.s/2), tilt exp(x.s/2)
    n = np.sqrt((x**2).sum(0))+1e-300; X = np.einsum("a...,aij->...ij", x/n, S); C, D = (np.cos(n/2), 1j*np.sin(n/2)) if kind == "rot" else (np.cosh(n/2), np.sinh(n/2))
    C, D = np.asarray(C), np.asarray(D); return C[..., None, None]*I2+D[..., None, None]*X
dag = lambda A: np.conj(np.swapaxes(A, -1, -2)); part = lambda W, re: np.einsum("...ij,aji->a...", W, S).real if re else np.einsum("...ij,aji->a...", W, S).imag
def loops(om, a):
    U = [expm(om[:, i], "rot") for i in range(3)]; T = expm(a, "tilt"); Ti = np.linalg.inv(T); B = np.zeros((3, 3, N, N, N)); E = np.zeros((3, 3, N, N, N))
    for n_ in range(3):
        i, j = (n_+1) % 3, (n_+2) % 3; W = U[i]@np.roll(U[j], -1, i)@dag(np.roll(U[i], -1, j))@dag(U[j]); B[:, n_] = part(W, False)
        W = U[n_]@np.roll(T, -1, n_)@dag(U[n_])@Ti; E[:, n_] = part(W, True)
    return U, T, B, E
eps = 1e-3*m; om, a = solve(eps, 1.0*eps); U, T, B, E = loops(om, a)
Bc = np.stack([(B[:, i]+np.roll(B[:, i], -1, i+1))/2 for i in range(3)], 1); Ec = np.stack([(E[:, i]+np.roll(E[:, i], 1, i+1))/2 for i in range(3)], 1)
g = np.indices((N,)*3)-c; r = np.sqrt((g**2).sum(0)); r[c, c, c] = 1; tB, tE = np.trace(Bc), np.trace(Ec); near = r < 3.5; QB, QE = tB[near].sum(), tE[near].sum()
Bc /= QB; Ec /= QE; B1 = B/QB; print(f"loops from matrix products: rotation total {QB/eps:.3f}, tilt total {QE/eps:.3f} (per unit load)")
# --- light rule: a light link in any direction k gets no net focusing in empty space:  (trB-B_kk) + s (trE-E_kk) = 0
sh = (r > 5) & (r < N/6); K = rng.normal(size=(40, 3)); K /= np.linalg.norm(K, axis=1)[:, None]
fB = np.array([(np.trace(Bc)-np.einsum("a,abxyz,b", k, Bc, k))[sh] for k in K]); fE = np.array([(np.trace(Ec)-np.einsum("a,abxyz,b", k, Ec, k))[sh] for k in K])
s = -(fB*fE).sum()/(fE**2).sum(); print(f"light rule fixes tilt : rotation total = {s:.3f} (GR 0.5); focusing left over in empty space {np.sqrt(((fB+s*fE)**2).mean()/(fB**2).mean()):.1%} of the rotation part alone")
R = np.array([5, 6, 7.5, 9, 11, 13]); R = R[R < N/6]; n = g/r; ar = np.array([(a*n).sum(0)[abs(r-x) < .5].mean() for x in R])/QE*s
print("clock tilt x 4 pi r^2 / (GR value, total rotation/2):", (abs(ar)*4*np.pi*R**2*2).round(3), " falls as r^%.2f (GR -2, i.e. clock rate 1/r)" % np.polyfit(np.log(R), np.log(abs(ar)), 1)[0])
# --- closure: do displacements still add up around loops?  Delta_i + U_i Delta_j U_i^-1 = Delta_j + U_j Delta_i U_j^-1
w1 = om/QB; res = []; mag = []; BAD = []; TT = []
for ax in range(3):
    Tq = np.zeros((3, N, N, N))
    for n_ in range(3):
        i, j = (n_+1) % 3, (n_+2) % 3; X = lambda W, k: sum(np.linalg.det(np.eye(3)[[ax, p, k]])*W[p] for p in range(3))    # (w x e_k)_ax
        Tq[n_] = (X(w1[:, i], j)-X(w1[:, j], i))
    h = np.stack([fftn(x) for x in Tq]); dv = sum(F[i]*h[i] for i in range(3)); bad = np.stack([ifftn(np.conj(F[i])*dv/lap).real for i in range(3)]); BAD += list(bad); TT += list(Tq); res.append((bad**2)[:, r > 4].sum()); mag.append((Tq**2)[:, r > 4].sum())
for r1 in (4, 8, 12):
    if r1 < N/5: print(f"   closure mismatch left beyond r={r1}: {np.sqrt(sum((x**2)[r > r1].sum() for x in BAD)/sum((x**2)[r > r1].sum() for x in TT)):.1%}")
print(f"closure: part of the link mismatch that no choice of displacements can absorb {np.sqrt(sum(res)/sum(mag)):.1%}; without letting displacements change 100%")
# --- light: carry psi=(1,0) along z through space link x tick at every step; compare paths at different distance
om2, a2 = om/QB*2e-3, a/QE*s*2e-3; GM = 2e-3/(8*np.pi)
def bend(b, rot=1, tilt=1):
    M = I2.astype(complex)
    for z in range(N):
        x = (slice(None), c+b, c, z); M = expm(tilt*a2[x], "tilt")@expm(rot*om2[(slice(None), 2, c+b, c, z)], "rot")@M
    p = M@np.array([1, 0]); return 2*(p[1]/p[0])
bs = [b for b in (4, 5, 6, 8, 10, 12, 16) if b < N/5]
kx = 2-2*np.cos(q); l2 = kx[:, None]+kx[None]; l2[0, 0] = 1; D2 = np.zeros((N, N)); D2[c, c] = 1; g2 = fftn(D2)/l2; g2[0, 0] = 0; g2 = ifftn(g2).real*2*np.pi
out = []
for b in bs:
    x = bend(b); y = bend(b, 1, 0); z = bend(b, 0, 1); gr = 4*GM*(g2[c+b-1, c]-g2[c+b+1, c])/2; out.append((abs(x)/gr, abs(y)/gr, abs(z)/gr, gr*b/(4*GM)))
print("light bending / GR   at b =", bs); o = np.array(out)
for nm, k in (("rotation + tilt", 0), ("rotation only", 1), ("tilt only", 2)): print(f"   {nm:16s}", o[:, k].round(3))
print("   (GR in this periodic box / 4GM/b:", o[:, 3].round(3), ")"); print("   raw rotation, tilt at first b:", bend(bs[0], 1, 0), bend(bs[0], 0, 1))
print(f"{time.time()-t0:.0f}s")
