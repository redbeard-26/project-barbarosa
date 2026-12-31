import json,sys,numpy as np
from collections import defaultdict
H=3.2; g=defaultdict(list)
def r2(s,y):
    A=np.c_[s,np.ones_like(s)];e=y-A@np.linalg.lstsq(A,y,rcond=None)[0];return 1-e@e/((y-y.mean())@(y-y.mean()))
for l in open(sys.argv[1]):
    r=json.loads(l);B=np.array(r['B'])[:6];L=np.log((np.hypot(H,B)+H)/B)
    for a,c in zip(r['line'],r['clock']): g[r['F'],r['SIG']].append((4*H*(2*np.array(a)-np.array(c))[:6],8*H*np.array(a)[:6]))
for k,v in g.items():
    ref=np.mean([y for y,_ in g[0,1]],0); Y=np.array([y for y,_ in v]); rr=np.array([[r2(L,y),r2(B,y)] for y in Y])
    print(k,"paths",len(Y),"R2log mean %.4f min %.4f | R2lin mean %.4f | path-mean curve R2log %.4f R2lin %.4f"%(rr[:,0].mean(),rr[:,0].min(),rr[:,1].mean(),r2(L,Y.mean(0)),r2(B,Y.mean(0))))
    print("   delay/uniform mean",np.round(Y.mean(0)/ref,2),"path scatter %",np.round(100*Y.std(0,ddof=1)/Y.mean(0)).astype(int))
