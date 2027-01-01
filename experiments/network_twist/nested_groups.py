"""Groups of groups in the 2x2 / RCHO picture. Exact algebra plus small random checks."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
from collections import defaultdict
rng = np.random.default_rng(0); S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
H = lambda E, p: E*np.eye(2)+np.einsum("a,aij", p, S); m2 = lambda P: np.linalg.det(P).real
def part(E, m): v = rng.normal(size=3); v *= math.sqrt(E*E-m*m)/np.linalg.norm(v); return H(E, v)
# 1. nesting: mass^2 of a group = sum of parts' own mass^2 + pairwise mismatch; same answer however the parts are grouped
leaves = [part(rng.uniform(1, 2), .05) for _ in range(27)]; P = sum(leaves)
mis = lambda A, B: m2(A+B)-m2(A)-m2(B)
lev = [sum(leaves[i:i+3]) for i in range(0, 27, 3)]; lev2 = [sum(lev[i:i+3]) for i in range(0, 9, 3)]
f = lambda L: sum(map(m2, L))+sum(mis(a, b) for a, b in itertools.combinations(L, 2))
print("1 mass^2 of the whole: direct %.6f | from 3 big groups %.6f | from 9 groups %.6f | from 27 parts %.6f" % (m2(P), f(lev2), f(lev), f(leaves)))
# 2. error from calling the parts massless
print("2 parts with mass/energy = x treated as massless: relative error of group mass")
for x in (.3, .1, .03, .01):
    e = []
    for _ in range(400):
        v = rng.normal(size=(6, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        a = sum(H(1, u*math.sqrt(1-x*x)) for u in v); b = sum(H(1, u) for u in v); e.append(abs(m2(b)**.5/m2(a)**.5-1))
    print(f"   x={x}: {np.mean(e):.2e}   error/x^2 = {np.mean(e)/x**2:.3f}")
# 3. sums of positive parts never weigh less than the parts
r = min(m2(sum(q))**.5/sum(m2(a)**.5 for a in q) for q in ([part(rng.uniform(1, 3), rng.uniform(.2, 1)) for _ in range(rng.integers(2, 6))] for _ in range(20000)))
print(f"3 smallest (group mass)/(sum of part masses) in 20000 groups without link energy: {r:.4f}")
# 4. RCHO one generation, left-handed Weyl list: name, colour triality, weak T3 parity(2*T), Y, Q
F = [("nu_L", 0, 1, Fr(-1, 2), 0), ("e_L", 0, 1, Fr(-1, 2), -1), ("u_L", 1, 1, Fr(1, 6), Fr(2, 3)), ("d_L", 1, 1, Fr(1, 6), Fr(-1, 3)),
     ("u_R^c", 2, 0, Fr(-2, 3), Fr(-2, 3)), ("d_R^c", 2, 0, Fr(1, 3), Fr(1, 3)), ("e_R^c", 0, 0, Fr(1), Fr(1)), ("nu_R^c", 0, 0, Fr(0), Fr(0))]
A = F+[(n+"*", (-t) % 3, w, -y, -Fr(q)) for n, t, w, y, q in F]
bad = tot = 0; col = 0; sixth = 0
for k in range(1, 6):
    for c in itertools.combinations_with_replacement(range(16), k):
        g = [A[i] for i in c]; t = sum(a[1] for a in g) % 3; Q = sum(Fr(a[4]) for a in g); tot += 1
        if (Q-Fr(2*t, 3)).denominator != 1: bad += 1
        if t == 0: col += 1; sixth += Q.denominator != 1
print(f"4 {tot} groups of 1-5 RCHO parts: charge not fixed (mod 1) by colour type: {bad}; colour-neutral groups {col}, with fractional charge {sixth}")
n = {q[0]: 0 for q in F}; ex = {}
for k in (3,):
    for c in itertools.combinations_with_replacement(range(16), k):
        g = [A[i] for i in c]; key = (sum(a[1] for a in g) % 3, sum(a[2] for a in g) % 2, sum(a[3] for a in g), sum(Fr(a[4]) for a in g))
        for q in F:
            if key == (q[1], q[2], q[3], Fr(q[4])): n[q[0]] += 1; 
print("   ways three RCHO parts can carry each particle's labels (color type, weak parity, Y, Q):", n)
# 5. the two halves of a massive particle in RCHO
for nm, L, Rc in (("e", "e_L", "e_R^c"), ("u", "u_L", "u_R^c"), ("d", "d_L", "d_R^c")):
    d = {q[0]: q for q in F}; l, r_ = Fr(d[L][4]), -Fr(d[Rc][4]); print(f"5 {nm}: left half Q={l}, right half Q={r_}; adding halves would give {l+r_}, weighting them gives {(l+r_)/2}; hypercharges {d[L][3]} and {-d[Rc][3]} differ")
# 6. closed-wave masses: mismatch amplitudes around the 3-step loop add with phases and nearly cancel for the electron
z = [1+math.sqrt(2)*math.cos(2*math.pi*k/3-2/9) for k in range(3)]; s = sorted(abs(a) for a in z); print("6 closed-wave amplitudes", [round(a, 5) for a in z], "mass ratios mu/e %.3f tau/mu %.3f" % ((s[1]/s[0])**2, (s[2]/s[1])**2))
