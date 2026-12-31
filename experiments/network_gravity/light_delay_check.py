# source's own dense code, with the mass inserted as a real node, vs. the linear passive-node shortcut (same network)
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np, indirect_curvature_falsification as src
rng=np.random.default_rng(42); d=rng.normal(size=(1600,3)); d/=np.linalg.norm(d,axis=1)[:,None]; sea=d*(7.5*rng.random(1600)**(1/3))[:,None]
e=np.array([[-3.2,0,0],[3.2,0,0]]); st=src.traceless_herm2
mu,g,l=src.build_network_operators(st(sea)); Li=np.linalg.inv(l)
gg=lambda p:(lambda w:w/w.sum())(np.exp(-((sea-p)**2).sum(1)/2/1.35**2))
sl=np.linalg.norm(sea-e[0],axis=1)+np.linalg.norm(sea-e[1],axis=1)-6.4; w=np.exp(-sl/.3); w/=w.sum()
for b in [3.2,2.2,1.5,1.,.65,.4]:
    c=np.vstack([sea,e,[[0,0,b]]]); m,_,L=src.build_network_operators(st(c)); r=np.zeros(1603); r[-1]=.35; p=np.linalg.solve(L,r)
    full=src.round_trip_echo(st(c)[1600],st(c)[1601],eps_a=p[1600],eps_b=p[1601],eps_ab=w@p[:1600])[0]-12.8
    f=.35*Li@gg(np.array([0,0,b])); short=12.8*(2*w@f-.5*(gg(e[0])@f+gg(e[1])@f))
    print(b,round(full,5),round(short,5),round(short/full,3))
