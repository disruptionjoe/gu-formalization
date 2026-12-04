#!/usr/bin/env python3
"""Declared blind-spot controls. Exact algebra only; no missing physical map inferred."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/blind-spot-certificates.json'
def lc():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 a,b,c,F,H,w,q=s.symbols('a b c F H w q',nonzero=True,real=True)
 D=4*b*c-a*a;Fs=D/a;mu=a/(6*b);U=(F+a)**2/(4*b)-c
 Hd=(F+a)/(12*b)-2*H**2-q;wd=mu*(F-Fs)-3*H*w;qd=-2*H*q
 C=3*F*(H**2+q)-U/2+3*H*w
 Cd=s.diff(C,H)*Hd+s.diff(C,F)*w+s.diff(C,w)*wd+s.diff(C,q)*qd
 ck('curved constraint propagation',s.factor(Cd+4*H*C)==0)
 ck('curvature reconstruction',s.expand(6*(Hd+2*H**2+q)-(F+a)/(2*b))==0)
 ck('trace source identity',s.factor(3*mu*(F-Fs)-(F*(F+a)/(2*b)-2*(b*((F+a)/(2*b))**2-a*(F+a)/(2*b)+c)))==0)
 ck('constant F trace unique',s.factor(wd.subs(w,0)-mu*(F-Fs))==0)
 Hs2=c/(6*a)
 ck('constant F constraint',s.factor(C.subs({F:Fs,w:0})-3*Fs*(H**2+q-Hs2))==0)
 ck('constant F Hdot=q',s.factor(Hd.subs(F,Fs).subs(q,Hs2-H**2)-(Hs2-H**2))==0)
 ck('Einstein static residual nonzero',s.factor(C.subs({F:Fs,w:0,H:0,q:(Fs+a)/(12*b)})-Fs*c/(2*a))==0)
 t,h=s.symbols('t h',positive=True)
 for name,ht,qt in [('closed',h*s.tanh(h*t),h*h/s.cosh(h*t)**2),('open',h/s.tanh(h*t),-h*h/s.sinh(h*t)**2),('flat',h,s.Integer(0))]:
  ck(name+' constant curvature',s.simplify(ht**2+qt-h*h)==0)
  ck(name+' Hdot',s.simplify(s.diff(ht,t)-qt)==0)
  ck(name+' qdot',s.simplify(s.diff(qt,t)+2*ht*qt)==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'constraint':'Cdot=-4HC','constant_F':'F=(4bc-a^2)/a, H^2+q=c/(6a); slicings of same local de Sitter geometry','scope':'Same owned leading reduced action, FLRW constant spatial curvature; no full GU or global vacuum selection.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['lc']);p.add_argument('--verify',action='store_true');z=p.parse_args();r=globals()[z.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{'stages':{}};digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 if z.verify:assert d['stages'][z.stage]==r and d['probe_sha256']==digest
 else:d['stages'][z.stage]=r;d['probe_sha256']=digest;OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(z.stage,r['status'],r['checks'])
if __name__=='__main__':main()
