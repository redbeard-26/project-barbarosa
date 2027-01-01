"""Ways for a network to hold curvature. All options go through the same readout:
  region = nodes near a centre; labels = the three numbers that best fit the region's echo distances;
  frame change between two overlapping regions = best rotation matching their shared nodes;
  twist = leftover rotation after a loop of regions.
Positions are used only to generate link delays. The readout sees delays (and clock readings) only.

Options
  A  one 3-number state per node, delay = difference of states
  B  each link has its own delay
  C  one state per node in more than three dimensions, delay = difference, only near nodes linked
  D  explicit frame change on each link
Pass marks, set before running:
  flat control below 1% of the curved value; twist within 10% of the known curvature of the space;
  around a mass: across/along curvature 1 : -0.5 within 10%, and total zero within 10% of the largest."""
import numpy as np, sys
def mds(D,k=3):
    n=len(D);J=np.eye(n)-1/n;w,v=np.linalg.eigh(-.5*J@D**2@J);return v[:,-k:]*np.sqrt(np.maximum(w[-k:],0)),w[::-1]
def turn(X,Y):                       # best orthogonal map X -> Y
    u,_,vt=np.linalg.svd((X-X.mean(0)).T@(Y-Y.mean(0)));return u@vt
def loop(dist,regions):              # regions: list of index arrays, closed loop
    ch=[mds(dist(r,r))[0] for r in regions];W=np.eye(3)
    for a in range(len(regions)):
        b=(a+1)%len(regions);c,ia,ib=np.intersect1d(regions[a],regions[b],return_indices=True)
        assert len(c)>=8;W=W@turn(ch[a][ia],ch[b][ib])
    A=(W-W.T)/2;s=np.linalg.norm(A)/2**.5
    return np.arctan2(s,(np.trace(W)-1)/2),W,ch
