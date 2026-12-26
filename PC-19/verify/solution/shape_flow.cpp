/* Interval flow for the two shape variables in (D11)/(H1) and their derivatives
   with respect to log p, taken at fixed time s. The Python driver supplies
   outward bounds on the step length, tanh(s), and tanh over the entire step.
   Compile without fast-math or fused operations as in matching_certificate.py. */
#if __FLT_RADIX__ != 2 || __DBL_MANT_DIG__ != 53 || __DBL_MAX_EXP__ != 1024
#error This interval implementation requires IEEE binary64 arithmetic.
#endif
#ifndef TAYLOR_ORDER
#define TAYLOR_ORDER 10
#endif

#ifndef FIRST_SPHERE_DIM
#define FIRST_SPHERE_DIM 2
#endif
namespace {
constexpr int d = FIRST_SPHERE_DIM;
constexpr int v = d+1;
constexpr double half_v = 0.5*v;
constexpr int order = TAYLOR_ORDER;
bool valid;
bool pole_basis=false;
double shear() { return pole_basis ? 1.5 : half_v; }

double magnitude(double x) { return __builtin_fabs(x); }
double larger(double a, double b) { return a > b ? a : b; }
double smaller(double a, double b) { return a < b ? a : b; }
// This allowance exceeds a binary64 rounding error, including at underflow.
double allowance(double x) { return 0x1p-50 * magnitude(x) + 0x1p-1000; }
double upward(double x) { return x + allowance(x); }
double downward(double x) { return x - allowance(x); }

struct Interval {
    double lo, hi;
    Interval(double exact = 0) : lo(exact), hi(exact) {}
    Interval(double left, double right) : lo(left), hi(right) {
        if (!__builtin_isfinite(lo) || !__builtin_isfinite(hi) || lo > hi) {
            valid = false;
            lo = hi = 0;
        }
    }
};

Interval operator+(Interval a, Interval b) {
    return {downward(a.lo + b.lo), upward(a.hi + b.hi)};
}
Interval operator-(Interval a) { return {-a.hi, -a.lo}; }
Interval operator-(Interval a, Interval b) { return a + (-b); }
Interval operator*(Interval a, Interval b) {
    double ll = a.lo*b.lo, hh = a.hi*b.hi, lh = a.lo*b.hi, hl = a.hi*b.lo;
    return {downward(smaller(smaller(ll,hh),smaller(lh,hl))),
            upward(larger(larger(ll,hh),larger(lh,hl)))};
}
Interval reciprocal(Interval a) {
    if (!(a.lo > 0)) { valid = false; return 0; }
    return {downward(1/a.hi), upward(1/a.lo)};
}
Interval operator/(Interval a, Interval b) { return a * reciprocal(b); }
double absolute_upper(Interval a) { return larger(magnitude(a.lo),magnitude(a.hi)); }
Interval widen(Interval a, double radius) { return a + Interval(-radius,radius); }
Interval square(Interval a) {
    double least = a.lo <= 0 && a.hi >= 0 ? 0 : smaller(a.lo*a.lo,a.hi*a.hi);
    return {downward(least), upward(larger(a.lo*a.lo,a.hi*a.hi))};
}
Interval root(Interval a) {
    if (a.hi < 0) { valid = false; return 0; }
    return {downward(__builtin_sqrt(larger(0,a.lo))), upward(__builtin_sqrt(a.hi))};
}
Interval norm(Interval a, Interval b) { return root(square(a)+square(b)); }

Interval curvature_ratio() {
    if constexpr (d==2) return 1;
    return {downward(2.0/d),upward(2.0/d)};
}
Interval norm_scale() {
    if (pole_basis) return 2;
    if constexpr (d==2) return 0.5*root(15);
    constexpr double oscillatory = 2*v-half_v*half_v;
    if constexpr (oscillatory==0) return 1;
    return root(magnitude(oscillatory));
}
struct Jet { Interval value, derivative; };
Jet operator+(Jet a, Jet b) { return {a.value+b.value,a.derivative+b.derivative}; }
Jet operator-(Jet a, Jet b) { return {a.value-b.value,a.derivative-b.derivative}; }
Jet operator*(Jet a, Jet b) {
    return {a.value*b.value,a.value*b.derivative+a.derivative*b.value};
}
Jet operator*(Interval c, Jet a) { return {c*a.value,c*a.derivative}; }

struct Matrix { Interval a,b,c,d; };
struct Field { Interval dx,dy; Matrix jac; };
Field field(Interval x, Interval y, Interval k) {
    if constexpr (d!=2) {
        Interval ratio=curvature_ratio(), xcomp=1+(1-ratio)*x-ratio*square(x);
        Interval ys=ratio*square(y), den=reciprocal(1+ys), den2=square(den);
        Interval shape=(v-ys)*den, diff=k*y-x;
        return {2*xcomp*y*den,shape*diff,
                {2*(1-ratio-2*ratio*x)*y*den,2*xcomp*(1-ys)*den2,
                 -shape,shape*k-2*ratio*(v+1)*y*den2*diff}};
    }
    Interval xcomp = 1-square(x), ysq = square(y), den = reciprocal(1+ysq);
    Interval shape = (3-ysq)*den, diff = k*y-x;
    return {2*xcomp*y*den, shape*diff,
            {-4*x*y*den, 2*xcomp*(1-ysq)*square(den),
             -shape, shape*k-8*y*square(den)*diff}};
}
void rhs(const Interval u[4], Interval k, Interval slopes[4]) {
    Field f=field(u[0],u[1],k);
    slopes[0]=f.dx; slopes[1]=f.dy;
    slopes[2]=f.jac.a*u[2]+f.jac.b*u[3];
    slopes[3]=f.jac.c*u[2]+f.jac.d*u[3];
}

// Multiply each shape equation by 1+y². For a time coefficient of degree n,
// its convolution with the unknown degree-(n+1) coefficient is triangular.
void series(const Interval u[4], Interval initial_k, int degree, Jet x[], Jet y[]) {
    Interval k[order+2];
    Jet xsq[order+2], ysq[order+2], diff[order+2];
    k[0]=initial_k; x[0]={u[0],u[2]}; y[0]={u[1],u[3]};
    Interval ratio=curvature_ratio();
    Interval den=reciprocal(1+square(u[1]));
    if constexpr (d!=2) den=reciprocal(1+ratio*square(u[1]));
    Jet inverse_den={den,-(2*u[1]*u[3])*square(den)};
    if constexpr (d!=2) inverse_den.derivative=-(2*ratio*u[1]*u[3])*square(den);
    for (int n=0;n<degree;++n) {
        Jet xx{}, yy{}, ky{};
        Interval kk=0;
        for (int j=0;j<=n;++j) {
            xx=xx+x[j]*x[n-j]; yy=yy+y[j]*y[n-j];
            ky=ky+k[j]*y[n-j]; kk=kk+k[j]*k[n-j];
        }
        xsq[n]=xx; ysq[n]=yy; diff[n]=ky-x[n];
        if constexpr (d!=2) {
            xsq[n]=ratio*xx-(1-ratio)*x[n]; // 1 minus the polynomial in the x equation
            ysq[n]=ratio*yy;
        }
        k[n+1]=(Interval(n==0 ? 1 : 0)-kk)/(n+1);  // k' = 1-k²
        Jet gx=y[n], gy=v*diff[n];
        for (int j=0;j<=n;++j) {
            gx=gx-xsq[j]*y[n-j]; gy=gy-ysq[j]*diff[n-j];
        }
        gx=2*gx;
        for (int j=1;j<=n;++j) {
            Jet weight=Interval(n+1-j)*ysq[j];
            gx=gx-weight*x[n+1-j]; gy=gy-weight*y[n+1-j];
        }
        Jet scale=reciprocal(n+1)*inverse_den;
        x[n+1]=scale*gx; y[n+1]=scale*gy;
    }
}

// Strict Picard inclusion on the full time step. A failed trial asks the
// driver to subdivide the parameter interval.
bool picard(const Interval u[4], Interval k, double h, Interval box[4]) {
    Interval slopes[4]; double radii[4];
    rhs(u,k,slopes);
    double padding=0.002;
    if constexpr (d!=2) {
        double largest=0;
        for (int i=0;i<4;++i) largest=larger(largest,absolute_upper(u[i]));
        padding=0.002*largest+0x1p-300;
    }
    for (int i=0;i<4;++i) radii[i]=upward(h*(1.4*absolute_upper(slopes[i])+padding));
    for (int iteration=0;iteration<20;++iteration) {
        for (int i=0;i<4;++i) box[i]=widen(u[i],radii[i]);
        rhs(box,k,slopes);
        bool enclosed=true;
        for (int i=0;i<4;++i) {
            double needed=upward(h*absolute_upper(slopes[i]));
            if (!(needed<radii[i])) {
                radii[i]=upward(1.3*needed+0x1p-70);
                enclosed=false;
            }
            if (!(radii[i]<100)) return false;
        }
        if (enclosed) return valid;
    }
    return false;
}

// L sends (x,y) to (beta*x, (d+1)*x/2+2*y). In these coordinates the incoming
// linear equation is a uniform contraction together with a rotation.
Matrix change_basis(Matrix m, Interval beta) {
    Interval new_d=m.d+(0.5*shear())*m.b;
    return {m.a-(0.5*shear())*m.b,0.5*beta*m.b,(2*m.c+shear()*(m.a-new_d))/beta,new_d};
}
double log_norm(Matrix m) {
    return (0.5*(m.a+m.d+norm(m.a-m.d,m.b+m.c))).hi;
}
double frobenius(Matrix m) {
    return root(square(m.a)+square(m.b)+square(m.c)+square(m.d)).hi;
}
void stability(const Interval box[4], Interval k, Interval beta, double &mu, double &nu) {
    Interval x=box[0], y=box[1], zx=box[2], zy=box[3];
    if constexpr (d!=2) {
        Interval ratio=curvature_ratio(), ys=ratio*square(y), den=reciprocal(1+ys);
        Interval xc=1+(1-ratio)*x-ratio*square(x), diff=k*y-x;
        Interval den2=square(den), den3=den*den2;
        mu=log_norm(change_basis(field(x,y,k).jac,beta));
        Interval axx=-4*ratio*y*den, axy=2*(1-ratio-2*ratio*x)*(1-ys)*den2;
        Interval ayy=-4*ratio*xc*(3-ys)*y*den3;
        Interval bxy=2*ratio*(v+1)*y*den2;
        Interval byy=2*ratio*(v+1)*(3*ys-1)*den3*diff-4*ratio*(v+1)*y*den2*k;
        Matrix cross={axx*zx+axy*zy,axy*zx+ayy*zy,bxy*zy,bxy*zx+byy*zy};
        nu=frobenius(change_basis(cross,beta));
        return;
    }
    Interval ys=square(y), xc=1-square(x), den=reciprocal(1+ys);
    Interval d2=square(den), d3=den*d2, diff=k*y-x;
    mu=log_norm(change_basis(field(x,y,k).jac,beta));
    // Hessians of both components, contracted with the representative Z.
    Interval axx=-4*y*den, axy=-4*x*(1-ys)*d2, ayy=-4*xc*(3-ys)*y*d3;
    Interval bxy=8*y*d2, byy=8*(3*ys-1)*d3*diff-16*y*d2*k;
    Matrix cross={axx*zx+axy*zy, axy*zx+ayy*zy, bxy*zy, bxy*zx+byy*zy};
    nu=frobenius(change_basis(cross,beta));
}
double exp_upper(Interval x) {
    // exp(x) <= (1-x/1024)^(-1024).
    Interval a=reciprocal(1-0x1p-10*x);
    for (int i=0;i<10;++i) a=square(a);
    return a.hi;
}
double ball_radius(double xerr, double yerr, Interval beta) {
    return norm(beta*xerr,Interval(shear())*xerr+Interval(2)*yerr).hi;
}

bool advance(double state[6], Interval k0, Interval kspan, Interval h) {
    valid=true;
    Interval beta=norm_scale(), point[4], initial[4], box[4], point_box[4];
    double row_x=0.52, row_y=0.64;
    if constexpr (d!=2) {
        row_x=reciprocal(beta).hi;
        row_y=(0.5*root(1+square(Interval(shear())/beta))).hi;
    }
    for (int i=0;i<4;++i) {
        point[i]=state[i];
        double radius=upward((i%2==0 ? row_x : row_y)*state[4+i/2]);
        initial[i]=widen(point[i],radius);
    }
    if (!picard(initial,kspan,h.hi,box) || !picard(point,kspan,h.hi,point_box)) return false;
    Jet x[order+2],y[order+2],xr[order+2],yr[order+2];
    series(point,k0,order,x,y);
    series(point_box,kspan,order+1,xr,yr);
    Jet end_x=xr[order+1],end_y=yr[order+1];
    for (int i=order;i>=0;--i) {
        end_x=x[i]+h*end_x; end_y=y[i]+h*end_y;
    }
    Interval predicted[4]={end_x.value,end_y.value,end_x.derivative,end_y.derivative};
    double xradius=state[4],zradius=state[5],mu,nu;
    box[2]=point_box[2]; box[3]=point_box[3];
    stability(box,kspan,beta,mu,nu);
    Interval growth=exp_upper(mu*h);
    double err[4];
    for (int i=0;i<4;++i) {
        state[i]=0.5*(predicted[i].lo+predicted[i].hi);
        err[i]=absolute_upper(predicted[i]-state[i]);
    }
    state[4]=(growth*xradius+ball_radius(err[0],err[1],beta)).hi;
    state[5]=(growth*(zradius+h*nu*xradius)+ball_radius(err[2],err[3],beta)).hi;
    return valid && state[4]<20 && state[5]<30;
}
#ifdef PARAMETER_DEGREE
#include "parameter_flow.hpp"
#endif
}  // namespace

// Each row consists of six doubles: the two endpoints of k0, kspan and h.
extern "C" __attribute__((visibility("default")))
int advance_many(double state[6], const double rows[], int steps) {
    for (int i=0;i<steps;++i) {
        const double *p=&rows[6*i];
        if (!advance(state,{p[0],p[1]},{p[2],p[3]},{p[4],p[5]})) return i;
    }
    return steps;
}

// Switch between the pole and cone error norms. The caller converts both
// stored radii when changing the norm between consecutive batches.
extern "C" __attribute__((visibility("default")))
int advance_in_basis(double state[6], const double rows[], int steps, int use_pole) {
    pole_basis=use_pole!=0;
    int done=advance_many(state,rows,steps);
    pole_basis=false;
    return done;
}

#ifdef PARAMETER_DEGREE
extern "C" __attribute__((visibility("default")))
int advance_polynomials(double state[], const double rows[], int steps, int use_pole) {
    pole_basis=use_pole!=0;
    for (int i=0;i<steps;++i) {
        const double *p=&rows[6*i];
        if (!advance_param(state,{p[0],p[1]},{p[2],p[3]},{p[4],p[5]})) {
            pole_basis=false; return i;
        }
    }
    pole_basis=false; return steps;
}
#endif
