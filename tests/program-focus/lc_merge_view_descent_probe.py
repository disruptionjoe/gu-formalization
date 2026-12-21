"""Finite original-view observability controls; no new norm or generator search."""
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
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
 tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 native=ns['checks'](ROOT);comp,add,scale=native['qcomp'],native['qoadd'],native['qos'];I=native['qI']
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 own=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());N=unpack(own['natural_N']);C=unpack(own['natural_C']);Z=unpack(own['natural_readout']);Id={(i,i):I for i in range(6)}
 ck('inherited dependency hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in own['sha256'].items()))
 ck('native N intertwiner',comp(N,Z)==comp(Z,native['qinv'](native['qraw'](6))))
 ck('native C intertwiner',comp(C,Z)==comp(Z,native['C45']))
 row=lambda j:{(0,j):I}
 O={(i,i):I for i in range(3)};f=row(0)
 fn=comp(f,N);fnc=comp(fn,C);fncn=comp(fnc,N)
 ck('FN is coordinate c',fn==row(3));ck('FNC is coordinate d',fnc==row(4));ck('FNCN is coordinate e',fncn==row(5))
 stack=dict(O)
 for index,A in enumerate([fn,fnc,fncn],3):
  for (_,j),v in A.items():stack[index,j]=v
 ck('observable stack is identity',stack==Id)
 qp={(0,0):I,(1,1):I,(1,2):I};qm={(0,0):I,(1,1):I,(1,2):native['qs'](I,-1)}
 qstack=dict(qp)
 for (i,j),v in qm.items():qstack[i+2,j]=v
 decode={(0,0):I,(1,1):native['qs'](I,F(1,2)),(1,3):native['qs'](I,F(1,2)),(2,1):native['qs'](I,F(1,2)),(2,3):native['qs'](I,F(-1,2))}
 ck('both original views reconstruct O',comp(decode,qstack)==O)
 # Recheck the decisive inherited left inverse, without reissuing its theorem.
 old=json.loads((ROOT/'lab/process/lc-merge-restriction-certificates.json').read_text());H=add(comp(C,C),scale(Id,F(1,8)));direct=dict(H)
 for(i,j),v in comp(H,N).items():direct[i+6,j]=v
 ck('inherited H HN matrix authenticated',direct==unpack(old['direct_constraints']))
 ck('owned no-positive-restriction left inverse',comp(unpack(old['direct_left_inverse']),direct)==Id)
 # Finite witnesses for why instantaneous invisibility alone is insufficient.
 for j,word in [(3,fn),(4,fnc),(5,fncn)]:
  inj={(j,0):I};ck('hidden coordinate '+str(j)+' initially invisible',not comp(O,inj));ck('hidden coordinate '+str(j)+' later visible',comp(word,inj)=={(0,0):I})
 # Removing the final ordered word leaves the sixth coordinate unobserved.
 short={key:v for key,v in stack.items()if key[0]<5};ck('omitted last word detector',not comp(short,{(5,0):I}))
 # Restricted radicals must be invariant under both terms; the proof never
 # substitutes the non-algebra-valued old left inverse into a quotient.
 deps=['lab/process/lc-connection-merge-certificates.json','lab/process/lc-merge-restriction-certificates.json','lab/process/lc-merge-map-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','lab/process/lc-merge-view-descent-preregistration-2026-12-21.json']
 assert len(checks)<=40
 return dict(id='lc-merge-view-descent-2026-12-21',outcome='ESTABLISHED',scoped_verdict='RULED OUT nonzero common-static positive invariant subquotient retaining both original views',checks=checks,check_count=len(checks),observable_words=['O','FN','FNC','FNCN'],observable_stack=pack(stack),view_decoder=pack(decode),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Fixed frozen six-S128 pair; exact observability controls plus inherited restriction theorem. Not native physical-domain or original bet exclusion.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/lc-merge-view-descent-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'exact controls')
