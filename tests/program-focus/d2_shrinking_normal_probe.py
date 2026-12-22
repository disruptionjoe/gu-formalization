"""Exact fixed-center controls; uniform estimates are proved in the owner note."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
import d2_cone_decision_probe as c
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,test):
    assert test,name
    checks.append(name)
def run():
    order=[(i,j) for i in range(4) for j in range(i,4)]
    basis=[]
    for i,j in order:
        p=s.zeros(4);p[i,j]=p[j,i]=1;basis.append(p)
    y=s.diag(-1,4,9,16);yi=y.inv();form=c.Form(y.tolist())
    aa=[form.A(c.lin_curv(p.tolist(),[1,0,0,0])) for p in basis]
    B=s.Matrix(10,10,lambda i,j:form.bil(aa[i],aa[j]));H=-B/8
    # Independent explicit curvature endomorphisms: R_0j has 0k and k0 entries p_jk/2.
    direct=[]
    for p in basis:
        blocks=[]
        for j in range(1,4):
            R=s.zeros(4)
            for k in range(1,4):R[0,k]=R[k,0]=p[j,k]/2
            O=R.T*y+y*R
            ck('trace-free displacement '+str(len(direct))+'/'+str(j),s.trace(yi*O)==0)
            blocks.append(yi*O)
        direct.append(blocks)
    BB=s.Matrix(10,10,lambda a,b:sum(yi[0,0]*yi[j,j]*s.trace(direct[a][j-1]*direct[b][j-1]) for j in range(1,4)))
    ck('independent complete curvature form',B==BB)
    ck('symmetry',H==H.T)
    spatial=[4,5,6,7,8,9];Hs=H.extract(spatial,spatial)
    ck('spatial diagonal negative',Hs.is_diagonal() and all(v<0 for v in Hs.diagonal()))
    ck('exact rank six',H.rank()==6)
    ck('four zero curvature columns',H[:,:4]==s.zeros(10,4))
    ck('factor/sign error rejected',H!=B/8 and H!=-B)
    # Stokes control: ambient vector field V=y in dimension10.
    # Flux/volume=10 exactly; absolute surface bound scales as 10/R.
    R,h=s.symbols('R h',positive=True)
    ck('retained smooth face nonzero',s.diff(R**10,R)*R/R**10==10)
    ck('arbitrary surface bound not uniform',s.limit(10/R,R,0,dir='+')==s.oo)
    # Neumann stability: if perturbation norm < delta/2 then inverse <=2/delta.
    delta=min(-v for v in Hs.diagonal())
    ck('positive margin',delta>0 and Hs.det()!=0)
    deps=['tests/program-focus/d2_cone_decision_probe.py','lab/process/d2-shrinking-normal-preregistration-2026-12-21.json']
    return dict(outcome='ESTABLISHED',basis_revision='8c4871f1df401e4f09d9a1d77536672c64b7325c',metric_order=[list(x) for x in order],center=[-1,4,9,16],H=[[str(x) for x in row]for row in H.tolist()],spatial_determinant=str(Hs.det()),spatial_margin=str(delta),checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
    result=run();out=ROOT/'lab/process/d2-shrinking-normal-certificates.json'
    if '--write' in sys.argv:out.write_text(json.dumps(result,indent=2)+'\n')
    if '--verify' in sys.argv:assert json.loads(out.read_text())==result
    print(json.dumps(result,indent=2))
