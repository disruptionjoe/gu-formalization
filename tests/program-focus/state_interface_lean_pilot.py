"""Replay generic Packet C interface proofs and finite mutation controls.

No native GU realization, positive state, PDE domain or physical energy is inferred.
Run with --write lab/process/state-interface-lean-pilot.json to refresh evidence,
or --check that path to replay it. --lean-project may name a matching cached checkout.
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
LEAN = 'Lean/GUFormalization/StateInterface.lean'
DECLARATIONS = ['quotient_descent_iff', 'faithful_quotient_iff',
                'representative_iff_kernel', 'pairing_descent_iff',
                'combined_descent_iff', 'domain_composition', 'transported_invariance']
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
CONTRACT = {
    'scope': 'generic real linear interface and exact finite fixtures, not native GU physics',
    'nullspace': 'N=ker h, P=h.T*h, supplied positive Euclidean target for fixtures only',
    'descent': 'ker h subset ker r',
    'pairing_descent': 'ker r subset ker h',
    'faithful': 'ker r = ker h',
    'flux': '(tau*r).T*beta*(tau*r)=0',
    'invariant': 'A(im r) subset im r',
    'conserved_pairing': 'independent obligation; supplied K satisfies r*K=A*r and K.T*P+P*K=0',
    'not_certified': ['maximal isotropy', 'stationary branch membership', 'complex GNS construction',
                      'PDE closure', 'native John invariance', 'physical adjoint/current',
                      'nonempty domains at all parameter values'],
}


def digest(value):
    if not isinstance(value, bytes):
        value = json.dumps(value, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(value).hexdigest()


def kernel_included(a, b):
    return all(b*v == s.zeros(b.rows, 1) for v in a.nullspace())


def evaluate(h, r, tau, beta, A):
    # Exact rational linear algebra; no tolerance or fitted norm.
    b = tau*r
    descent = kernel_included(h, r)
    pairing = kernel_included(r, h)
    return dict(descent=descent, pairing_descent=pairing,
                faithful=descent and pairing,
                isotropic=b.T*beta*b == s.zeros(r.cols),
                invariant=r.row_join(A*r).rank() == r.rank())


def fixtures():
    I=s.eye(2); Z=s.zeros(2); J=s.Matrix([[0,1],[-1,0]])
    p=s.Matrix([[1,0]]); line=s.Matrix([[1,0],[0,0]])
    swap=s.Matrix([[0,1],[1,0]])
    # Expectations are fixed from the admitted contract, not inferred from outputs.
    rows=[
        ('faithful_line',p,line,I,J,Z,[True,True,True,True,True]),
        ('zero_realized_space',Z,Z,I,J,Z,[True,True,True,True,True]),
        ('collapsed_positive_coordinate',p,Z,I,J,Z,[True,False,False,True,True]),
        ('null_coordinate_leaks',p,s.Matrix([[0,1],[0,0]]),I,J,Z,[False,False,False,True,True]),
        ('faithful_plane_has_flux',I,I,I,J,Z,[True,True,True,False,True]),
        ('faithful_line_exits_under_swap',p,line,I,J,swap,[True,True,True,True,False]),
        ('faithful_line_with_growth',p,line,I,J,I,[True,True,True,True,True]),
        ('faithful_line_equivalent_scale',p,2*line,I,J,Z,[True,True,True,True,True]),
    ]
    out=[]
    for name,h,r,tau,beta,A,expected in rows:
        got=evaluate(h,r,tau,beta,A)
        if list(got.values()) != expected:
            raise ValueError(f'{name}: {got} != {expected}')
        out.append(dict(name=name, inputs={k:str(v) for k,v in
            dict(h=h,r=r,tau=tau,beta=beta,A=A).items()}, expected=expected, actual=got))
    P=p.T*p; K=I
    controls={
        'growth_intertwines': line*K == I*line,
        'growth_does_not_conserve_pairing': K.T*P+P*K == 2*P and 2*P != Z,
        'positive_norm_explicit_growth': (s.exp(1)*s.Matrix([1,0])).T*P*(s.exp(1)*s.Matrix([1,0])) == s.Matrix([[s.exp(2)]]),
        'collapsed_witness_pairing_ambiguity': (Z*s.Matrix([1,0]) == Z*s.zeros(2,1) and P[0,0] == 1),
        'nonisotropic_plane_witness': (s.Matrix([1,0]).T*J*s.Matrix([0,1]))[0] == 1,
        'swap_exit_witness': swap*s.Matrix([1,0]) == s.Matrix([0,1]),
        'scaled_pairing_not_naive_euclidean': (2*line).T*(s.Rational(1,4)*I)*(2*line) == P,
    }
    if not all(controls.values()): raise ValueError(controls)
    return out, controls


def run_lean(project):
    for name in ['lean-toolchain','lake-manifest.json']:
        if (project/name).read_bytes() != (ROOT/name).read_bytes():
            raise ValueError('Cached project differs: '+name)
    source=(ROOT/LEAN).read_text()
    if re.search(r'\b(sorry|admit|axiom)\b', source):
        raise ValueError('Unproved declaration token in pilot')
    cmd=['lake','env','lean','-j1',str(ROOT/LEAN)]
    run=subprocess.run(cmd,cwd=project,capture_output=True,text=True,timeout=300)
    output=run.stdout+run.stderr
    if run.returncode: raise ValueError(output)
    axioms={}
    for name in DECLARATIONS:
        pattern="'StateInterface\\."+name+r"' depends on axioms: \[([^]]*)\]"
        m=re.search(pattern,output,re.S)
        if m:
            deps=[v.strip() for v in m[1].split(',') if v.strip()]
        elif f"'StateInterface.{name}' does not depend on any axioms" in output:
            deps=[]
        else: raise ValueError('Missing axiom report: '+name+'\n'+output)
        if not set(deps) <= ALLOWED: raise ValueError((name,deps))
        axioms[name]=deps
    version=subprocess.check_output(['lake','env','lean','--version'],cwd=project,text=True).strip()
    return dict(status='compiled',declarations=axioms,version=version,parallelism=1)


def fingerprints():
    files=[LEAN,'tests/program-focus/state_interface_lean_pilot.py',
           'docs/packet-c-common-representation.md','lean-toolchain','lake-manifest.json']
    return {p:digest((ROOT/p).read_bytes()) for p in files}


def binding_matches(receipt, bindings, contract):
    return receipt.get('bindings') == bindings and receipt.get('contract_sha256') == digest(contract)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean-project',type=Path,default=ROOT)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write',type=Path);group.add_argument('--check',type=Path)
    args=parser.parse_args()
    rows, controls=fixtures()
    bindings=fingerprints()
    base=dict(bindings=bindings,contract_sha256=digest(CONTRACT))
    stale=deepcopy(bindings);stale[LEAN]='0'*64
    weakened=deepcopy(CONTRACT);weakened['faithful']='ker h subset ker r'
    controls.update(fresh_binding_accepted=binding_matches(base,bindings,CONTRACT),
                    stale_proof_rejected=not binding_matches(base,stale,CONTRACT),
                    weakened_statement_rejected=not binding_matches(base,bindings,weakened))
    if not all(controls.values()): raise ValueError(controls)
    # Replay always recompiles; a saved JSON assertion is not a Lean certificate.
    lean=run_lean(args.lean_project.resolve())
    if fingerprints() != bindings:
        raise ValueError('Inputs changed during verification; no receipt accepted')
    evidence=dict(schema='state-interface-pilot.v1',scope=CONTRACT['scope'],
                  contract=CONTRACT,**base,fixtures=rows,controls=controls,lean=lean,
                  fixture_count=len(rows),control_count=len(controls),
                  native_state_construction='UNDETERMINED',claim_effect='none')
    if args.check:
        old=json.loads(args.check.read_text())
        if old != evidence: raise ValueError('Stale or different receipt; replay outputs do not match')
    else:
        args.write.write_text(json.dumps(evidence,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',fixtures=len(rows),controls=len(controls),
                         lean_theorems=len(lean['declarations']),native='UNDETERMINED')))

if __name__=='__main__': main()
