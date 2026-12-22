"""Exact block and symbol-normalization controls; native proof is in the owner."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 h,lam,sig,z=s.symbols('h lambda sigma z', nonzero=True)
 rt=s.sqrt(2)
 A=s.Matrix([[0,1/rt],[1/rt,0]])
 D=s.Matrix([[0,1]]); B=s.Matrix([0,-1]); T=s.zeros(2)
 U=A.inv()*B
 ck('principal flag image and annihilator',U[1]==0 and D*U==s.zeros(1))
 Af=s.diag(s.zeros(1),A)
 Bf=s.BlockMatrix([[s.zeros(1),D],[B,T]]).as_explicit()
 pencil=sig*Af+lam*Bf; q=sig**2/2-lam**2
 ck('exact Lorentz symbol polynomial',s.simplify(pencil**3-q*pencil)==s.zeros(3))
 F=-A.inv()+lam**2*U*D
 ck('mass-one Schur determinant',s.simplify((s.eye(3)+pencil).det()-A.det()*(sig*s.eye(2)-F).det())==0)
 ck('mass-one radial roots',s.expand((sig*s.eye(2)-F).det())==sig**2-2*lam**2-2)
 Sl=s.diag(lam,1)
 clim=(Sl.inv()*F*Sl/lam).applyfunc(lambda x:s.limit(x,lam,s.oo))
 Kmass=2*clim
 ck('z frequency normalization factor two',Kmass==s.Matrix([[0,-2*rt],[-2*rt,0]]))
 ck('mass-one limiting spectrum',Kmass.charpoly().all_coeffs()==[1,0,-8])
 cs=[4,16,36,48,64,88,100,120,144,160,168,196,256,324,400,484,576]
 for c in cs:
  # Native polynomial forces q=1/c; this verifies the actual normalization,
  # not the omitted native eigenvalue multiplicities.
  norm=s.expand(q.subs(sig,lam*z/2)-s.Rational(1,c))
  ck('native squared-speed relation c='+str(c),s.expand(8*norm/lam**2)==z**2-8-s.Rational(8,c)/lam**2)
 Cinv=h/(1+3*h+2*h*h)
 B0=s.Matrix([5,7]);D0=s.Matrix([[11,13]])
 E0=s.eye(2)/h+s.Matrix([[17,19],[23,29]])+h*s.Matrix([[31,37],[41,43]])
 F0=-A.inv()*(E0-B0*Cinv*D0)
 F1=U*Cinv*D0+A.inv()*B0*Cinv*D
 F2=U*Cinv*D
 ck('full lower control retains flag',F1[1,0]==0 and F2[1,:]==s.zeros(1,2) and F2[:,0]==s.zeros(2,1))
 K=s.Matrix([[2*F1[0,0],2*F2[0,1]],[2*F0[1,0],2*F1[1,1]]])
 Sh=s.diag(h,1);Kh=s.simplify(Sh.inv()*K*Sh)
 ck('correct h conjugation has mass-only limit',Kh.applyfunc(lambda x:s.limit(x,h,0))==Kmass)
 ck('rescaled entries analytic at zero',all(s.denom(s.cancel(x)).subs(h,0)!=0 for x in Kh))
 ck('actual lower perturbation is retained',s.simplify(Kh-Kmass)!=s.zeros(2))
 ck('wrong conjugation retains pole',s.limit(h**2*(Sh*K*Sh.inv())[1,0],h,0)==-2*rt)
 ck('unscaled lower block has a genuine pole',s.limit(h*K[1,0],h,0)==-2*rt)
 a=s.symbols('a',real=True);J=s.Matrix([[a,1],[-h,a]])
 ck('defective limit permits nonreal splitting',J.charpoly().all_coeffs()==[1,-2*a,a**2+h])
 ck('defective limit is not semisimple',(J.subs(h,0)-a*s.eye(2)).rank()==1)
 ck('nonzero mode may be output-invisible',(s.Matrix([[1,0]])*s.diag(a,-a)*s.Matrix([0,1]))[0]==0)
 ck('trace/time norm sign matters',s.expand((sig**2/2+lam**2).subs(sig,lam*z/2)*8/lam**2)==z**2+8)
 deps=['lab/process/d2-frequency-clusters-preregistration-2026-12-21.json','explorations/conditional-build/d2-right-multiplier-2026-12-21.md','explorations/conditional-build/d2-frequency-connection-2026-12-21.md','explorations/conditional-build/d2-clock-analytic-2026-12-20.md','explorations/conditional-build/d2-tensor-response-2026-12-21.md','tests/program-focus/d2_frequency_clusters_probe.py']
 return dict(id='d2-frequency-clusters-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,native_polynomial_constants=cs,limiting_spectrum_contained_in=['-2sqrt(2)','2sqrt(2)'],scope='Exact algebraic controls for the written native asymptotic proof, not assembly of native finite-h matrices or endpoint response.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run();p=ROOT/'lab/process/d2-frequency-clusters-certificates.json'
 if args.write:p.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(p.read_text())==d,'certificate drift'
 print(json.dumps({k:d[k]for k in ['outcome','check_count','limiting_spectrum_contained_in']}))
