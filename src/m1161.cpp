// Mode of the order distribution of S_n. D(s,L)= sum over multisets of cycle lengths >=2 with total s and lcm L of prod 1/(j^m m!)  (long double).
// F(n,L)=sum_s D(s,L)/(n-s)!  ; f_L(n)=n! F(n,L).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <algorithm>
typedef unsigned long long u64; typedef long double ld;
static u64 gcdu(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  int NM=atoi(argv[1]); int nlo=argc>2?atoi(argv[2]):3;
  std::vector<std::unordered_map<u64,ld>> D(NM+1); D[0][1]=1.0L;
  std::vector<ld> invfact(NM+1); invfact[0]=1; for(int i=1;i<=NM;i++) invfact[i]=invfact[i-1]/i;
  for(int j=2;j<=NM;j++){
    // weights
    std::vector<ld> w(NM/j+1); ld pj=1; for(int m=0;m<=NM/j;m++){ w[m]=invfact[m]/pj; pj*=j; }
    for(int s=NM-j;s>=0;s--){
      for(auto&kv:D[s]){ u64 L=kv.first; u64 g=gcdu(L,j); u64 nl; if(__builtin_mul_overflow(L/g,(u64)j,&nl)){fprintf(stderr,"overflow\n");return 1;}
        for(int m=1;s+m*j<=NM;m++) D[s+m*j][nl]+=kv.second*w[m]; }
    }
  }
  size_t tot=0; for(int s=0;s<=NM;s++) tot+=D[s].size(); fprintf(stderr,"entries %zu\n",tot);
  ld nf=1;
  for(int n=1;n<=NM;n++){ nf*=n; if(n<nlo) continue;
    std::unordered_map<u64,ld> F;
    for(int s=0;s<=n;s++) for(auto&kv:D[s]) F[kv.first]+=kv.second*invfact[n-s];
    // top two
    u64 bk=0,bk2=0; ld b=-1,b2=-1; ld total=0;
    for(auto&kv:F){ ld v=kv.second; total+=v; if(v>b){b2=b;bk2=bk;b=v;bk=kv.first;} else if(v>b2){b2=v;bk2=kv.first;} }
    // ratio to (n-1)! : f = n! F ; f/(n-1)! = n F
    printf("n=%d mode_k=%llu ratio_to_(n-1)!=%.12Lf second_k=%llu second_ratio=%.12Lf gap=%.3Le orders=%zu totalcheck=%.15Lf\n",n,bk,b*n,bk2,b2*n,(b-b2)/b,F.size(),total);
  }
}
