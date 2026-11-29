#!/usr/bin/env python3
"""John symbol and native A1 lift; L2/transform proofs remain reviewed prose."""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D, FACTORS, add, scale, compact_symbol
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/k2-john-range-certificates.json'
def build():
    checks=[]
    def ck(n,v):
        assert v,n
        checks.append(n)
    pu,pv,pa,pb=s.symbols('pu pv pa pb')
    ck('Q22 equals4John',s.expand(-(pu-pb)**2+(pu+pb)**2+(pv-pa)**2-(pv+pa)**2-4*(pu*pb-pv*pa))==0)
    u,v,a,b=s.symbols('u v a b',real=True)
    den=1+a*a+b*b
    gauss=s.sqrt(s.pi/den)*s.exp(-u*u-v*v+(a*u+b*v)**2/den)
    ck('Gaussian John calibration',s.simplify(s.diff(gauss,u,b)-s.diff(gauss,v,a))==0)
    ck('Gaussian nonzero',gauss.subs({u:0,v:0,a:0,b:0})==s.sqrt(s.pi))
    kap,q=s.symbols('kap q')
    poly=kap**2*s.prod(kap**2-4*A*q for A in FACTORS)
    ck('19 distinct nonzero factors',len(FACTORS)==19 and len(set(FACTORS))==19 and 0 not in FACTORS)
    ck('massless scalarizer',s.expand(poly.subs(q,0))==kap**40)
    ck('native mass shell',poly.subs({kap:12,q:-36})==0)
    ck('wrong spectator mass not a native shell',poly.subs({kap:12,q:-25})!=0)
    e=engine(D);seed={(1<<6,1<<7):s.Integer(1),(1<<7,1<<6):s.Integer(-1)}
    def P(z,Y):return e.Phi(e.wedge({(1<<i,0):value for i,value in z.items()},Y))
    # active axes t,x,s,y=0,1,2,10; positive spectator4; seed6,7.
    for label,xi in [('base',{0:1,1:1,4:6}),('mixed',{0:5,1:4,2:3,4:6}),('normal',{0:3,1:5,10:4,4:6})]:
        ck(label+' active null',sum(D[i]*value**2 for i,value in xi.items() if i!=4)==0)
        z={i:s.I*value for i,value in xi.items()}
        p=P(z,seed)
        ck(label+' actual compact binding',p==compact_symbol(z,seed))
        ck(label+' native square144',P(z,p)==scale(144,seed))
        T=add(scale(12,seed),scale(-1,p))
        ck(label+' full native kernel',not add(scale(12,T),P(z,T)))
        ck(label+' grade1 injectivity',{key:val for key,val in T.items() if key[1].bit_count()==1}==scale(12,seed))
        ck(label+' commonCW interior',sum(D[i]*value**2 for i,value in xi.items() if i!=0)>36)
    z={0:s.I,1:s.I,4:5*s.I};p=P(z,seed);bad=add(scale(12,seed),scale(-1,p))
    ck('wrong spectator full residual',add(scale(12,bad),P(z,bad))==scale(44,seed))
    delta=s.symbols('delta');N=s.Matrix([[0,1],[delta,0]])
    ck('half rank squared identity',N*N==delta*s.eye(2))
    ck('threshold half rank',N.subs(delta,0).rank()==1)
    ck('away half rank', (N.subs(delta,4)+2*s.eye(2)).rank()==1)
    deps=['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/printed-state-completion-certificates.json','explorations/conditional-build/cw-state-lifting-2026-11-28.md']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'scalarizer_at_zero':'kap^40','active_axes':[0,1,2,10],'spectator_axis':4,'spectator_frequency':6,'native_seed':[[64,128,'1'],[128,64,'-1']],'claim_ceiling':'native sparse examples bind the analytic A1 proof; no L2 or source-observer bridge certified by finite code','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({'status':d['status'],'checks':d['checks']}))
