#!/usr/bin/env python3
"""John source transport and actual off-range quadratic forcing, exact controls."""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,add,scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-range-completion-certificates.json'

def build():
    checks=[]
    def ck(n,v): assert v,n;checks.append(n)
    X,Y,r,h,a,b,u,v=s.symbols('X Y r h a b u v',real=True)
    transform=s.Matrix([X+h,Y-h*r,r])
    ck('source time transport Jacobian one',transform.jacobian([X,Y,r]).det()==1)
    ck('John base-time transport intertwiner',(s.Matrix([u+h+a*r,v+(b-h)*r,r])-transform.subs({X:u+a*r,Y:v+b*r},simultaneous=True)).applyfunc(s.expand)==s.zeros(3,1))
    xi,eta=s.symbols('xi eta',real=True)
    tau=xi-eta*r;kx=xi+eta*r;ks=eta-xi*r;ky=eta+xi*r
    ck('John real spectral cone',s.expand(-tau*tau+kx*kx+ks*ks-ky*ky)==0)
    ck('regular packet chart determinant',s.expand(s.Matrix([kx,ks,ky]).jacobian([xi,eta,r]).det()-2*tau)==0)
    params=[{xi:1,eta:0,r:0},{xi:0,eta:1,r:-1}]
    desired=[(1,1,0,0),(1,-1,1,1)]
    for j,p in enumerate(params): ck('source packet chart '+str(j),tuple(z.subs(p) for z in [tau,kx,ks,ky])==desired[j])
    e=engine(D);seed={(1<<6,1<<7):s.Integer(1),(1<<7,1<<6):s.Integer(-1)}
    def P(z,T): return e.Phi(e.wedge({(1<<i,0):value for i,value in z.items()},T))
    freqs=[{0:1,1:1,4:6},{0:1,1:-1,2:1,10:1,4:6}];Ts=[]
    for j,f in enumerate(freqs):
        ck('active John null '+str(j),sum(D[i]*z*z for i,z in f.items() if i!=4)==0)
        T=add(scale(12,seed),scale(-1,P({i:s.I*z for i,z in f.items()},seed)))
        ck('full native linear solution '+str(j),not add(scale(12,T),P({i:s.I*z for i,z in f.items()},T)))
        ck('real stable CW interior '+str(j),sum(D[i]*z*z for i,z in f.items() if i!=0)-36==1)
        Ts.append(T)
    N=e.Phi(add(e.wedge(Ts[0],Ts[1]),e.wedge(Ts[1],Ts[0])))
    total={i:freqs[0].get(i,0)+freqs[1].get(i,0) for i in set(freqs[0])|set(freqs[1])}
    qa=sum(D[i]*z*z for i,z in total.items() if i in [0,1,2,10])
    ck('quadratic forcing exact receiver',N.get((1,1))==2240)
    ck('quadratic forcing off John range',qa==-4 and N and scale(-qa,N)!=N)
    ck('spectator mixed sum separated from conjugates',total[4]==12)
    ck('cross-sum separate from both self-sums',all(any(total.get(i,0)!=2*f.get(i,0) for i in total) for f in freqs))
    deps=['tests/program-focus/k2_john_range_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'native_cross_force_rows':len(N),
            'native_cross_force_component_1_1':str(N[(1,1)]),'active_sum_symbol':str(qa),
            'claim_ceiling':'Exact plane-wave native obstruction plus source-chart controls; Schwartz packet extension and distribution completion require written proof. No CW-to-physical-observer map.',
            'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert d==json.loads(OUT.read_text())
    print(json.dumps({'status':d['status'],'checks':d['checks']}))
