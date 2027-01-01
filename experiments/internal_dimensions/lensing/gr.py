"""GR targets: exact light paths around one mass (Schwarzschild), telescope at (1,y), source at (-1,ys)."""
import numpy as np
def ray(b,m,r0,ang,n=4000):           # start at r0 moving inward with impact parameter b, sweep angle ang; return 1/r and elapsed time
    u=1/r0;p=np.sqrt(max(1/b**2-u*u+2*m*u**3,0));h=ang/n;t=0.
    f=lambda u,p:(p,3*m*u*u-u,1/(b*u*u*(1-2*m*u)))
    for _ in range(n):
        a=f(u,p);c=f(u+h/2*a[0],p+h/2*a[1]);d=f(u+h/2*c[0],p+h/2*c[1]);e=f(u+h*d[0],p+h*d[1])
        u+=h/6*(a[0]+2*c[0]+2*d[0]+e[0]);p+=h/6*(a[1]+2*c[1]+2*d[1]+e[1]);t+=h/6*(a[2]+2*c[2]+2*d[2]+e[2])
        if u<=1e-3 or u>1/(3*m): return u,np.nan
    return u,t
def image(y,ys,m,side):
    r0=np.hypot(1,y);rs=np.hypot(1,ys);aT=np.arctan2(y,1);aS=np.arctan2(ys,-1)
    ang=(aS-aT) if side>0 else 2*np.pi-(aS-aT)
    lo,hi=5.5*m,.95*min(r0,1.)                       # larger b: bends less, ends farther out (smaller u)
    for _ in range(45):
        b=(lo+hi)/2;u,_t=ray(b,m,r0,ang,600)
        if u>1/rs: lo=b
        else: hi=b
    u,t=ray(b,m,r0,ang);return b,t
def targets(ys,m,ytel):
    out={}
    for s in(1,-1):
        q=[image(y,ys,m,s) for y in ytel];out[s]=(np.array([a for a,_ in q]),np.array([c for _,c in q]))
    return out
if __name__=='__main__':
    for m in(.01125,):
        y=np.array([-.01,0,.01]);T=targets(.3,m,y);d=T[-1][1]-T[1][1]
        for s in(1,-1): print('image',s,'impact parameter',T[s][0][1],'time',T[s][1][1],'direction (dt/dy)',(T[s][1][2]-T[s][1][0])/.02)
        print('time difference',d[1],'weak-field formula',4*m*(.5*np.sqrt(5)+np.log((np.sqrt(5)+1)/(np.sqrt(5)-1))))
