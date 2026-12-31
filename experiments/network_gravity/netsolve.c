// Gaussian graph on 3-D points (cell list -> CSR) and Jacobi-preconditioned CG.
#include <stdlib.h>
#include <math.h>
typedef long long L;
static L n; static L *ptr; static int *col; static float *val;
void freeg(){free(ptr);free(col);free(val);ptr=0;col=0;val=0;}
// points must already be sorted by cell; start has nc^3+1 entries
L build(L N,const double*x,const L*start,const int*cell,int nc,double ell,double cut,double kappa,double*deg){
  n=N; ptr=calloc(n+1,sizeof(L)); double c2=cut*cut;
  for(int pass=0;pass<2;pass++){
    #pragma omp parallel for schedule(dynamic,512)
    for(L i=0;i<n;i++){ L k=pass?ptr[i]:0; double d=0; int a=cell[3*i],b=cell[3*i+1],c=cell[3*i+2];
      for(int p=a>0?a-1:0;p<=a+1&&p<nc;p++)for(int q=b>0?b-1:0;q<=b+1&&q<nc;q++)for(int r=c>0?c-1:0;r<=c+1&&r<nc;r++){
        L id=((L)p*nc+q)*nc+r;
        for(L j=start[id];j<start[id+1];j++){ if(j==i)continue;
          double u=x[3*i]-x[3*j],v=x[3*i+1]-x[3*j+1],w=x[3*i+2]-x[3*j+2],s=u*u+v*v+w*w;
          if(s<c2){ if(pass){double g=kappa*exp(-s/(2*ell*ell));col[k]=j;val[k]=g;d+=(float)g;} k++; } } }
      if(!pass)ptr[i+1]=k; else deg[i]=d; }
    if(!pass){for(L i=0;i<n;i++)ptr[i+1]+=ptr[i]; col=malloc(ptr[n]*4);val=malloc(ptr[n]*4); if(!col||!val)return -1;}
  } return ptr[n]; }
// free[i]=0 pins node i to zero potential
int cg(const double*diag,const unsigned char*fr,const double*b,double*x,double tol,int maxit){
  double*r=malloc(n*8),*p=malloc(n*8),*q=malloc(n*8); double rz=0,bb=0;
  #pragma omp parallel for reduction(+:rz,bb)
  for(L i=0;i<n;i++){x[i]=0;r[i]=fr[i]?b[i]:0;p[i]=r[i]/diag[i];rz+=r[i]*p[i];bb+=r[i]*r[i];}
  int it; for(it=0;it<maxit;it++){ double pq=0;
    #pragma omp parallel for schedule(static,4096) reduction(+:pq)
    for(L i=0;i<n;i++){ if(!fr[i]){q[i]=0;continue;} double s=0; for(L k=ptr[i];k<ptr[i+1];k++)s+=val[k]*p[col[k]]; q[i]=diag[i]*p[i]-s;pq+=p[i]*q[i];}
    double al=rz/pq,rr=0,nz=0;
    #pragma omp parallel for reduction(+:rr,nz)
    for(L i=0;i<n;i++){x[i]+=al*p[i];r[i]-=al*q[i];rr+=r[i]*r[i];nz+=r[i]*r[i]/diag[i];}
    if(rr<tol*tol*bb)break; double be=nz/rz;rz=nz;
    #pragma omp parallel for
    for(L i=0;i<n;i++)p[i]=r[i]/diag[i]+be*p[i]; }
  free(r);free(p);free(q);return it; }
