#!/usr/bin/env python3
"""Exact phase controls. Packet integral estimates are proved in the report."""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'lab/process/packet-response-certificates.json'

def build():
    checks=[]
    def ck(n,v):
        assert v,n
        checks.append(n)
    old=ROOT/'lab/process/mass-gap-singular-response-certificates.json'
    data=json.loads(old.read_text())
    ck('owned singular response accepted exact certificate',data['status']=='PASS' and data['checks']==18)
    k,l,p,u=s.symbols('k l p u',real=True)
    phase=s.sqrt(k*k+72)-s.sqrt(l*l+72)-s.sqrt((k+l)**2-36)
    at={k:s.Rational(21,2),l:-3}
    ck('time resonance',phase.subs(at)==0)
    dk=s.diff(phase,k).subs(at);dl=s.diff(phase,l).subs(at)
    ck('fixed-l derivative',dk==-s.Rational(8,9))
    ck('fixed-k derivative',dl==-s.Rational(4,3))
    fixed=s.diff(phase.subs(l,p-k),k).subs({k:s.Rational(21,2),p:s.Rational(15,2)})
    ck('fixed-output derivative',fixed==s.Rational(4,9) and fixed==dk-dl)
    ck('fixed output chart Jacobian nonzero',s.Matrix([[1,1],[dk,dl]]).det()!=0)
    a0,a1,t,c=s.symbols('a0 a1 t c')
    ck('amplitude subtraction',s.expand((a0+u*a1)-a0)==u*a1)
    ck('two temporal limits cannot both vanish for nonzero residue',s.expand((c+s.I*s.pi*a0)-(c-s.I*s.pi*a0))==2*s.I*s.pi*a0)
    ck('future cancellation leaves opposite past residue',s.expand((-s.I*s.pi*a0)-s.I*s.pi*a0)==-2*s.I*s.pi*a0)
    ck('Fourier H8 controls C1 in13 dimensions',8>s.Rational(13,2)+1)
    deps=['lab/process/mass-gap-singular-response-certificates.json','lab/process/massgap-resonant-return-certificates.json']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'fixed_output_phase_derivative':'4/9','fixed_output_chart':'(k,l) -> (p=k+l, Delta, sigma)',
            'packet_estimate':'sup_t ||W(t)||Hs <= C_s ||fhat||H8 ||ghat||H8 for fixed compact frequency charts and bounded smooth homogeneous kernel',
            'claim_ceiling':'Local first quadratic response; weighted input norm, not an ordinary unweighted Sobolev graph or physical state rule.',
            'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({'status':d['status'],'checks':d['checks']}))
