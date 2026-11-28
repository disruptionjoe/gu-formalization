#!/usr/bin/env python3
"""Exact selected frozen K95 polarization/readout controls; no physical gap theorem."""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import D,FACTORS,add,scale,compact_symbol,cp
from printed_equation_jets_symbol_probe import engine
ROOT=Path(__file__).resolve().parents[2]
DEPS=['tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','lab/process/cw-symmetry-domain-certificates.json']
def build():
 checks=[]
 def ck(k,v):
  assert v,k
  checks.append(k)
 e=engine(D);k,w,p,n=s.symbols('k w p n',real=True)
 xi={0:w,3:p,4:n};z={a:s.I*v for a,v in xi.items()};q=-w*w+p*p+n*n
 cov=lambda x:{(1<<a,0):v for a,v in x.items()}
 P=lambda x,T:e.Phi(e.wedge(cov(x),T))
 beta={(2,32):s.Integer(1),(32,2):s.Integer(-1)}
 Pb=P(z,beta);v=add(scale(k,beta),scale(-1,Pb));res=add(scale(k,v),P(z,v))
 ck('held K95 horizontal and positive normal frame',D[:6]==[-1,1,1,1,1,1])
 ck('actual native symbol equals compact adapter',Pb==compact_symbol(z,beta))
 ck('actual full residual',(res==scale(k*k-4*q,beta)))
 gamma={1<<a:D[a]*x for a,x in xi.items()}
 ck('Clifford square',cp(gamma,gamma)=={0:q})
 gamma_form={(0,c):s.I*x for c,x in gamma.items()}
 ck('mixed A1 forward formula',Pb==scale(2,e.wedge(gamma_form,beta)))
 ck('A1 square formula',P(z,Pb)==scale(4*q,beta))
 observed={a:x for a,x in v.items() if a[0]&15}
 ck('only horizontal row1 retained',set(a for a,c in observed)=={2})
 ck('observed grade1 coefficient',observed[(2,32)]==k)
 ck('compact normal bivector coefficient',observed[(2,48)]==-2*s.I*n)
 ck('compact bivector square minus identity',cp({48:1},{48:1})=={0:-1})
 curl=e.wedge(cov({0:s.I*w,3:s.I*p}),observed)
 # Exterior ordering theta1 wedge theta3 is opposite theta3 wedge theta1.
 ck('observed curl31',curl[(10,48)]==-2*p*n)
 ck('spatial curl suppressed at rest only',s.simplify(curl[(10,48)].subs(p,0))==0)
 ck('real primary-minus quadratures',all(e.real_skew({a:fn(x) for a,x in v.items() if fn(x)!=0}) for fn in [s.re,s.im]))
 ck('opposed covector conjugate',add(scale(k,beta),scale(-1,P({a:-x for a,x in z.items()},beta)))=={a:s.conjugate(x)for a,x in v.items()})
 # v1 inverse on q=k²/4: gamma5(k+2icxi)/(2k²).
 row={c:x for (a,c),x in v.items() if a==2}
 left=cp({32:1},add({0:k},scale(2*s.I,gamma)))
 ck('complete observed row left inverse numerator',cp(left,row)=={0:k*k+4*q})
 ck('complete observed row right inverse numerator',cp(row,left)=={0:k*k+4*q})
 u=s.symbols('u',positive=True);nn=(u+35/u)/2;ww=(u-35/u)/2;mm=(u*u-49)*(u*u-25)/(4*u*u)
 ck('rational near-threshold dispersion',s.factor(nn*nn-36-mm)==0 and s.factor(ww*ww-1-mm)==0)
 ck('threshold limits',s.limit(mm,u,7,dir='+')==0 and s.limit(nn,u,7,dir='+')==6 and s.limit(ww,u,7,dir='+')==1)
 for uu in [s.Rational(15,2),s.Rational(71,10),s.Rational(701,100)]:
  values={k:12,p:1,n:nn.subs(u,uu),w:ww.subs(u,uu)};vv={a:s.expand(x.subs(values)) for a,x in v.items()};zz={a:x.subs(values)for a,x in z.items()}
  ck('native rational shell '+str(uu),not add(scale(12,vv),P(zz,vv)))
  N=values[n]**2;m=N-36
  ck('all-shell core and frequency margin '+str(uu),m>0 and all(1+N+s.Rational(36,a)>1 for a in FACTORS))
  ck('nonzero compact curl '+str(uu),s.simplify((-2*p*n).subs(values))!=0)
 # Full-dimensional transverse extension, using an exact non-coordinate shell point.
 x={0:s.Rational(17,2),1:s.Rational(1,2),2:s.Rational(1,2),3:1,4:s.Rational(21,2),5:s.Rational(1,2),10:2}
 qq=sum(D[a]*v*v for a,v in x.items());kk=s.sqrt(4*qq)
 ck('noncoordinate shell positive and in core',qq>0 and sum(D[a]*v*v for a,v in x.items()if a>=4)>qq and x[1]!=0 and x[5]!=0)
 # h(theta_i)=theta_i-<theta_i,xi>/q xi.
 h=lambda i:{a:s.Rational(a==i)-D[i]*x.get(i,0)*x.get(a,0)/qq for a in range(14)}
 h1,h5=h(1),h(5)
 B={(1<<a,1<<b):s.expand(D[b]*(h1[a]*h5[b]-h5[a]*h1[b]))for a in range(14)for b in range(14)};B={a:v for a,v in B.items()if v}
 zz={a:s.I*v for a,v in x.items()};PB=P(zz,B)
 ck('smooth transverse A1 extension native square',P(zz,PB)==scale(4*qq,B))
 V=add(scale(kk,B),scale(-1,PB))
 ck('smooth transverse extension actual kernel',not add(scale(kk,V),P(zz,V)))
 ck('smooth extension compact readout remains nonzero',V.get((2,48),0)!=0)
 # Calibrated curl diagnostic: a pure linear gradient is curl-free but is not
 # a nonzero L=k+P shell for k nonzero. T is not assumed to be a connection.
 X={(0,48):s.Integer(1)};gradient=e.wedge(cov(z),X)
 ck('pure longitudinal native symbol zero',not P(z,gradient))
 ck('pure longitudinal full curl zero',not e.wedge(cov(z),gradient))
 ck('pure longitudinal L residual k gradient',add(scale(k,gradient),P(z,gradient))==scale(k,gradient))
 # Exact compact Clifford detector by trace pairing; this is not a Riesz map.
 ck('compact matrix nonzero by trace dual',cp({48:-1},{48:-2*s.I*n})[0]==-2*s.I*n)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'native_residual':'(kappa^2-4*(-omega^2+p^2+n^2))*beta','readout':'v_1=kappa gamma5-2i c(xi)gamma5; compact gamma45=-2i n','curl':'(d s*T)_(31,gamma45)=2 p n; stored theta1 wedge theta3 coefficient=-2 p n','dependencies':{a:hashlib.sha256((ROOT/a).read_bytes()).hexdigest()for a in DEPS},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['Finite controls do not formalize the smooth-packet proof.','Auxiliary linear readout support is not a particle pole, positive physical residue or quantum mass gap.','Primitive current detector is off-shell with independent bars, not an on-shell physical quotient theorem.']}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output');a=ap.parse_args();d=build();t=json.dumps(d,indent=2)+'\n'
 if a.output:Path(a.output).write_text(t)
 else:print(t,end='')
