"""Star to telescope past the Sun, adding every path: direct, and relayed through any of N-2 nodes in a row.
No rule that only near nodes link: every pair is linked with the same strength a, whatever the difference of states.
Link delay = null condition on the difference of two states with the internal circle (first order in GM).
Paths move forward only; the nodes lie in one row, so this leaves out sideways detours.
Extra delay = delay caused by the Sun, as a share of the GR-size value (very short links only)."""
import numpy as np
def run(N,w,a,GM=1e-4,b=.2,show=True):
    x=np.linspace(-1,1,N);r=np.hypot(x,b);h=np.sqrt(2*GM/r)/w
    f=np.linspace(-1,1,200001);rf=np.hypot(f,b);full=np.trapezoid(GM/rf*(1+(f/rf)**2),f)
    Z=np.zeros(N);m=np.zeros(N);s=np.zeros(N);n=np.zeros(N);Z[0]=1   # weights rescaled as we go
    lz=0.
    def extra(i,j):
        L=x[j]-x[i];q=lambda g:(h[i]**2+h[j]**2-2*h[i]*h[j]*np.cos(w*(L+g)))/(2*L)
        return (q(r[j]-r[i])+q(r[i]-r[j]))/2
    D=extra(0,N-1)/full
    for j in range(1,N):
        i=np.arange(j);e=extra(i,j)/full;p=a*Z[:j];t=p.sum();p=p/t
        m[j]=(p*(m[:j]+e)).sum();s[j]=(p*(s[:j]+2*m[:j]*e+e*e)).sum();n[j]=(p*(n[:j]+1)).sum();Z[j]=t
        if t>1e100: Z[:j+1]/=1e100;lz+=100
    share=np.log10(a)-np.log10(Z[-1])-lz
    L=2/n[-1]
    print(f"nodes {N:5d}, circle rate {w:5.0f}, strength {a:6.3f}: links per path {n[-1]:7.1f}, circle turn per link {w*L:7.2f}, direct link alone {D:.4f}, all paths together {m[-1]:.3f}, spread between paths {np.sqrt(max(s[-1]-m[-1]**2,0)):.3f}, share of direct path 10^{share:.1f}")
if __name__=='__main__':
    for a in(1,.1,.01,.001,.0001): run(2000,50,a)
    print()
    for N in(3,10,100,1000,3000): run(N,50,.1)
