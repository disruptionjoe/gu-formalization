"""Original views on the inherited C real-square projector. SPECULATIVE coefficients."""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert ok,name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI']
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 old=json.loads((ROOT/'lab/process/lc-merge-positive-certificates.json').read_text());cl=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text())
 for key,obj in [('positive',old),('closure',cl)]:ck(key+' dependencies unchanged',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in obj.get('dependencies',obj.get('sha256',{})).items()))
 P=unpack(old['projector']);C=unpack(cl['natural_C']);Z=unpack(cl['natural_readout']);Id={(j,j):I for j in range(6)}
 O={(j,j):I for j in range(3)};plus={(0,0):I,(1,1):I,(1,2):I};minus={(0,0):I,(1,1):I,(1,2):scale({(0,0):I},-1)[0,0]}
 ck('original triple authenticated',comp(O,Z)==n['O'])
 ck('original plus authenticated',comp(plus,Z)==n['qplus'])
 ck('original minus authenticated',comp(minus,Z)==n['qminus'])
 ck('inherited projector identity',comp(P,P)==P)
 ck('inherited C square',comp(comp(C,C),P)==scale(P,F(1,8)))
 ck('inherited C commutes',comp(C,P)==comp(P,C))
 OP=comp(O,P);pp=comp(plus,P);pm=comp(minus,P)
 ck('original triple detects obstruction',bool(OP));ck('plus view detects obstruction',bool(pp));ck('minus view detects obstruction',bool(pm))
 # Both original views retain F, hence a nonzero F row is sufficient if present.
 fp=comp({(0,0):I},P);ck('shared F detects obstruction',bool(fp))
 i,j=min(fp);v=fp[i,j];sq=n['qm'](v,v)
 ck('response square is one-half identity',sq==n['qs'](I,F(1,2)))
 ck('response has exact two-sided inverse',n['qm'](v,n['qs'](v,2))==I and n['qm'](n['qs'](v,2),v)==I)
 witness={'column':j,'F_response':[[m,str(c)]for m,c in sorted(v.items())],'response_square':[[m,str(c)]for m,c in sorted(sq.items())]}
 # Full quotient right inverse from inherited E1920 map is reused, not invented.
 ck('projected witness stays in projector image',comp(P,comp(P,{(j,0):I}))==comp(P,{(j,0):I}))
 ck('zero-projector negative control',not comp(O,{}));ck('omitting original rows loses test',comp({},P)=={})
 deps=['lab/process/lc-merge-positive-certificates.json','lab/process/lc-connection-merge-certificates.json','tests/program-focus/joint_view_cover_probe.py','lab/process/lc-merge-visibility-preregistration-2026-12-20.json']
 return dict(outcome='ESTABLISHED',scope='Original readouts see C real-square subspace; only invisible conserved quotient escape excluded.',check_count=len(checks),checks=checks,OP=pack(OP),plusP=pack(pp),minusP=pack(pm),FP=pack(fp),witness=witness,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 d=run();p=ROOT/'lab/process/lc-merge-visibility-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(d,indent=2)+'\n')
 if '--verify'in sys.argv:assert d==json.loads(p.read_text())
 print(json.dumps({k:d[k]for k in ['outcome','check_count','witness']}))
