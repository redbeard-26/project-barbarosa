import numpy as np,sys
def read(txt,t0=1.99,t1=2.29):
    """Arrival times and directions at the telescope: turn the frequency sweep into a pulse, find separate peaks in time and direction."""
    d=np.loadtxt(txt.splitlines());y=np.unique(d[:,0]);o=np.unique(d[:,1]);K=(d[:,2]+1j*d[:,3]).reshape(len(y),len(o))
    K=K/np.abs(K).max(0)                                   # level out growth with frequency
    wf=np.hanning(len(o)+2)[1:-1];wy=np.hanning(len(y)+2)[1:-1]
    t=np.arange(t0,t1,.002);s=np.arange(-.6,.6,.004)   # s = dt/dy
    A=np.zeros((len(t),len(s)))
    F=np.exp(-1j*np.outer(t,o))*wf
    B=np.zeros((len(t),len(s)),complex)
    for k,ok in enumerate(o): B+=np.outer(F[:,k],np.exp(-1j*ok*np.outer(s,y))@(wy*K[:,k]))
    A=np.abs(B);pk=[]
    for i in range(1,len(t)-1):
        for j in range(1,len(s)-1):
            if A[i,j]==A[i-1:i+2,j-1:j+2].max() and A[i,j]>.1*A.max(): pk.append((A[i,j]/A.max(),t[i],s[j]))
    return sorted(pk,reverse=True)[:5]
