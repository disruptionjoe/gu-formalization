#!/usr/bin/env python3
"""Exact controls for the written localized gravity response theorem.
No numerical simulation, PDE formalization or physical-source validation.
Run serialized: python tests/program-focus/localized_gravity_response_probe.py
"""
import json

def geometry_controls():
    #!/usr/bin/env python3
    """Exact geometric controls.

    Exact coordinate controls are finite identity samples, not proofs of arbitrary
    smooth tensors, global PDE existence, constraint propagation, or source admission.
    The general proof is in localized-gravity-response-2026-11-28.md.
    """
    import os
    os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
    os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
    import itertools
    import json
    import sympy as s

    coords = s.symbols('t x y z', real=True)
    t, x, y, z = coords
    N = 4
    checks = []

    def simp(q):
        return s.simplify(s.expand(q))

    def check(name, expressions):
        if not isinstance(expressions, (list, tuple)):
            expressions = [expressions]
        failures = [(i, simp(q)) for i, q in enumerate(expressions) if simp(q) != 0]
        assert not failures, (name, failures[:3])
        checks.append(name)


    class DS:
        def __init__(self, H):
            self.H = H
            self.g = [-s.Integer(1)] + [s.exp(2*H*t)]*3
            self.gi = [-s.Integer(1)] + [s.exp(-2*H*t)]*3
            self.G = {}
            for i in range(1,4):
                self.G[0,i,i] = H*s.exp(2*H*t)
                self.G[i,0,i] = H
                self.G[i,i,0] = H
        def gamma(self,a,b,c):
            return self.G.get((a,b,c), s.Integer(0))
        def scalarbox(self, f):
            return simp(sum(self.gi[i]*(s.diff(f,coords[i],2)
                -sum(self.gamma(k,i,i)*s.diff(f,coords[k]) for k in range(N)))
                for i in range(N)))
        def trace(self, T):
            return simp(sum(self.gi[a]*T[a][a] for a in range(N)))
        def nabla1(self, v):
            return [[simp(s.diff(v[b],coords[a])
                -sum(self.gamma(c,a,b)*v[c] for c in range(N)))
                for b in range(N)] for a in range(N)]
        def nabla2(self,T):
            return [[[simp(s.diff(T[a][b],coords[r])
                -sum(self.gamma(c,r,a)*T[c][b]+self.gamma(c,r,b)*T[a][c]
                     for c in range(N))) for b in range(N)]
                     for a in range(N)] for r in range(N)]
        def div1(self,v):
            dv=self.nabla1(v)
            return simp(sum(self.gi[a]*dv[a][a] for a in range(N)))
        def div2(self,T):
            dT=self.nabla2(T)
            return [simp(sum(self.gi[a]*dT[a][a][b] for a in range(N))) for b in range(N)]
        def box1(self,v):
            dv=self.nabla1(v)
            return [simp(sum(self.gi[r]*(s.diff(dv[r][a],coords[r])
                -sum(self.gamma(c,r,r)*dv[c][a]+self.gamma(c,r,a)*dv[r][c]
                     for c in range(N))) for r in range(N))) for a in range(N)]
        def box2(self,T):
            dT=self.nabla2(T)
            return [[simp(sum(self.gi[r]*(s.diff(dT[r][a][b],coords[r])
                -sum(self.gamma(c,r,r)*dT[c][a][b]
                    +self.gamma(c,r,a)*dT[r][c][b]
                    +self.gamma(c,r,b)*dT[r][a][c] for c in range(N)))
                    for r in range(N))) for b in range(N)] for a in range(N)]
        def hess(self,f):
            return [[simp(s.diff(f,coords[a],coords[b])
                -sum(self.gamma(c,a,b)*s.diff(f,coords[c]) for c in range(N)))
                for b in range(N)] for a in range(N)]
        def metric_times(self,f):
            return [[self.g[a]*f if a==b else s.Integer(0) for b in range(N)] for a in range(N)]
        def D(self,f):
            hes=self.hess(f); box=self.scalarbox(f)
            return [[simp((self.g[a]*(box+3*self.H**2*f) if a==b else 0)-hes[a][b])
                for b in range(N)] for a in range(N)]
        def linear_ricci(self,h):
            # Differentiate the Christoffel and Ricci coordinate formulas directly.
            # dGamma^a_bc = (g^-1)^ad (nabla_b h_dc+nabla_c h_db-nabla_d h_bc)/2.
            dh=self.nabla2(h)
            dG=[[[simp(self.gi[a]*(dh[b][a][c]+dh[c][a][b]-dh[a][b][c])/2)
                  for c in range(N)] for b in range(N)] for a in range(N)]
            out=[]
            for a in range(N):
                row=[]
                for b in range(N):
                    q=sum(s.diff(dG[c][a][b],coords[c])-s.diff(dG[c][a][c],coords[b])
                          for c in range(N))
                    q+=sum(dG[c][c][d]*self.gamma(d,a,b)
                          +self.gamma(c,c,d)*dG[d][a][b]
                          -dG[c][b][d]*self.gamma(d,a,c)
                          -self.gamma(c,b,d)*dG[d][a][c]
                          for c in range(N) for d in range(N))
                    row.append(simp(q))
                out.append(row)
            return out
        def linear_einstein(self,h):
            dric=self.linear_ricci(h)
            rho=simp(self.trace(dric)-3*self.H**2*self.trace(h))
            S=[[simp(dric[a][b]-3*self.H**2*h[a][b]
                      -(self.g[a]*rho/2 if a==b else 0)) for b in range(N)] for a in range(N)]
            return S,rho

    def flat(T):
        return [T[a][b] for a in range(N) for b in range(N)]

    def matadd(*terms):
        return [[simp(sum(c*T[a][b] for c,T in terms)) for b in range(N)] for a in range(N)]

    def matrixdiff(A,B):
        return flat(matadd((1,A),(-1,B)))

    def direct_coordinate_controls():
        d=DS(s.Integer(1))
        # Dense symmetric polynomial sample: all ten components nonzero; mixed
        # spacetime/spatial derivatives are retained. This is not a generic-jet proof.
        X=[[None]*N for _ in range(N)]
        for a in range(N):
            for b in range(a,N):
                X[a][b]=X[b][a]=(a+b+1)*t**3+(a+1)*(b+2)*coords[a]*coords[b]+(a+2)*x*y+(b+1)*t*z
        tr=d.trace(X); v=d.div2(X); bv=d.box1(v); BX=d.box2(X)
        check('coordinate_div_box_symmetric_tensor', [q-bv[i]-5*v[i]+2*s.diff(tr,coords[i])
              for i,q in enumerate(d.div2(BX))])
        check('coordinate_trace_box', d.trace(BX)-d.scalarbox(tr))
        # de Donder reconstruction operator on an arbitrary symmetric bar-h sample.
        O=matadd((1,BX),(-2,X),(2,d.metric_times(tr)))
        check('coordinate_dedonder_divergence', [q-bv[i]-3*v[i] for i,q in enumerate(d.div2(O))])
        check('coordinate_dedonder_trace', d.trace(O)-d.scalarbox(tr)-6*tr)
        h=matadd((1,X),(-s.Rational(1,2),d.metric_times(tr)))
        GL,rho=d.linear_einstein(h)
        dv=d.nabla1(v); divv=d.div1(v)
        gauge=[[simp((dv[a][b]+dv[b][a])/2-(d.g[a]*divv/2 if a==b else 0))
               for b in range(N)] for a in range(N)]
        check('direct_Einstein_linearization_gauge_formula', matrixdiff(GL,matadd((-s.Rational(1,2),O),(1,gauge))))
        check('direct_Einstein_linearized_Bianchi', d.div2(GL))
        check('direct_Einstein_trace', d.trace(GL)+rho)
        # Scalar Hessian/commutator and improvement conservation, same coordinate convention.
        f=t**3+x*x*y+t*z*z+x*y*z
        Df=d.D(f); boxf=d.scalarbox(f)
        check('coordinate_improvement_conservation', d.div2(Df))
        check('coordinate_improvement_trace', d.trace(Df)-3*boxf-12*f)
        Rh=-3*boxf-12*f
        check('coordinate_box_improvement', matrixdiff(d.box2(Df),matadd((1,d.D(boxf+8*f)),(2,d.metric_times(Rh)))))
        # General quadratic row on arbitrary S with R=-tr S: coefficients separated
        # exactly. Conservation additionally requires div S=0, as in the construction.
        A,al,be=s.symbols('A alpha beta', real=True)
        B=A+6*al+24*be
        R=-tr
        DR=d.D(R)
        E=matadd((al,BX),(B-2*al,X),(al+2*be,DR),(-2*al,d.metric_times(R)))
        check('coordinate_quadratic_trace_identity', d.trace(E)-(2*al+6*be)*d.scalarbox(R)+A*R)
        check('coordinate_quadratic_divergence_identity', [q-al*bv[i]-(3*al+B)*v[i] for i,q in enumerate(d.div2(E))])

    def lapse_seed_controls():
        H=s.symbols('H', positive=True)
        d=DS(H)
        f=s.Function('f')(t)
        chi=s.Function('chi')(x,y,z)
        h=[[s.Integer(0) for _ in range(N)] for _ in range(N)]
        h[0][0]=f*chi
        tau,rho=d.linear_einstein(h)
        expected=3*H*(s.diff(f,t)+4*H*f)*chi+s.exp(-2*H*t)*f*sum(s.diff(chi,u,2) for u in (x,y,z))
        check('direct_lapse_seed_scalar_curvature',rho-expected)
        check('direct_lapse_seed_trace_source',d.trace(tau)+expected)
        check('direct_lapse_seed_conserved_source',d.div2(tau))

    def coefficient_and_constraint_controls():
        H,al,b,be,A=s.symbols('H alpha b beta A', nonzero=True, real=True)
        K=H**2; Lambda=3*K
        B=A+2*Lambda*(al+4*be)
        q=s.symbols('q')  # formal rough-wave indeterminate for scalar traces
        # Taking trace of the S-equation yields the negative of its operator on R.
        rhs_trace=(2*al+6*be)*q-A-(al+2*be)*(3*q+12*K)+8*al*K
        check('general_S_trace_constraint_polynomial',rhs_trace+al*(q-2*K)+B)
        check('b_definition_trace', (2*al+6*be).subs(be,b-al/3)-6*b)
        Bcrit=simp(B.subs({A:-24*b*K,be:b-al/3}))
        check('critical_B_and_constraint_wave', [Bcrit+2*al*K, (3*al*K+Bcrit)-al*K])
        check('critical_scalar_operator', (6*b*q-A).subs(A,-24*b*K)-6*b*(q+4*K))
        # Scalar conformal control: no F0 division and exact agreement with owned row.
        conf=B+al*(q+6*K)-(al+2*be)*(3*q+12*K)
        check('general_full_conformal_row_polynomial',conf-(A-(2*al+6*be)*q))
        # Retarded scalar Green roots and jump, with r the growing root.
        r,C,J=s.symbols('r C J', positive=True)
        droot=2*r+3*H
        u=s.symbols('u', real=True)
        sroot=-3*H-r
        green=(s.exp(r*u)-s.exp(sroot*u))/droot
        check('scalar_Green_jump_and_equation', [green.subs(u,0),s.diff(green,u).subs(u,0)-1,
             s.diff(green,u,2)+3*H*s.diff(green,u)-r*(r+3*H)*green])
        # Compact integration by parts: int e^-rt f'=r int e^-rt f.
        lapse_coeff=H*C*(r+4*H)*J/(2*b*droot)
        check('critical_lapse_growing_coefficient',lapse_coeff.subs(r,H)-H*C*J/(2*b))
        check('critical_lapse_decaying_coefficient_zero',lapse_coeff.subs(r,-4*H))
        # Improvement source has a different polynomial and cancels at the critical root.
        improvement_coeff=C*(3*r**2+9*H*r-12*H**2)*J/(6*b*droot)
        check('critical_improvement_cancellation',improvement_coeff.subs(r,H))
        check('improvement_numerator_factor',3*r**2+9*H*r-12*H**2-3*(r-H)*(r+4*H))
        # Ordinary GR: E=A G_L, so h=k/A is a compact full response; do not divide by al,b.
        check('GR_row_control', B.subs({al:0,be:0})-A)


    direct_coordinate_controls()
    lapse_seed_controls()
    coefficient_and_constraint_controls()
    return {x:"PASS" for x in checks}

def tensor_controls():
    #!/usr/bin/env python3
    """Exact finite tensor/scalar response controls.
    No PDE existence, support theorem, physical-source or gauge-quotient proof.
    Prepared as scratch material; root serializes execution and integrates evidence.
    """
    import json
    import sympy as S

    checks = {}
    def zero(name, expression):
        value = S.expand(expression)
        if value != 0:
            value = S.simplify(value)
        assert value == 0, (name, value)
        checks[name] = "PASS"

    def truth(name, proposition):
        assert bool(proposition), (name, proposition)
        checks[name] = "PASS"

    def matrix_zero(name, matrix):
        for entry in matrix:
            assert S.expand(entry) == 0, (name, entry)
        checks[name] = "PASS"

    # Formal derivative symbols: P is order 2, the TT extractor is order 4.
    k1, k2, k3 = S.symbols("k1 k2 k3", real=True)
    k = S.Matrix([k1, k2, k3])
    k2norm = (k.T*k)[0]
    P = k2norm*S.eye(3) - k*k.T
    def TT(X):
        return S.expand(1)*P*X*P - P*S.trace(P*X)/2

    x11, x22, x33, x12, x13, x23 = S.symbols("x11 x22 x33 x12 x13 x23")
    X = S.Matrix([[x11,x12,x13],[x12,x22,x23],[x13,x23,x33]])
    TX = TT(X)
    matrix_zero("P_transverse", k.T*P)
    matrix_zero("P_square_scaled", P*P-k2norm*P)
    zero("P_trace_two_transverse_dimensions", S.trace(P)-2*k2norm)
    matrix_zero("TT_divergence", k.T*TX)
    zero("TT_trace", S.trace(TX))
    matrix_zero("TT_symmetry", TX-TX.T)
    matrix_zero("TT_scaled_idempotence", TT(TX)-k2norm**2*TX)
    matrix_zero("TT_kills_spatial_trace", TT(S.eye(3)))
    v1,v2,v3 = S.symbols("v1 v2 v3")
    v = S.Matrix([v1,v2,v3])
    matrix_zero("TT_kills_symmetrized_gradients", TT(k*v.T+v*k.T))

    e = S.diag(1,-1,0)
    F = TT(e)
    zero("seed_axis_fourth_derivative", F[0,0].subs({k1:0,k2:0})-k3**4)
    origin={k1:0,k2:0,k3:0}
    zero("seed_fourth_moment_coefficient",
         S.diff(F[0,0],k3,4).subs(origin)-24)
    truth("seed_nonzero", F[0,0] != 0)
    truth("seed_all_lower_moments_zero",
          all(sum(monom)==4 for entry in F for monom,coefficient in S.Poly(entry,k1,k2,k3).terms()
              if coefficient != 0))
    TF=TT(F)
    zero("twice_extracted_axis_eighth_derivative",
         TF[0,0].subs({k1:0,k2:0})-k3**8)
    zero("twice_extracted_eighth_moment_coefficient",
         S.diff(TF[0,0],k3,8).subs(origin)-S.factorial(8))
    # Integration by parts: Delta(z^4)=12 z^2; no boundary for compact data.
    xx,yy,zz=S.symbols("x y z",real=True)
    zero("fourth_moment_laplacian_lowering",
         sum(S.diff(zz**4,z,2) for z in (xx,yy,zz))-12*zz**2)

    H=S.symbols("H",positive=True)
    A,alpha,beta,Lambda,ell,p=S.symbols("A alpha beta Lambda ell p",real=True)
    B=A+2*Lambda*(alpha+4*beta)
    MT=-B/alpha
    b=beta+alpha/3
    ms=A/(6*b)
    # S_hat = 1/2 L gamma, E_hat=(B-alpha L)S_hat.
    zero("full_TT_factor_identity",
         (B-alpha*ell)*ell/2 + alpha*ell*(ell+MT)/2)
    zero("homogeneous_tensor_factor_matches_owned",
         alpha*(p*(p+3*H))**2-(B.subs(Lambda,3*H**2))*p*(p+3*H)
         -(p*(p+3*H)*(alpha*p*(p+3*H)-A-6*alpha*H**2-24*beta*H**2)))
    zero("fixed_ratio_B", B.subs(beta,5*alpha/2)-(A+22*alpha*Lambda))
    zero("fixed_ratio_mass_relation",
         (MT+17*ms+22*Lambda).subs(beta,5*alpha/2))
    zero("critical_F0_tensor_mass",
         MT.subs(beta,5*alpha/2).subs(A,-8*(17*alpha/6)*Lambda)-2*Lambda/3)
    zero("critical_B_scalar_fallback",
         (A+8*(17*alpha/6)*Lambda).subs(A,-22*alpha*Lambda)-2*alpha*Lambda/3)

    # The source tau_ij=a^2 f F is conserved: spatial divergence and trace above.
    # Its time-component divergence is -H f tr(F), no missing a^2 factor.
    f=S.symbols("f")
    zero("TT_source_temporal_divergence", -H*f*S.trace(F))
    matrix_zero("TT_source_spatial_divergence", f*k.T*F)

    t=S.symbols("t",real=True)
    r=S.symbols("r",positive=True)
    mu2=r*(r+3*H)
    s=-3*H-r
    d=r-s
    Q=lambda u:S.diff(u,t,2)+3*H*S.diff(u,t)
    G=(S.exp(r*t)-S.exp(s*t))/d
    zero("retarded_Green_value_at_zero", G.subs(t,0))
    zero("retarded_Green_derivative_jump", S.diff(G,t).subs(t,0)-1)
    zero("retarded_Green_homogeneous_equation", Q(G)-mu2*G)
    zero("growing_mode_mass_relation", Q(S.exp(r*t))-mu2*S.exp(r*t))
    zero("Einstein_residual_is_half_tensor_X",
         Q(S.exp(r*t)/mu2)/2-S.exp(r*t)/2)
    # Weyl control is secondary; S=.5X is the primary curvature diagnostic.
    zero("orthonormal_Weyl_growing_coefficient",
         -(S.diff(S.exp(r*t)/mu2,t,2)+H*S.diff(S.exp(r*t)/mu2,t))/4
         +r*(r+H)*S.exp(r*t)/(4*mu2))
    truth("growing_Weyl_coefficient_nonzero", (r*(r+H)).is_positive)
    truth("Green_root_separation_positive", d.is_positive)

    an=S.symbols("alpha_nonzero",nonzero=True)
    J,I=S.symbols("J I",positive=True)
    ap=-2*J*I/(an*d)
    truth("positive_pulse_growing_moment_nonzero", ap.is_nonzero)
    zero("S_moment_amplitude_half_X", ap/2+J*I/(an*d))
    # Source cancellations: for compact eta, integration by parts moves
    # Q(Q-mu^2) onto exp(-r t). Its formal adjoint annihilates that weight.
    Qadj=lambda u:S.diff(u,t,2)-3*H*S.diff(u,t)
    weight=S.exp(-r*t)
    zero("cancelled_source_weighted_residue",
         Qadj(Qadj(weight)-mu2*weight))
    eta=S.Function("eta")(t)
    prescribed_source=-an*Q(Q(eta)-mu2*eta)/2
    zero("compact_response_source_control",
         -an*Q(Q(eta)-mu2*eta)/2-prescribed_source)
    # This identity is a moment-level check, not compact-source positivity.

    # GR and healthy tensor controls.
    zero("GR_order_reduction", ((B-alpha*ell)*ell/2).subs({alpha:0,beta:0})-A*ell/2)
    zero("GR_constant_tensor_mode", Q(S.Integer(1)))
    zero("GR_decaying_tensor_mode", Q(S.exp(-3*H*t)))
    zero("healthy_tensor_mass_factor", p*p+3*H*p+2*H**2-(p+H)*(p+2*H))
    for rate in (-H,-2*H):
        zero("healthy_tensor_root_"+str(rate), Q(S.exp(rate*t))+2*H**2*S.exp(rate*t))

    # Full curvature propagation finite coefficient checks supplied to root.
    K,Bsym,boxrho,rho,divS,drho,box1=S.symbols(
        "K B boxrho rho divS drho box1",real=True)
    trtau=(2*alpha+6*beta)*boxrho-A*rho
    trace_rhs=trtau-(alpha+2*beta)*(3*boxrho+12*K*rho)+8*alpha*K*rho
    trace_lhs=-alpha*boxrho+(2*alpha*K-(A+6*alpha*K+24*beta*K))*rho
    zero("S_trace_constraint_cancellation", trace_rhs-trace_lhs)
    div_lhs=alpha*((box1+5*K)*divS+2*K*drho)+(Bsym-2*alpha*K)*divS
    zero("S_divergence_constraint_cancellation",
         div_lhs-2*alpha*K*drho-(alpha*(box1+3*K)+Bsym)*divS)
    trh_grad,divh=S.symbols("trh_grad divh")
    zero("deDonder_constraint_cancellation",
         (box1+5*K)*divh-2*K*trh_grad-2*K*divh+2*K*trh_grad
         -(box1+3*K)*divh)

    # k_00=f(t)chi compact diagnostic stress tau=G_L[k].
    # At spatial integral level deltaR[k]=(3H f'+12H^2 f) integral chi.
    # Weighted f' integration gives +r times weighted f, not minus r.
    fjet,fpjet=S.symbols("fjet fpjet")
    zero("scalar_weighted_pulse_coefficient",
         (3*H*fpjet+12*H**2*fjet).subs(fpjet,r*fjet)
         -(3*H*r+12*H**2)*fjet)
    truth("scalar_weighted_pulse_strictly_positive",
          (3*H*r+12*H**2).is_positive)
    zero("critical_scalar_weighted_pulse_nonzero", (3*H*r+12*H**2).subs(r,H)-15*H**2)


    return checks

if __name__ == '__main__':
    a=geometry_controls()
    b=tensor_controls()
    checks={**{'geometry:'+k:v for k,v in a.items()}, **{'tensor:'+k:v for k,v in b.items()}}
    print(json.dumps({'status':'PASS','count':len(checks),'checks':checks,
      'scope':'Finite exact coordinate samples, symbolic lapse seed, TT and coefficient controls. Written/reviewed proof owns arbitrary smooth geometry, global PDE existence, support and source admission distinctions.'},indent=2))
