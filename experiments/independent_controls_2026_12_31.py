#!/usr/bin/env python3
"""Independent controls for the imported benchmark scripts (B-TEST-004-01, B-TEST-006-06 .. 09).

Imports the unchanged source scripts and varies one premise at a time.
Usage: python3 experiments/independent_controls_2026_12_31.py [screening crowd floor shapiro delay_exact color crossover tail trees]
No argument runs every control. Lengths, couplings and densities are the sources' toy units.
"""
from __future__ import annotations
import importlib.util
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ball(rng, n, r, r_in=0.0):
    d = rng.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    return d * ((r_in**3 + rng.random(n) * (r**3 - r_in**3)) ** (1 / 3))[:, None]


def gauss(x, y, ell, kappa=0.15):
    d2 = np.maximum((x**2).sum(1)[:, None] + (y**2).sum(1)[None] - 2 * x @ y.T, 0)
    return kappa * np.exp(-0.5 * d2 / ell**2)


def pinned(rng, coords, r, density, ell, width=3.0):
    """Massless interior graph Laplacian; the only sink is links to an exterior shell."""
    r_out = r + width * ell
    shell = ball(rng, int(round(density * 4 / 3 * np.pi * (r_out**3 - r**3))), r_out, r)
    g = gauss(coords, coords, ell)
    np.fill_diagonal(g, 0)
    leak = gauss(coords, shell, ell).sum(1)
    return np.diag(g.sum(1) + leak) - g


def r2_affine(x, y):
    a = np.column_stack([x, np.ones_like(x)])
    res = y - a @ np.linalg.lstsq(a, y, rcond=None)[0]
    return 1 - res @ res / np.sum((y - y.mean()) ** 2)


def slopes(x, y):
    return np.diff(np.log(y)) / np.diff(np.log(x))


def diffusion(density, ell, kappa=0.15):
    """Continuum stiffness of the Gaussian graph Laplacian: L -> -D grad^2, D = (1/2)(1/3) sum G r^2."""
    return 0.5 * kappa * density * (2 * np.pi) ** 1.5 * ell**5


def fmt(v, n=3):
    return "[" + ", ".join(f"{q:.{n}f}" for q in np.asarray(v)) + "]"


def screening():
    print("\n[SCREENING] Q04: is the multi-hop tail 1/mu, or a screened exp(-mu/xi)/mu?")
    src = load("indirect_curvature_falsification")
    ell, r_box, n = 1.35, 7.5, 1600
    density = n / (4 / 3 * np.pi * r_box**3)
    rows = {"source": [], "massless": []}
    for seed in (42, 1, 2, 3, 4):
        rng = np.random.default_rng(seed)
        c = np.vstack([ball(rng, n, r_box), np.zeros((1, 3))])
        _, g, l_src = src.build_network_operators(src.traceless_herm2(c), ell, 0.15)
        onsite = np.diag(l_src) - g.sum(1)
        mu = np.linalg.norm(c[:-1], axis=1)
        inner = mu < r_box / 2
        for key, l in (("source", l_src), ("massless", pinned(rng, c, r_box, density, ell))):
            rhs = np.zeros(n + 1)
            rhs[-1] = 1
            phi = np.linalg.solve(l, rhs)[:-1]
            m = (mu >= 1.4) & (mu <= 5.5)
            x, y = mu[m], phi[m]
            f = lambda k: -r2_affine(np.exp(-k * x) / x, y)
            k = minimize_scalar(f, bounds=(0, 3), method="bounded").x
            k1, k0 = np.polyfit(1 / x, y, 1)
            amp = 1 / (4 * np.pi * diffusion(density, ell) * density)  # unit source on one node = delta / density
            rows[key].append((np.linalg.eigvalsh(l)[0], onsite[:-1][inner].mean() if key == "source" else 0.0,
                              r2_affine(1 / x, y), -f(k), k,
                              np.polyfit(np.log(x), np.log(np.maximum(y, 1e-300)), 1)[0],
                              k1 / amp, -k1 / k0))
    print("  operator  | min eig | mean interior on-site mass | R2 1/mu | R2 Yukawa | fitted 1/xi | raw log-log slope"
          " | 1/mu coefficient / continuum 1/(4 pi D rho) | radius where the fit reaches zero (box 7.5)")
    for key, r in rows.items():
        r = np.array(r)
        print(f"  {key:9s} | " + " | ".join(f"{a:.4f}+-{b:.4f}" for a, b in zip(r.mean(0), r.std(0, ddof=1))))


def crowd():
    print("\n[CROWD] Q14: does background/pair load keep growing as N^(2/3) at constant density?")
    src = load("em_gravity_ratio_test")
    ell, density = 1.35, 300 / (4 / 3 * np.pi * 4.2**3)
    ns = np.array([300, 600, 1200, 2400, 4800])
    mass = []
    out = {"source": [], "massless": []}
    for n in ns:
        r = 4.2 * (n / 300) ** (1 / 3)
        vals = {"source": [], "massless": []}
        for seed in range(4):
            rng = np.random.default_rng([seed, n])
            c = np.vstack([ball(rng, n, r), [[-1, 0, 0], [1, 0, 0]]])
            rhs = np.zeros(n + 2)
            rhs[-1] = 1
            for key in vals:
                l = (src.build_degree_balanced_operator(src.traceless_herm2(c), ell, 0.15)[1]
                     if key == "source" else pinned(rng, c, r, density, ell))
                if key == "source" and n == ns[-1]:
                    off = gauss(c, c, ell); np.fill_diagonal(off, 0)
                    mass.append((np.diag(l) - off.sum(1))[np.linalg.norm(c, axis=1) < r / 2].mean())
                g = np.linalg.solve(l, rhs)
                vals[key].append(g[:n].sum() / g[n])
        for key in vals:
            out[key].append((np.mean(vals[key]), np.std(vals[key], ddof=1) / 2))
    for key, v in out.items():
        v = np.array(v)
        print(f"  {key:9s} load/pair {fmt(v[:, 0], 1)} (s.e. {fmt(v[:, 1], 1)})")
        print(f"  {'':9s} local exponents {fmt(slopes(ns, v[:, 0]))}; overall "
              f"{np.polyfit(np.log(ns), np.log(v[:, 0]), 1)[0]:.3f}; target 0.667; saturation 0")
    d = diffusion(density, ell)
    m = np.mean(mass)
    print(f"  interior on-site mass left in the source operator at N={ns[-1]}: {m:.4f}, so screening length sqrt(D/m) = {np.sqrt(d / m):.2f}")
    r = 4.2 * (ns / 300) ** (1 / 3)
    for delta in (0.5, 1.0):
        pred = 4 * np.pi * density / 6 * ((r + delta) ** 2 - 1) / (0.5 - 1 / (r + delta))
        print(f"  massless continuum prediction, extrapolation length {delta}: {fmt(pred, 1)}; exponents {fmt(slopes(ns, pred))} -> 0.667")


def floor():
    print("\n[FLOOR] Q06: exponent of the pinned-horizon floor beyond R=4 (density 1.10, ell 0.75)")
    rs = np.array([2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
    for ell in (0.75, 1.20):
        lam, se, pr, low = [], [], [], []
        for r in rs:
            v, p, dmin = [], [], []
            for seed in range(6 if r < 7 else 4):
                rng = np.random.default_rng([seed, int(r * 10), int(ell * 100)])
                n = int(round(1.10 * 4 / 3 * np.pi * r**3))
                l = pinned(rng, ball(rng, n, r), r, 1.10, ell, 2.2)
                w, u = np.linalg.eigh(l) if n < 700 else __import__("scipy.linalg").linalg.eigh(l, subset_by_index=[0, 0])
                v.append(w[0])
                p.append(1 / (n * np.sum(u[:, 0] ** 4)))
                dmin.append(np.diag(l).min())
            lam.append(np.mean(v)); se.append(np.std(v, ddof=1) / np.sqrt(len(v)))
            pr.append(np.mean(p)); low.append(np.mean(dmin))
        print(f"  ell={ell}: R           {fmt(rs, 1)}")
        print(f"    lambda_min          {fmt(lam, 4)}\n    s.e.                {fmt(se, 4)}")
        print(f"    R^2 lambda          {fmt(rs**2 * lam, 2)}\n    local exponent      {fmt(slopes(rs, lam))}")
        d = diffusion(1.10, ell)
        delta = np.pi * np.sqrt(d / np.array(lam)) - rs
        print(f"    pi^2 D = {np.pi**2 * d:.2f}; delta solving lambda = pi^2 D/(R+delta)^2: {fmt(delta, 2)}")
        print(f"    participation ratio {fmt(pr)}  (localized -> 1/N)")
        print(f"    smallest degree     {fmt(low, 4)}")


def shapiro():
    print("\n[SHAPIRO] Q04: does the chord delay single out the logarithm?")
    src = load("indirect_curvature_falsification")
    b = np.array([3.2, 2.2, 1.5, 1.0, 0.65, 0.40])
    h = 3.2
    shapes = {"GR log": np.log((np.sqrt(h * h + b * b) + h) / b), "linear b": b, "b^2": b * b,
              "Gaussian b (ell)": np.exp(-0.5 * (b / 1.35) ** 2), "1/b": 1 / b}
    res = {k: [] for k in shapes}
    surge = []
    for seed in (42, 1, 2, 3, 4):
        rng = np.random.default_rng(seed)
        sea = ball(rng, 1600, 7.5)
        ends = np.array([[-h, 0, 0], [h, 0, 0]])
        dl = []
        for bi in b:
            c = np.vstack([sea, ends, [[0, 0, bi]]])
            st = src.traceless_herm2(c)
            mu, _, l = src.build_network_operators(st, 1.35, 0.15)
            rhs = np.zeros(len(c)); rhs[-1] = 0.35
            pot = np.linalg.solve(l, rhs)
            w = np.exp(-(mu[:1600, 1600] + mu[:1600, 1601] - 2 * h) / 0.30)
            dt = src.round_trip_echo(st[1600], st[1601], eps_a=pot[1600], eps_b=pot[1601],
                                     eps_ab=float(w @ pot[:1600] / w.sum()))[0]
            dl.append(dt - 4 * h)
        dl = np.array(dl)
        surge.append(dl[-1] / dl[0])
        for k, s in shapes.items():
            res[k].append(r2_affine(s, dl))
    for k, v in res.items():
        print(f"  R2 vs {k:17s}: {np.mean(v):.4f} (min {min(v):.4f}, max {max(v):.4f})")
    print(f"  surge {np.mean(surge):.2f} (min {min(surge):.2f}, max {max(surge):.2f}); GR 3.15")


def delay_exact():
    print("\n[DELAY_EXACT] Q04: exact 1/r - 1/R potential (no network), source clock rule, two averaging choices")
    src = load("indirect_curvature_falsification")
    b = np.array([3.2, 2.2, 1.5, 1.0, 0.65, 0.40])
    h, box, c = 3.2, 7.5, 1e-4
    log = np.log((np.sqrt(h * h + b * b) + h) / b)
    rng = np.random.default_rng(0)
    pts = ball(rng, 4_000_000, box)
    ends = np.array([[-h, 0, 0], [h, 0, 0]])
    slack = np.linalg.norm(pts - ends[0], axis=1) + np.linalg.norm(pts - ends[1], axis=1) - 2 * h
    w = np.exp(-slack / 0.30)
    st = src.traceless_herm2(ends)
    line = np.column_stack([np.linspace(-h, h, 20001), np.zeros((20001, 2))])
    pot = lambda x, bi: c * (1 / np.maximum(np.linalg.norm(x - [0, 0, bi], axis=1), 1e-9) - 1 / box)
    for name, avg in (("source tube exp(-slack/0.30)", lambda bi: w @ pot(pts, bi) / w.sum()),
                      ("uniform average along the path", lambda bi: pot(line, bi).mean())):
        d = []
        for bi in b:
            ea, eb = pot(ends, bi)
            d.append(src.round_trip_echo(st[0], st[1], eps_a=ea, eps_b=eb, eps_ab=float(avg(bi)))[0] - 4 * h)
        d = np.array(d)
        print(f"  {name:31s}: R2 GR log {r2_affine(log, d):.4f}; R2 linear b {r2_affine(b, d):.4f}; growth {d[-1] / d[0]:.2f}")


def color():
    print("\n[COLOR] Q15: is open-color propagation suppressed, or only its phase average?")
    rng = np.random.default_rng(7)
    n, mc = 800, 120
    c = np.vstack([ball(rng, n, 6.0), np.zeros((1, 3))])
    g = gauss(c, c, 1.35); np.fill_diagonal(g, 0)
    deg = g.sum(1)
    d = np.diag(np.maximum(deg, np.percentile(deg, 80)) + 1e-4).astype(complex)
    rhs = np.zeros(n + 1, complex); rhs[-1] = 1
    ref = np.abs(np.linalg.solve(d - g, rhs)[:n])
    mu = np.linalg.norm(c[:n], axis=1)
    sums = {k: [np.zeros(n, complex), np.zeros(n)] for k in ("source P G P", "similarity P G P^-1")}
    for _ in range(mc):
        p = np.exp(1j * rng.uniform(0, np.pi, n + 1))
        s1 = np.linalg.solve(d - p[:, None] * g * p[None], rhs)[:n]
        q = p * p
        s2 = (q * np.conj(q[-1]) * np.linalg.solve(d - g, rhs))[:n]
        for key, s in zip(sums, (s1, s2)):
            sums[key][0] += s / mc
            sums[key][1] += abs(s) ** 2 / mc
    print("  ratios to the clock-plane amplitude; |mean| noise floor is RMS/sqrt(120)")
    for key, (m, i) in sums.items():
        for lo, hi in ((0.5, 1.5), (2.5, 3.5), (4.5, 5.5)):
            b = (mu >= lo) & (mu < hi)
            print(f"  {key:20s} mu [{lo},{hi}): |mean| {abs(m[b]).mean() / ref[b].mean():.4f}  "
                  f"RMS {np.sqrt(i[b]).mean() / ref[b].mean():.4f}")


def crossover():
    print("\n[CROSSOVER] Q05: is the deceleration-to-acceleration crossover parameter-free?")
    src = load("dynamical_expansion_feedback_test")
    rng = np.random.default_rng(20261230)
    sea, sink, lam = src.build_background_sea_and_floor(rng, 650, 5.6, 0.85)
    a = np.linspace(1.35, 3.25, 14)
    e = np.mean([src.compute_emergent_matter_potential_curve(rng, sea, sink, a, 36, 0.85) for _ in range(3)], 0)
    print(f"  |E_grav(a0)| = {abs(e[0]):.4f}: the source divides E by this number, but leaves the floor {lam:.5f} unscaled")
    for label, amp in (("source, |E(a0)| set to 1", 1.0), ("unnormalized network energy", abs(e[0])),
                       ("|E(a0)| set to 0.1", 0.1), ("|E(a0)| set to 10", 10.0)):
        sp = CubicSpline(a, e / abs(e[0]) * amp)
        acc = lambda x: -sp(x, 1) + lam * x
        fine = np.linspace(a[0], a[-1], 4000)
        s = np.sign(acc(fine))
        i = np.flatnonzero((s[:-1] < 0) & (s[1:] > 0))
        verdict = f"crosses at a = {fine[i[0]]:.3f}" if len(i) else ("accelerates throughout" if s[0] > 0 else "decelerates throughout")
        print(f"  {label:30s}: {verdict} on the tabulated range")
    sp = CubicSpline(a, e / abs(e[0]))
    sol = solve_ivp(lambda t, y: [y[1], -sp(np.clip(y[0], a[0], a[-1]), 1) + lam * np.clip(y[0], a[0], a[-1])],
                    (0, 2.2), [a[0], math.sqrt(2 * (1 + 0.5 * lam * a[0] ** 2))], t_eval=np.linspace(0, 2.2, 60))
    x = sol.y[0]
    out = x > a[-1]
    print(f"  source trajectory ends at a = {x[-1]:.3f}; table ends at {a[-1]:.2f}; {out.sum()} of {len(x)} samples lie outside it")
    if out.any():
        j = np.flatnonzero(~out)[-1]
        acc = -sp(x[j], 1) + lam * x[j]
        print(f"  last in-range sample: a = {x[j]:.3f}, a'' = {acc:+.4f}, q = {-x[j] * acc / sol.y[1][j] ** 2:+.3f} (source prints q = -0.524)")
    v0 = math.sqrt(2 * abs(e[0]))
    esp = CubicSpline(a, e)
    s = solve_ivp(lambda t, y: [y[1], -esp(np.clip(y[0], a[0], a[-1]), 1)], (0, 5), [a[0], v0], max_step=0.01,
                  events=type("E", (), {"terminal": True, "__call__": lambda self, t, y: y[0] - a[-2]})())
    for k in (0.5, 2 / 3, 1.0):
        t0 = k * a[0] / v0
        print(f"  D1 exponent with assumed origin t0 = {k:.3f} a0/v0: {np.polyfit(np.log(s.t + t0), np.log(s.y[0]), 1)[0]:.3f}")
    fit = minimize_scalar(lambda t0: np.polyfit(np.log(s.t + t0), np.log(s.y[0]), 1, full=True)[1][0], bounds=(1e-3, 20 * a[0] / v0), method="bounded")
    print(f"  D1 exponent with the origin fitted: {np.polyfit(np.log(s.t + fit.x), np.log(s.y[0]), 1)[0]:.3f} (t0 = {fit.x * v0 / a[0]:.3f} a0/v0)")


def tail():
    print("\n[TAIL] Q11: exact boundary for |k/N - 0.30| >= 0.02 at N = 10000")
    lp = lambda k: (math.lgamma(10001) - math.lgamma(k + 1) - math.lgamma(10001 - k) + k * math.log(.3) + (10000 - k) * math.log(.7))
    p = [math.exp(lp(k)) for k in range(10001)]
    print(f"  integer mask k<=2800 or k>=3200: {math.fsum(p[:2801] + p[3200:]):.6e}")
    print(f"  float mask used by the source  : {math.fsum(q for k, q in enumerate(p) if abs(k / 10000 - .30) >= .02):.6e}")


def trees():
    print("\n[TREES] Q15: parenthesization coherence under uniform Catalan sampling")
    src = load("octonion_confinement_frustration_test")
    rng = np.random.default_rng(5)

    @lru_cache(None)
    def cat(n):
        return 1 if n < 2 else math.comb(2 * n - 2, n - 1) // n

    unit = np.eye(8, dtype=complex)
    table = np.array([[src.random_parenthesized_product(rng, [unit[i], unit[j]]) for j in range(8)] for i in range(8)])
    mul = lambda x, y: np.einsum("i,j,ijk", x, y, table)

    def uni(f):
        n = len(f)
        if n == 1:
            return f[0]
        w = np.array([cat(k) * cat(n - k) for k in range(1, n)], float)
        k = 1 + rng.choice(n - 1, p=w / w.sum())
        return mul(uni(f[:k]), uni(f[k:]))

    for m in (3, 5, 8, 12):
        merge, catal, left = [], [], []
        for _ in range(40):
            f = np.zeros((m, 8), complex)
            r = rng.normal(size=(m, 6)); f[:, 1:7] = r / np.linalg.norm(r, axis=1, keepdims=True)
            f = list(f)
            merge.append(np.linalg.norm(np.mean([src.random_parenthesized_product(rng, f) for _ in range(30)], 0)))
            catal.append(np.linalg.norm(np.mean([uni(f) for _ in range(30)], 0)))
        print(f"  m={m:2d}: source merge sampler {np.mean(merge):.3f}; uniform Catalan {np.mean(catal):.3f}; 30-sample noise floor {30**-.5:.3f}")


ALL = dict(screening=screening, crowd=crowd, floor=floor, shapiro=shapiro, delay_exact=delay_exact, color=color, crossover=crossover, tail=tail, trees=trees)
if __name__ == "__main__":
    for name in sys.argv[1:] or ALL:
        ALL[name]()
