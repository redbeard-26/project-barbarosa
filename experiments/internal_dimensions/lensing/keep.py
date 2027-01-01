"""B-TEST-004-23: lensing with thresholded singular-value normalization.
Each inter-column matrix replaces singular values > 0.5 with 1, retaining the smaller values.
This is not generally unitary; edge attenuation and body masking remain. Delays match B-TEST-004-22."""
import sys,time,numpy as np
from scipy.special import hankel1
from multiprocessing import Pool
from read import read
GM,W,NX,NY,BODY,KEEP=.01125,30.,200,300,.05,1
YLO,YHI,YS=-.38,.72,.3
def delay(dx,y1,y0,x1,x0,gm,w):
    r1=np.hypot(x1,y1)[:,None];r0=np.hypot(x0,y0)[None];d=y1[:,None]-y0[None];L=np.hypot(dx,d)
    h1=np.sqrt(2*gm/np.maximum(r1,.01))/w;h0=np.sqrt(2*gm/np.maximum(r0,.01))/w;T=L
    for _ in range(4): T=np.sqrt(L*L+h1*h1+h0*h0-2*h1*h0*np.cos(w*(T+r1-r0)))
    return T,L
def run(a):
    O,gm,w,nx,ny,body,keep=a
    dy=(YHI-YLO)/ny;dx=2/nx;y=YLO+(np.arange(ny)+.5)*dy
    e=np.minimum(y-YLO,YHI-y)/.12;edge=np.where(e<1,np.sin(np.pi/2*np.clip(e,0,1))**(35*dx),1)
    K=None
    for a in range(nx):
        x1=-1+(a+1)*dx;src=np.array([YS]) if a==0 else y
        T,L=delay(dx,y,src,x1,x1-dx,gm,w)
        M=.5j*O*dx/L*hankel1(1,O*L)*np.exp(1j*O*(T-L))
        if a==0: K=M[:,0]
        else:
            M=M*dy
            if keep:
                U,s,V=np.linalg.svd(M);M=(U*np.where(s>.5,1,s))@V
            K=M@K
        K=K*edge*(np.hypot(x1,y)>=body)
    return [(yy,O,k.real,k.imag) for yy,k in zip(y,K) if abs(yy)<.08]
def go(name,gm=GM,w=W,nx=NX,ny=NY,body=BODY,keep=1,nf=16,o0=300,do=20):
    t=time.time()
    with Pool(4) as p: r=p.map(run,[(o0+i*do,gm,w,nx,ny,body,keep) for i in range(nf)],chunksize=1)
    q=sorted(z for b in r for z in b)
    print(f'{name} ({time.time()-t:.0f}s)')
    for p in read('\n'.join('%.6f %.3f %.6e %.6e'%z for z in q),1.99,min(2.29,1.986+2*np.pi/do)): print('   strength %.2f  time %.3f  direction %+.3f'%p)
    sys.stdout.flush()
if __name__=='__main__':
    for nx in(100,200): go(f'keeps everything, {nx} columns',nx=nx)
    for nx in(100,200,400): go(f'plain links, {nx} columns',nx=nx,keep=0)
    go('keeps everything, no mass, 200 columns',gm=0,nx=200)
    go('keeps everything, half the mass, body .025, 200 columns',gm=GM/2,nx=200,body=.025)
    go('keeps everything, 400 columns',nx=400)
    go('keeps everything, half the mass, body .05, 200 columns',gm=GM/2,nx=200)
