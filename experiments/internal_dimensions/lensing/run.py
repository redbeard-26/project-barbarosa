"""B-TEST-004-22: add every path from a star to a telescope, with a phase on each link, and read the images.
Usage: python3 run.py near | every | size | plain | gr     (about 1 to 3 minutes each on 4 cores; needs gcc with OpenMP)"""
import os,subprocess,sys,time
import numpy as np
from read import read
here=os.path.dirname(os.path.abspath(__file__));M=.01125
def build(nf):
    exe=f'{here}/paths{nf}'
    if not os.path.exists(exe): subprocess.run(['gcc',f'-DNF={nf}','-Ofast','-march=native','-fopenmp','-o',exe,f'{here}/paths.c','-lm'],check=True)
    return exe
def go(name,near,gm,w,kr,clock,nx,ny,body,flux=1,nf=40,o0=800,do=20):
    t=time.time();a=(near,gm,w,kr,0,clock,nx,ny,body,o0,do,flux)
    o=subprocess.run([build(nf)]+[str(x) for x in a],capture_output=True,text=True,check=True).stdout
    print(f'{name} ({time.time()-t:.0f}s)')
    for p in read(o,1.99,min(2.29,1.986+2*np.pi/do)): print('   strength %.2f  time %.3f  direction %+.3f'%p)
    sys.stdout.flush()
def gr():
    from gr import image
    e=.004
    for m in(M,M/2):
        q=[]
        for s in(1,-1):
            f=lambda y,z:image(y,z,m,s)[1]
            q.append(np.sqrt(abs(f(e,.3+e)-f(e,.3-e)-f(-e,.3+e)+f(-e,.3-e))/(4*e*e)))
            print(f'GM {m}: time {f(0,.3):.4f}  direction {(f(.01,.3)-f(-.01,.3))/.02:+.4f}  relative strength {q[-1]/q[0]:.2f}')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='gr': gr()
    if c=='near':
        for nx,ny in((200,600),(400,800),(600,1000)): go(f'mass, {nx} columns x {ny}',1,M,30,1,0,nx,ny,.08)
        go('no mass',1,0,30,1,0,400,800,.08)
        go('half the mass',1,M/2,30,1,0,400,800,.05)
        go('circle turns too much per link (w=600), plain strength',1,M,600,1,0,400,800,.08,0)
        go('circle follows the clock only',1,M,30,1,1,400,800,.08)
    if c=='plain':
        for nx,ny in((200,600),(400,800),(600,1000)): go(f'plain strength, {nx} columns x {ny}',1,M,30,1,0,nx,ny,.08,0)
    if c=='size':
        k=dict(nf=16,o0=400,do=25)
        for a,nx,ny in((1,100,366),(1,200,366),(1,200,550),(1,400,366),(.3,100,366),(.3,400,366)):
            go(f'every link, strength {a}, {nx} columns x {ny}',0,M,15,a,0,nx,ny,.05,**k)
    if c=='every':
        k=dict(nf=16,o0=400,do=25)
        go('near links only, same size',1,M,15,1,0,200,366,.05,**k)
        go('every link, strength 1, no mass',0,0,15,1,0,200,366,.05,**k)
        for a in(3,1,.5,.3,.1,.01): go(f'every link, strength {a} per column',0,M,15,a,0,200,366,.05,**k)
