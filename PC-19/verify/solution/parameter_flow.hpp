// Time Taylor integration of polynomial dependence on a real parameter in [-1,1].
// Included after the scalar interval and flow routines. All terms above the
// chosen parameter degree are accumulated in a uniform absolute remainder.
#ifndef PARAMETER_DEGREE
#define PARAMETER_DEGREE 3
#endif
constexpr int degree_p=PARAMETER_DEGREE;
constexpr int coefficients_p=degree_p+1;

struct Poly {
    Interval c[coefficients_p];
    double tail=0;
    Poly(Interval a=Interval()) { c[0]=a; }
};

double poly_size(const Poly &a) {
    double value=a.tail;
    for (const auto &v:a.c) value=upward(value+absolute_upper(v));
    return value;
}
Interval poly_range(const Poly &a) {
    double wide=a.tail;
    for (int j=1;j<=degree_p;++j) wide=upward(wide+absolute_upper(a.c[j]));
    return widen(a.c[0],wide);
}
Poly operator+(const Poly &a,const Poly &b) {
    Poly result;
    for (int i=0;i<=degree_p;++i) result.c[i]=a.c[i]+b.c[i];
    result.tail=upward(a.tail+b.tail);
    return result;
}
Poly operator-(const Poly &a) {
    Poly result;
    for (int i=0;i<=degree_p;++i) result.c[i]=-a.c[i];
    result.tail=a.tail;
    return result;
}
Poly operator-(const Poly &a,const Poly &b) { return a+(-b); }
Poly operator*(Interval a,const Poly &b) {
    Poly result;
    for (int i=0;i<=degree_p;++i) result.c[i]=a*b.c[i];
    result.tail=upward(absolute_upper(a)*b.tail);
    return result;
}
Poly operator*(const Poly &a,const Poly &b) {
    Poly result;
    // The product of the two tail bounds may be counted twice.
    result.tail=(Interval(a.tail)*poly_size(b)+Interval(b.tail)*poly_size(a)).hi;
    for (int i=0;i<=degree_p;++i) {
        for (int j=0;j<=degree_p-i;++j)
            result.c[i+j]=result.c[i+j]+a.c[i]*b.c[j];
        double omitted=0;
        for (int j=degree_p+1-i;j<=degree_p;++j)
            omitted=upward(omitted+absolute_upper(b.c[j]));
        result.tail=upward(result.tail+upward(absolute_upper(a.c[i])*omitted));
    }
    return result;
}
Poly poly_inverse(const Poly &a) {
    Interval range=poly_range(a);
    if (range.lo<=0) {valid=false; return {};}
    Poly b;
    b.c[0]=reciprocal(a.c[0]);
    for (int n=1;n<=degree_p;++n) {
        Interval sum;
        for (int j=1;j<=n;++j) sum=sum+a.c[j]*b.c[n-j];
        b.c[n]=-b.c[0]*sum;
    }
    Poly residual=Poly(Interval(1))-a*b;
    b.tail=upward(poly_size(residual)/range.lo);
    return b;
}
struct PJet {Poly value, derivative;};
PJet operator+(const PJet &a,const PJet &b) {return {a.value+b.value,a.derivative+b.derivative};}
PJet operator-(const PJet &a,const PJet &b) {return {a.value-b.value,a.derivative-b.derivative};}
PJet operator*(const PJet &a,const PJet &b) {return {a.value*b.value,a.value*b.derivative+a.derivative*b.value};}
PJet operator*(Interval c,const PJet &a) {return {c*a.value,c*a.derivative};}

void poly_series(const Poly p[4],Interval c0,PJet x[],PJet y[]) {
    Interval k[order+1]; k[0]=c0;
    Interval ratio=curvature_ratio();
    PJet loss[order+1],ysq[order+1],diff[order+1];
    x[0]={p[0],p[2]}; y[0]={p[1],p[3]};
    Poly den=poly_inverse(Poly(Interval(1))+ratio*(p[1]*p[1]));
    PJet inverse_den={den,(-2*ratio)*(p[1]*p[3]*den*den)};
    for (int n=0;n<order;++n) {
        PJet xx{},yy{},ky{};
        Interval kk;
        for (int j=0;j<=n;++j) {
            xx=xx+x[j]*x[n-j]; yy=yy+y[j]*y[n-j];
            ky=ky+k[j]*y[n-j]; kk=kk+k[j]*k[n-j];
        }
        loss[n]=ratio*xx-(1-ratio)*x[n]; ysq[n]=ratio*yy; diff[n]=ky-x[n];
        k[n+1]=(Interval(n==0?1:0)-kk)/(n+1);
        PJet gx=y[n],gy=v*diff[n];
        for (int j=0;j<=n;++j) {
            gx=gx-loss[j]*y[n-j]; gy=gy-ysq[j]*diff[n-j];
        }
        gx=2*gx;
        for (int j=1;j<=n;++j) {
            PJet weight=Interval(n+1-j)*ysq[j];
            gx=gx-weight*x[n+1-j]; gy=gy-weight*y[n+1-j];
        }
        PJet scale=reciprocal(n+1)*inverse_den;
        x[n+1]=scale*gx; y[n+1]=scale*gy;
    }
}

bool advance_param(double state[],Interval k0,Interval kspan,Interval hstep) {
    valid=true;
    constexpr int radii=4*coefficients_p;
    Interval scale=norm_scale();
    double r_x=reciprocal(scale).hi,r_y=(0.5*root(1+square(Interval(shear())/scale))).hi;
    Poly p[4];
    Interval point[4],initial[4],box[4],point_box[4];
    for (int i=0;i<4;++i) {
        for (int j=0;j<=degree_p;++j) p[i].c[j]=state[coefficients_p*i+j];
        point[i]=poly_range(p[i]);
        initial[i]=widen(point[i],upward((i%2==0?r_x:r_y)*state[radii+i/2]));
    }
    if (!picard(initial,kspan,hstep.hi,box) || !picard(point,kspan,hstep.hi,point_box)) return false;
    PJet x[order+1],y[order+1];
    poly_series(p,k0,x,y);
    if (!valid) return false;
    Jet xr[order+2],yr[order+2];
    series(point_box,kspan,order+1,xr,yr);
    PJet ex={Poly(xr[order+1].value),Poly(xr[order+1].derivative)};
    PJet ey={Poly(yr[order+1].value),Poly(yr[order+1].derivative)};
    for (int i=order;i>=0;--i) {
        ex=x[i]+hstep*ex; ey=y[i]+hstep*ey;
    }
    Poly predicted[4]={ex.value,ey.value,ex.derivative,ey.derivative};
    double err[4];
    for (int i=0;i<4;++i) {
        err[i]=predicted[i].tail;
        for (int j=0;j<=degree_p;++j) {
            auto a=predicted[i].c[j];
            double mid=0.5*(a.lo+a.hi);
            state[coefficients_p*i+j]=mid;
            err[i]=upward(err[i]+absolute_upper(a-mid));
        }
    }
    double mu,nu,xradius=state[radii],zradius=state[radii+1];
    box[2]=point_box[2]; box[3]=point_box[3];
    stability(box,kspan,scale,mu,nu);
    Interval growth=exp_upper(mu*hstep);
    state[radii]=(growth*xradius+ball_radius(err[0],err[1],scale)).hi;
    state[radii+1]=(growth*(zradius+hstep*nu*xradius)+ball_radius(err[2],err[3],scale)).hi;
    return valid && state[radii]<20 && state[radii+1]<30;
}
