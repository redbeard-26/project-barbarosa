"""Check of the repo's formula for gravity's strength: F_EM/F_grav for two protons = alpha N (proton Compton length)/R,
with N particles inside the Hubble radius R (research/notes/2026-12-30-mass-spacetime-bridge.md, section 5.4)."""
from math import pi
G,c,hb,m,R,al=6.674e-11,2.998e8,1.0546e-34,1.6726e-27,1.37e26,1/137.036
measured=al*hb*c/(G*m*m);lam=hb/(m*c);N_all=3*(c/R)**2/(8*pi*G)*4/3*pi*R**3/m
print('measured ratio %.3g'%measured)
for name,N in(('N = 1e80, as in the note',1e80),('all energy inside R, flat universe',N_all),('all matter (31%)',.31*N_all),('ordinary matter (4.9%)',.049*N_all)):
    print('%-36s N = %.2g  formula %.3g  formula/measured %.2f'%(name,N,al*N*lam/R,al*N*lam/R/measured))
