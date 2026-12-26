// Validated flow in the compact parameter 0 <= 1/n <= 5/128.
// The basic interval operations use the same IEEE binary64 bounds as (H1).
#include "shape_flow.cpp"

namespace {
#ifndef HIGH_START
#define HIGH_START 4
#endif
constexpr double entrance=HIGH_START;
constexpr int inputs=3;  // entrance amplitude, initial slope, inverse dimension
#ifndef HIGH_ORDER
#define HIGH_ORDER 5
#endif
constexpr int degree=HIGH_ORDER;
constexpr double root_two_lower=0x1.6a09e667f3bccp+0;
constexpr double root_two_upper=0x1.6a09e667f3bcdp+0;
const Interval sqtwo(root_two_lower,root_two_upper);

struct Affine {
    Interval c[inputs+1];
    double error=0;
    explicit Affine(double value=0) { c[0]=value; }
    explicit Affine(Interval value) { c[0]=value; }
};
double spread(const Affine &a) {
    double r=a.error;
    for (int j=1;j<=inputs;++j) r=upward(r+absolute_upper(a.c[j]));
    return r;
}
Interval bounds(const Affine &a) { return widen(a.c[0],spread(a)); }
Affine operator+(const Affine &a,const Affine &b) {
    Affine out;
    for (int j=0;j<=inputs;++j) out.c[j]=a.c[j]+b.c[j];
    out.error=upward(a.error+b.error);
    return out;
}
Affine operator-(const Affine &a,const Affine &b) {
    Affine out;
    for (int j=0;j<=inputs;++j) out.c[j]=a.c[j]-b.c[j];
    out.error=upward(a.error+b.error);
    return out;
}
Affine operator*(const Affine &a,const Affine &b) {
    Affine out;
    out.c[0]=a.c[0]*b.c[0];
    for (int j=1;j<=inputs;++j) out.c[j]=a.c[0]*b.c[j]+a.c[j]*b.c[0];
    out.error=(Interval(absolute_upper(a.c[0]))*b.error+
               Interval(absolute_upper(b.c[0]))*a.error+Interval(spread(a))*spread(b)).hi;
    return out;
}
Affine operator*(Interval scale,const Affine &a) {
    Affine out;
    for (int j=0;j<=inputs;++j) out.c[j]=scale*a.c[j];
    out.error=upward(absolute_upper(scale)*a.error);
    return out;
}
Affine reciprocal(const Affine &a) {
    Affine out;
    Interval a_all=bounds(a), inv=reciprocal(a.c[0]), inv2=square(inv);
    out.c[0]=inv;
    for (int j=1;j<=inputs;++j) out.c[j]=-inv2*a.c[j];
    out.error=(inv2*(a.error+square(Interval(spread(a)))*reciprocal(a_all))).hi;
    return out;
}

struct Range {Interval a,w,e;};
struct State {Affine z,w; double error=0;};
struct FieldParameters {
    Interval a,e,k,K,a2;
    explicit FieldParameters(const Range &r):a(r.a),e(r.e),K(2*reciprocal(1-e)),a2(square(a)) {
        k=e*K;
    }
};
struct Values {Interval z,w;};

Values velocities(const FieldParameters &p,Interval T,Values y) {
    Interval az=p.a*y.z, B=p.a2*square(y.w);
    Interval scale=reciprocal((1-p.e*square(T))*(1+p.K*B));
    return {2*(1+az)*(1-p.k*az)*y.w*scale, (1-p.k*B)*(T*y.w-y.z)*scale};
}

bool cover_step(const FieldParameters &p,Interval T,double h,Values initial,Values &box) {
    Values f=velocities(p,T,initial);
    double rz=upward(1.25*h*absolute_upper(f.z)+0x1p-43);
    double rw=upward(1.25*h*absolute_upper(f.w)+0x1p-43);
    for (int n=0;n<10 && valid;++n) {
        box={widen(initial.z,rz),widen(initial.w,rw)};
        f=velocities(p,T,box);
        double dz=upward(h*absolute_upper(f.z)), dw=upward(h*absolute_upper(f.w));
        if (dz<rz && dw<rw) return valid;
        rz=larger(rz,upward(1.2*dz+0x1p-43));
        rw=larger(rw,upward(1.2*dw+0x1p-43));
    }
    return false;
}

Interval log_norm(const FieldParameters &p,Interval T,Values y) {
    Interval inv=reciprocal(1+p.K*p.a2*square(y.w));
    Interval az=p.a*y.z, B=p.a2*square(y.w), frac=(1-p.k*B)*inv;
    Interval cc=reciprocal(1-p.e*square(T));
    Interval j11=2*p.a*(1-p.k-2*p.k*az)*y.w*inv*cc;
    Interval j12=2*(1+az)*(1-p.k*az)*(1-p.K*B)*square(inv)*cc;
    Interval j21=-frac*cc;
    Interval j22=(frac*T-2*(p.k+p.K)*p.a2*y.w*square(inv)*(T*y.w-y.z))*cc;
    Interval a=j11.hi, d=j22.hi;
    // Largest eigenvalue of the symmetric part in the (z,sqrt(2)w) norm.
    return (a+d+norm(a-d,j12/sqtwo+sqtwo*j21))*0.5;
}

template<class C> C convolution(const C a[],const C b[],int n) {
    C total=a[0]*b[n];
    for (int j=1;j<=n;++j) total=total+a[j]*b[n-j];
    return total;
}

template<class C>
void time_series(C T,C a,C e,C z0,C w0,int count,C z[],C w[]) {
    // Clear the two positive denominators first; the resulting recurrence
    // is triangular in the ordinary (factorial-divided) time coefficients.
    C az[degree+2],aw[degree+2],Q[degree+2],numZ[degree+2],numW[degree+2];
    C diff[degree+2],denInner[degree+2],den[degree+2], invden;
    C oneMinus=C(1)-e;
    C timeDen[3]={C(1)-e*T*T,C(0)-Interval(2)*(e*T),C(0)-e};
    z[0]=z0; w[0]=w0;
    for (int n=0;n<count;++n) {
        az[n]=a*z[n]; aw[n]=a*w[n]; Q[n]=convolution(aw,aw,n);
        C diag=n==0 ? oneMinus:C(0);
        denInner[n]=diag+Interval(2)*Q[n];
        numZ[n]=diag+(C(1)-Interval(3)*e)*az[n]-Interval(2)*(e*convolution(az,az,n));
        numW[n]=diag-Interval(2)*(e*Q[n]);
        diff[n]=T*w[n]-z[n];
        if(n) diff[n]=diff[n]+w[n-1];
        den[n]=timeDen[0]*denInner[n];
        if(n) den[n]=den[n]+timeDen[1]*denInner[n-1];
        if(n>1) den[n]=den[n]+timeDen[2]*denInner[n-2];
        if(n==0) invden=reciprocal(den[n]);
        C vz=Interval(2)*convolution(numZ,w,n), vw=convolution(numW,diff,n);
        for (int j=1;j<=n;++j) {
            C gain=Interval(n+1-j)*den[j];
            vz=vz-gain*z[n+1-j]; vw=vw-gain*w[n+1-j];
        }
        C scale=reciprocal(Interval(n+1))*invden;
        z[n+1]=scale*vz; w[n+1]=scale*vw;
    }
}

Affine input(Interval range,int i) {
    Affine out(0.5*(range.lo+range.hi));
    out.c[i]=absolute_upper(range-out.c[0]);
    return out;
}

double round_model(Affine &a) {
    double error=a.error;
    for (Interval &c:a.c) {
        double mid=0.5*(c.lo+c.hi);
        error=upward(error+absolute_upper(c-mid)); c=mid;
    }
    a.error=0; return error;
}

bool advance(const Range &p,const FieldParameters &params,const Affine &a,const Affine &e,
             int j,int steps,State &state,double &early,double &late) {
    double h=entrance/steps, start=-entrance+j*h;
    Interval span(start,start+h);
    Values initial={widen(bounds(state.z),state.error),widen(bounds(state.w),(Interval(state.error)/sqtwo).hi)};
    Values box;
    if (!cover_step(params,span,h,initial,box)) return false;
    if (start< -7*entrance/8) {
        if (!(box.z.hi < -0x1p-4)) return false;
        early=larger(early,box.z.hi);
    } else {
        double component=larger(box.z.lo,box.w.lo);
        if (!(component>0x1p-10)) return false;
        late=smaller(late,component);
    }
    Interval mu=log_norm(params,span,box);
    Interval iz[degree+2], iw[degree+2];
    time_series(span,p.a,p.e,box.z,box.w,degree+1,iz,iw);
    Affine az[degree+1],aw[degree+1];
    time_series(Affine(start),a,e,state.z,state.w,degree,az,aw);
    Affine z(iz[degree+1]), w(iw[degree+1]);
    for (int n=degree;n>=0;--n) {
        z=az[n]+Interval(h)*z;
        w=aw[n]+Interval(h)*w;
    }
    double rz=round_model(z), rw=round_model(w);
    Interval growth=exp_upper(mu*h);
    state.error=(growth*state.error+norm(rz,sqtwo*rw)).hi;
    state.z=z; state.w=w;
    return valid && state.error < 1;
}
}

extern "C" __attribute__((visibility("default")))
int uniform_high_cap(const double pars[6],int steps,double *early,double *late) {
    if(steps<16 || (steps & (steps-1))!=0) return -1;
    valid=true;
    Range p={{pars[0],pars[1]},{pars[2],pars[3]},{pars[4],pars[5]}};
    FieldParameters params(p);
    Affine a=input(p.a,1),w=input(p.w,2),e=input(p.e,3);
    State state={Affine(-1),w,0};
    *early=-2; *late=2;
    for(int j=0;j<steps;++j)
        if(!advance(p,params,a,e,j,steps,state,*early,*late)) return j;
    return steps;
}
