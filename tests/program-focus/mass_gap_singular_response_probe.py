#!/usr/bin/env python3
"""Exact local phase/residue controls; distributions are proved in the report."""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/mass-gap-singular-response-certificates.json'
def build():
    checks=[]
    def ck(n,v):
        assert v,n
        checks.append(n)
    oldpath=ROOT/'lab/process/massgap-resonant-return-certificates.json'
    old=json.loads(oldpath.read_text())
    ck('owned certificate44 checks',old['status']=='PASS' and old['checks']==44)
    for p,h in old['dependencies'].items():
        ck('dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
    ck('owned nonzero complete receiver',old['resonant_receiver']==[[5,'-1080'],[20,'-648'],[36,'-576']])
    k4,k5,l4,l5=s.symbols('k4 k5 l4 l5',real=True)
    wp=s.sqrt(k4*k4+k5*k5+36)
    wm=-s.sqrt(l4*l4+l5*l5+36)
    wo=s.sqrt((k4+l4)**2+(k5+l5)**2-36)
    phase=wp+wm-wo
    at={k4:s.Rational(21,2),k5:6,l4:-3,l5:-6}
    ck('retained frequencies',wp.subs(at)==s.Rational(27,2) and wm.subs(at)==-9)
    ck('deleted output frequency',wo.subs(at)==s.Rational(9,2))
    ck('phase zero',phase.subs(at)==0)
    derivative=s.diff(phase,k4).subs(at)
    ck('simple phase derivative',derivative==-s.Rational(8,9))
    q=-(wp+wm)**2+(k4+l4)**2+(k5+l5)**2
    # differential square is -q; a=-1 shell factor is 144-4*q.
    shell=144-4*q
    ck('shell equals4 phase times frequency sum',s.simplify(shell-4*phase*(wp+wm+wo))==0)
    ck('nonzero shell normal coefficient',4*(wp+wm+wo).subs(at)==36)
    x,eps=s.symbols('x eps',real=True,nonzero=True)
    ck('boundary value algebra',s.simplify(1/(x+s.I*eps)-(x-s.I*eps)/(x*x+eps*eps))==0)
    ck('opposite prescriptions difference',s.simplify(1/(x+s.I*eps)-1/(x-s.I*eps)+2*s.I*eps/(x*x+eps*eps))==0)
    # A calibrated simple matrix pencil with the same transverse pole.
    M=s.diag(x,2+x);R=s.diag(1,0);H=s.diag(0,1/(2+x))
    ck('simple pole inverse control',s.simplify(M*(R/x+H)-s.eye(2))==s.zeros(2))
    ck('residue homogeneous on shell',M.subs(x,0)*R==s.zeros(2))
    ck('wrong pole residue fails',M.subs(x,0)*s.eye(2)!=s.zeros(2))
    return {'status':'PASS','checks':len(checks),'check_names':checks,'phase_derivative':str(derivative),'shell_over_phase_on_resonance':'36','receiver_normalization':'owned RQ is nonzero; not identified with unit temporal residue','owned_certificate_sha256':hashlib.sha256(oldpath.read_bytes()).hexdigest(),'distribution_scope':'local smooth-coefficient multiplication and distributional division, not bilinear Sobolev boundedness or nonlinear closure'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({'status':d['status'],'checks':d['checks']}))
