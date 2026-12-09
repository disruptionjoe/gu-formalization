#!/usr/bin/env python3
"""Real independent-dual bulk graph substitution; no physical datum adopted."""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/positive-graph-variation-certificates.json'
def run():
 checks=[]
 def ck(name,v):
  assert bool(v),name
  checks.append(name)
 def zero(M):return all(s.simplify(x)==0 for x in M)
 def real(v):return s.expand(s.re(v))
 x=s.symbols('x0:4',real=True);v=s.symbols('v0:4',real=True);a,b,c,d=s.symbols('a b c d',real=True);da,db,dc,dd=s.symbols('da db dc dd',real=True)
 u=s.Matrix([x[0]+s.I*x[1],x[2]+s.I*x[3]]);ud=s.Matrix([v[0]+s.I*v[1],v[2]+s.I*v[3]])
 P=s.Matrix([[a,c+s.I*d],[c-s.I*d,b]]);Pd=s.Matrix([[da,dc+s.I*dd],[dc-s.I*dd,db]])
 ell=s.symbols('l0:8',real=True);L=s.Matrix([[ell[0]+s.I*ell[1],ell[2]+s.I*ell[3]],[ell[4]+s.I*ell[5],ell[6]+s.I*ell[7]]])
 R=Pd+L.conjugate().T*P+P*L
 Q=real((u.conjugate().T*P*u)[0])/2
 density=real((u.conjugate().T*P*(ud-L*u))[0])
 Dt=lambda z:s.expand(sum(s.diff(z,xx)*vv for xx,vv in zip(x,v))+sum(s.diff(z,xx)*vv for xx,vv in zip([a,b,c,d],[da,db,dc,dd])))
 diss=real((u.conjugate().T*R*u)[0])/2
 ck('general n2 action identity',s.expand(density-Dt(Q)+diss)==0)
 ck('transport residual Hermitian',zero(R-R.conjugate().T))
 euler=s.Matrix([s.expand(s.diff(density,xx)-Dt(s.diff(density,vv)))for xx,vv in zip(x,v)])
 ck('Euler equals algebraic residual gradient',zero(euler+s.Matrix([s.diff(diss,xx)for xx in x])))
 ck('Euler has no velocities',all(not z.has(*v)for z in euler))
 ck('Euler is realification of minus R u',zero(euler+s.Matrix([s.re((R*u)[0]),s.im((R*u)[0]),s.re((R*u)[1]),s.im((R*u)[1])]).applyfunc(s.expand)))
 theta=s.Matrix([real((u.conjugate().T*P*u.diff(xx))[0])for xx in x]);omega=theta.jacobian(x).T-theta.jacobian(x)
 ck('real graph canonical potential exact',zero(theta-s.Matrix([s.diff(Q,xx)for xx in x])))
 ck('real graph symplectic pullback zero',zero(omega))
 # The original variational system retains its first-order equations.
 y=s.symbols('y0:4',real=True);yd=s.symbols('yd0:4',real=True);p=s.Matrix([[y[0]+s.I*y[1],y[2]+s.I*y[3]]]);pd=s.Matrix([[yd[0]+s.I*yd[1],yd[2]+s.I*yd[3]]])
 full=real((p*(ud-L*u))[0]);ELp=s.Matrix([s.diff(full,yy)for yy in y]);res=ud-L*u
 ck('independent bar yields original primal equation',zero(ELp-s.Matrix([s.re(res[0]),-s.im(res[0]),s.re(res[1]),-s.im(res[1])]).applyfunc(s.expand)))
 Dfull=lambda z:s.expand(sum(s.diff(z,xx)*vv for xx,vv in zip(x,v))+sum(s.diff(z,yy)*vv for yy,vv in zip(y,yd)))
 ELu=s.Matrix([s.diff(full,xx)-Dfull(s.diff(full,vv))for xx,vv in zip(x,v)]);dual=pd+p*L
 ck('independent primal yields original dual equation',zero(ELu+s.Matrix([s.re(dual[0]),-s.im(dual[0]),s.re(dual[1]),-s.im(dual[1])]).applyfunc(s.expand)))
 # Frozen controls: no choice of P intended as native physics.
 t=s.symbols('t',real=True);rot=s.Matrix([[0,-1],[1,0]]);ur=s.Matrix([t,0]);Id=s.eye(2)
 ck('rotation graph transported',rot.T+rot==s.zeros(2))
 ck('rotation control original off shell',ur.diff(t)-rot*ur==s.Matrix([1,-t]))
 ck('rotation control restricted density endpoint',s.expand((ur.T*(ur.diff(t)-rot*ur))[0]-s.diff((ur.T*ur)[0]/2,t))==0)
 lam=s.symbols('lambda',real=True);family=s.Matrix([t+lam*t*(1-t),0]);lf=(family.T*(family.diff(t)-rot*family))[0]
 ck('rotation variation fixes both endpoints',family.subs(t,0)==ur.subs(t,0)and family.subs(t,1)==ur.subs(t,1))
 ck('rotation offshell family action constant',s.simplify(s.integrate(lf,(t,0,1))-s.Rational(1,2))==0)
 ck('rotation endpoint action nonzero finite',s.integrate((ur.T*(ur.diff(t)-rot*ur))[0],(t,0,1))==s.Rational(1,2))
 bump=s.Matrix([t*(1-t),0]);rb=bump.diff(t)-rot*bump
 ck('review control same endpoints as zero solution',bump.subs(t,0)==s.zeros(2,1)and bump.subs(t,1)==s.zeros(2,1))
 ck('review control off shell despite same endpoints',rb.subs(t,s.Rational(1,2))==s.Matrix([0,s.Rational(-1,4)]))
 ck('review control endpoint action zero',s.integrate((bump.T*(bump.diff(t)-rot*bump))[0],(t,0,1))==0)

 Lg=s.diag(1,-1);Pg=s.diag(s.exp(-2*t),s.exp(2*t));Rg=Pg.diff(t)+Lg.T*Pg+Pg*Lg
 ck('hyperbolic positive transported graph',zero(Rg)and all(Pg[i,i].is_positive for i in range(2)))
 ck('hyperbolic offshell history',s.Matrix([1,0]).diff(t)-Lg*s.Matrix([1,0])==s.Matrix([-1,0]))
 ck('hyperbolic restricted action endpoint',s.simplify((-Pg[0,0])-s.diff(Pg[0,0]/2,t))==0)
 ck('fixed positive nontransported graph algebraic residual',Id*Lg+Lg.T*Id==s.diag(2,-2))
 # Mixed bosonic compensation leaves a bosonic form, with fermionic radical.
 q,pi=s.symbols('q pi',real=True);Pq=s.diag(1+q,2);Qq=real((u.conjugate().T*Pq*u)[0])/2;coords=[q,pi,*x]
 tq=s.Matrix([pi+s.diff(Qq,q),0]+[real((u.conjugate().T*Pq*u.diff(xx))[0])for xx in x])
 W=tq.jacobian(coords).T-tq.jacobian(coords);WB=s.zeros(6);WB[0,1]=-1;WB[1,0]=1
 ck('compensated joint pullback is bosonic form',zero(W-WB));ck('joint symplectic rank2',W.rank()==2)
 for j in range(2,6):ck('fermionic tangent radical '+str(j),W[:,j]==s.zeros(6,1))
 # A boundary generating term changes endpoint variation, never compact-support Euler equations.
 ck('total derivative Euler zero',zero(s.Matrix([s.diff(Dt(Q),xx)-Dt(s.diff(Dt(Q),vv))for xx,vv in zip(x,v)])))
 dims={'n':1920,'real_full_fermion_phase':7680,'real_graph':3840,'graph_symplectic_rank':0,'graph_radical_dimension':3840}
 ck('full carrier dimension arithmetic',dims['real_full_fermion_phase']==4*dims['n']and dims['real_graph']==2*dims['n'])
 deps=['tests/program-focus/positive_graph_variation_probe.py','Lean/GUFormalization/PositiveGraphVariation.lean','lab/process/positive-graph-variation-preregistration.json','explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/e2-action-adjoint-2026-12-08.md']
 return {'status':'ESTABLISHED','claim':'Structural variational-loss theorem for declared real commuting finite coefficient graph substitution; no physical-state exclusion','checks':len(checks),'check_names':checks,'identity':'L_graph = d_t(udagger P u/2) - udagger (Pdot+Ldagger P+P L)u/2','restricted_equation':'(Pdot+Ldagger P+P L)u=0, no udot','dimensions':dims,'control_residuals':{'rotation':['1','-t'],'hyperbolic_constant_history':['-1','0']},'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'limits':['Finite commuting coefficients, not Grassmann/CAR quantization.','Prescribed background only; coupled q equation and full PDE remain separate.','Only substitution before variation is excluded as equivalent; endpoint polarization and varying first survive.']}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text()),'certificate drift'
 print(json.dumps({'status':d['status'],'checks':d['checks'],'dimensions':d['dimensions']}))
