#!/usr/bin/env python3
"""Finite feedback and Fourier-packet controls; general theorem is written proof."""
import sys
sys.dont_write_bytecode=True
import sympy as s
from pathlib import Path
import argparse,json,hashlib
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/wedge-finite-feedback-certificates.json'
def run():
 checks=[];rows=[]
 def ck(n,x):assert bool(x),n;checks.append(n)
 for m in (1,2,3):
  for r in (2,4,6):
   C=s.Matrix(m,r,lambda i,j:(j+1)**i);B=s.Matrix(r,m,lambda i,j:(-1)**(i+j)*(i+j+1));D=s.Matrix(m,m,lambda i,j:-2*(i+1) if i==j else i-j);L=7*s.eye(r);A=L.row_join(B).col_join(C.row_join(D));ker=C.nullspace()
   ck(f'{m}/{r} readout rank',C.rank()==min(m,r));ck(f'{m}/{r} retained dimension',len(ker)==max(r-m,0))
   for j,v in enumerate(ker):
    w=v.col_join(s.zeros(m,1));ck(f'{m}/{r}/{j} exact embedded eigenvector',A*w==7*w)
   z=s.symbols('z');char=A.charpoly(z).as_expr();ck(f'{m}/{r} characteristic divisibility',s.rem(char,(z-7)**max(r-m,0),z)==0)
   rows.append({'controller_dimension':m,'repeated_unstable_dimension':r,'readout_rank':C.rank(),'retained_eigenvectors':len(ker)})
 A=s.Matrix([[1,1],[-4,-3]]);z=s.symbols('z');ck('isolated unstable mode can be stabilized',s.expand(A.charpoly(z).as_expr()-(z+1)**2)==0);ck('stable Jordan residual', (A+s.eye(2))**2==s.zeros(2))
 eta,rho,eps=s.symbols('eta rho eps',real=True,positive=True)
 err=s.expand(s.integrate((eta**2-rho**2)**2,(eta,rho-eps,rho+eps))/(2*eps));ck('normalized box packet residual exact',s.simplify(err-4*rho**2*eps**2/3-eps**4/5)==0);ck('fixed eigenvalue residual tends zero',s.limit(err,eps,0)==0)
 obs=s.sqrt(2*eps);ck('fixed bounded local observation vanishes',s.limit(obs,eps,0)==0)
 ck('negative heat-symbol control',-rho**2<0)
 # Broad physical-space bump: all derivatives through order2 have nonincreasing L2 norm for R>=1,
 # while a nonzero unweighted integral grows as R^(d/2). This is a scaling control, not a chosen domain.
 R=s.symbols('R',positive=True);d=10
 ck('normal-space broad bump preserves norm exponent',2*(-d/2)+d==0)
 ck('whole-fibre readout grows',-d/2+d==5)
 ck('first derivative norm-square exponent',2*(-d/2-1)+d==-2)
 ck('second derivative norm-square exponent',2*(-d/2-2)+d==-4)
 deps=['explorations/conditional-build/wedge-retained-symbol-2026-11-28.md','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','lab/process/wedge-finite-feedback-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'finite_controls':rows,'packet_residual_squared':str(err),'isolated_stabilized_polynomial':str(A.charpoly(z).as_expr()),'limits':['Finite algebra and scaling controls do not prove the Hilbert-space theorem; see written proof.','No native L matrix recomputation; Nov28 growth theorem reused with actual lower terms.','Actual D2 actuator/readout and domain do not automatically satisfy the hypotheses.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();out=run()
 if a.write:OUT.write_text(json.dumps(out,indent=2)+'\n')
 else:assert out==json.loads(OUT.read_text())
 print(json.dumps({k:out[k]for k in ['status','checks','packet_residual_squared','isolated_stabilized_polynomial']}))
