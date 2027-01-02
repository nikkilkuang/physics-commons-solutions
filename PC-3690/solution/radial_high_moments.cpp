// Integer directional jets on the complete D reference shells.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <type_traits>
using I = std::int64_t;
#ifndef SHELL_MOMENT_DIM
#define SHELL_MOMENT_DIM 10
#endif

template<class J> void accumulate(I count,I d,I n,I ns,I np,const I *mat,const I *wt,
    const I *idx,const I *A,const I *parts,double *total,double *mass) {
    assert(d<=SHELL_MOMENT_DIM && n<=12);
    std::array<std::array<std::pair<int,I>,SHELL_MOMENT_DIM>,SHELL_MOMENT_DIM> terms{};
    std::array<int,SHELL_MOMENT_DIM> nn{};
    for(int i=0;i<d;++i)for(int k=0;k<d;++k)
        if(A[k*d+i])terms[i][nn[i]++]={k,A[k*d+i]};
    for(I r=0;r<count;++r){
        std::array<J,SHELL_MOMENT_DIM> x{},y{};
        std::array<double,13> jets{};
        auto row=mat+r*d;
        for(int i=0;i<d;++i)x[i]=row[i];
        for(int h=1;h<=n;++h){
            J moment=0;
            for(int i=0;i<d;++i){
                J value=0;
                for(int j=0;j<nn[i];++j){
                    auto [k,a]=terms[i][j];
                    value+=x[k]*a;
                }
                y[i]=value;moment+=value*row[i];
            }
            x=y;jets[h]=static_cast<double>(moment);
        }
        for(int j=0;j<np;++j){
            double product=static_cast<double>(wt[r]);
            for(int k=0;k<n && parts[j*n+k];++k)product*=jets[parts[j*n+k]];
            I q=j*ns+idx[r];
            total[q]+=product;
            mass[q]+=std::abs(product);
        }
    }
}

extern "C" void shell_jets(I big,I nr,I d,I n,I ns,I np,const I *mat,const I *wt,
    const I *idx,const I *A,const I *parts,double *total,double *mass){
    if(big)accumulate<__int128_t>(nr,d,n,ns,np,mat,wt,idx,A,parts,total,mass);
    else accumulate<I>(nr,d,n,ns,np,mat,wt,idx,A,parts,total,mass);
}
