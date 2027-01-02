"""B-TEST-007-02: distinct concepts of rank, action and causal geometry."""
import numpy as np
import scipy
import cfs_causal_action_bridge_test as m

rng = np.random.default_rng(20270102)
h = m.sample_gue2_states(rng, 6, scale=2.95)
u = m.sample_haar_frames(rng, 6, m_wires=6)
_, _, g = m.cfs_subspace_action_and_grad(u, h)

def retract(v):
    a, _, b = np.linalg.svd(v, full_matrices=False)
    return a @ b

d = rng.normal(size=u.shape) + 1j * rng.normal(size=u.shape)
d -= u @ (np.swapaxes(u.conj(), -1, -2) @ d)
d /= np.linalg.norm(d)
def f(v):
    return m.cfs_subspace_action_and_grad(retract(v), h)[0]
eps = 1e-5
fd = (f(u + eps*d) - f(u - eps*d)) / (2*eps)
frozen = 2 * np.real(np.vdot(g, d))
aligned = np.broadcast_to(np.eye(6, 2, dtype=complex), (6, 6, 2)).copy()
identical = np.broadcast_to(np.eye(2, dtype=complex), (6, 2, 2)).copy()
a = m.cfs_subspace_action_and_grad(aligned, h)[:2]
b = m.cfs_subspace_action_and_grad(aligned, identical)[:2]
p = m.I4
lag, _ = m.finster_lagrangian_from_closed_chain(p @ m.omega4_adjoint(p))
print("numpy", np.__version__, "scipy", scipy.__version__)
print("full FD", fd, "frozen gradient", frozen)
print("aligned distinct/identical clocks", a, b)
print("timelike det=1, alpha=0, beta=1, L", lag)
assert fd > 0 and frozen < 0
assert np.allclose(a, (0, 0)) and np.allclose(b, (0, 0))
assert lag == 0
