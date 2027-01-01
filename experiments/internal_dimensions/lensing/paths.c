/* Adds every path from a star to a telescope, with a phase on each link.
   Node i has a label (x,y) from its canonical numbers and an internal circle of radius h=sqrt(2GM/r)/w, angle w(t+r).
   Link delay T: T^2 = L^2 + |z_j(t+T) - z_i(t)|^2. Link factor: exp(i Omega T) times the free 2D wave amplitude.
   near=1: links only to the next column. near=0: links to every later column and straight from the star, strength kappa per column.
   Link strength (flux=1): sqrt(Omega T'' / 2 pi), T'' = change of delay with sideways position, so a column passes on all it receives.
   args: near GM w kr ki clockonly NX NY body_radius first_frequency step flux ; output: telescope y, frequency, re, im */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#ifndef NF
#define NF 16
#endif
static float *Y,*R,*H,*W,*KR,*KI;static int NX,NY;static double O0=400,DO;
int main(int c,char**v){int near=atoi(v[1]);float gm=atof(v[2]),w=atof(v[3]),kr=atof(v[4]),ki=atof(v[5]);int co=atoi(v[6]);NX=atoi(v[7]);NY=atoi(v[8]);float DISK=atof(v[9]);
 O0=atof(v[10]);DO=atof(v[11]);int flux=c>12?atoi(v[12]):1;float ylo=-.38,yhi=.72,dy=(yhi-ylo)/NY,dx=2./NX,ys=.3;int n=NX*NY;
 Y=malloc(4*n);R=malloc(4*n);H=malloc(4*n);W=malloc(4*n);KR=calloc((long)n*NF,4);KI=calloc((long)n*NF,4);srand(1);
 for(int a=0;a<NX;a++){float x=-1+(a+1)*dx,off=rand()/(float)RAND_MAX;if(a==NX-1)off=.5;for(int b=0;b<NY;b++){int i=a*NY+b;Y[i]=ylo+(b+off)*dy;R[i]=sqrtf(x*x+Y[i]*Y[i]);H[i]=sqrtf(2*gm/fmaxf(R[i],.01f))/w;
   float e=fminf(Y[i]-ylo,yhi-Y[i])/.12f;W[i]=dy*(R[i]<DISK?0:1)*(e<1?powf(sinf(1.5708f*fmaxf(e,0)),35.f*dx):1);}}
 float rs=sqrtf(1+ys*ys),hs=sqrtf(2*gm/rs)/w,cf=co?0:1;
 for(int a=0;a<NX;a++){float x=-1+(a+1)*dx;
  #pragma omp parallel for schedule(dynamic,4)
  for(int b=0;b<NY;b++){int j=a*NY+b;float sr[NF]={0},si[NF]={0};
   for(int p=(near?a-1:-1);p<a;p++){ if(near&&a>0&&p<0)continue;
    float DX=p<0?x+1:(a-p)*dx;float sc=near?1:powf(hypotf(1+kr,ki),-(float)(p<0?a+1:a-p));if(sc<1e-9f)continue;int m=p<0?1:NY;
    float *y0=p<0?&ys:Y+p*NY,*r0=p<0?&rs:R+p*NY,*h0=p<0?&hs:H+p*NY;float yj=Y[j],rj=R[j],hj=H[j];
    float C[NY],S[NY],c1[NY],s1[NY],A[NY],q[NY];
    #pragma omp simd
    for(int k=0;k<m;k++){float d=yj-y0[k],L=sqrtf(DX*DX+d*d),g=hj*hj+h0[k]*h0[k],z=2*hj*h0[k],u=cf*(rj-r0[k]);
      float G=g-z*cosf(w*(L+u));float T=sqrtf(L*L+G);G=g-z*cosf(w*(T+u));T=sqrtf(L*L+G);G=g-z*cosf(w*(T+u));
      float e=G/(L+sqrtf(L*L+G));float f0=(float)O0*(L+e)-.785398f,f1=(float)DO*(L+e);
      float am=1;
      if(flux){ /* exact sideways change of the delay, by implicit differentiation of T^2=L^2+G(T+u) */
       float ha=h0[k],hb=hj,ra=y0[k]/r0[k],rb=yj/rj,pa=-.5f*ha*ra/r0[k],pb=-.5f*hb*rb/rj,ua=-cf*ra,ub=cf*rb;
       float cs=cosf(w*(T+u)),sn=sinf(w*(T+u)),Gs=2*ha*hb*w*sn,Gss=2*ha*hb*w*w*cs,Gsa=2*pa*hb*w*sn,Gsb=2*ha*pb*w*sn;
       float Pa=2*d-2*pa*(ha-hb*cs)-Gs*ua,Pb=-2*d-2*pb*(hb-ha*cs)-Gs*ub,PT=2*T-Gs;
       float Pab=2+2*pa*pb*cs-Gsa*ub-Gsb*ua-Gss*ua*ub,PaT=-Gsa-Gss*ua,PbT=-Gsb-Gss*ub,Ta=-Pa/PT,Tb=-Pb/PT;
       float q2=(Pab+PaT*Tb+PbT*Ta+(2-Gss)*Ta*Tb)/PT*L*L*L/(DX*DX);am=sqrtf(fminf(fmaxf(q2,0),4));}
      C[k]=cosf(f0);S[k]=sinf(f0);c1[k]=cosf(f1);s1[k]=sinf(f1);A[k]=am*DX/L/sqrtf(6.2831853f*L);q[k]=.375f/L;}
    float *wr=p<0?NULL:W+p*NY;
    for(int f=0;f<NF;f++){float O=O0+f*DO,so=sqrtf(O),io=1/O;float ar=0,ai=0;
      if(p<0){float a0=A[0]*so,u=q[0]*io,p2=1+.8333333f*u*u,t=u*(1-1.9444444f*u*u);ar=a0*(p2*C[0]-t*S[0]);ai=a0*(p2*S[0]+t*C[0]);}
      else{float*kr_=KR+(long)f*n+p*NY,*ki_=KI+(long)f*n+p*NY;
       #pragma omp simd reduction(+:ar,ai)
       for(int k=0;k<m;k++){float a0=A[k]*so*wr[k],u=q[k]*io,p2=1+.8333333f*u*u,t=u*(1-1.9444444f*u*u),gr=a0*(p2*C[k]-t*S[k]),gi=a0*(p2*S[k]+t*C[k]);ar+=gr*kr_[k]-gi*ki_[k];ai+=gr*ki_[k]+gi*kr_[k];}
       if(!near){float t=ar;ar=kr*ar-ki*ai;ai=kr*ai+ki*t;}}
      sr[f]+=sc*ar;si[f]+=sc*ai;
      #pragma omp simd
      for(int k=0;k<m;k++){float t=C[k];C[k]=t*c1[k]-S[k]*s1[k];S[k]=S[k]*c1[k]+t*s1[k];}}}
   for(int f=0;f<NF;f++){KR[(long)f*n+j]=sr[f];KI[(long)f*n+j]=si[f];}}
  }
 for(int b=0;b<NY;b++){int j=(NX-1)*NY+b;if(fabsf(Y[j])<.08f)for(int f=0;f<NF;f++)printf("%.6f %.3f %.6e %.6e\n",Y[j],O0+f*DO,KR[(long)f*n+j],KI[(long)f*n+j]);}
 return 0;}
