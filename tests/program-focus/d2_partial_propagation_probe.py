import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as s
import json,hashlib,argparse
r=Path(__file__).resolve().parents[2];checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
for n in range(1,10):
 co={j+1:s.I**(-n)*(-1)**(n-j)*s.binomial(n,j)for j in range(n+1)}
 jets=[s.simplify(s.re(sum(c*(s.I*j)**ell for j,c in co.items())))for ell in range(n+1)]
 ck('jets through '+str(n),jets==[0]*n+[s.factorial(n)])
 ck('nonzero frequencies '+str(n),0 not in co and set(co)==set(range(1,n+2)))
 full=dict(co)
 for j,c in co.items():full[j]=c/2;full[-j]=s.conjugate(c)/2
 ck('real conjugate completion '+str(n),all(full[-j]==s.conjugate(full[j])for j in co))
native_owner=(r/'explorations/conditional-build/d2-temporal-response-2026-12-21.md').read_text()
ck('native row order authenticated','Rows are spatial11,12,13,22,23,33, then temporal00,01,02,03.' in native_owner)
perm=[6,7,8,9,0,1,2,3,4,5];P=s.eye(10)[perm,:]
C=s.eye(10)[:4,:];S=s.eye(10)[4:,:];inject=C.T
ck('complementary rows',C.T*C+S.T*S==s.eye(10))
ck('all-time spatial zero',S*inject==s.zeros(6,4))
ck('remaining output exact',C*inject==s.eye(4))
# Generic non-diagonal response and independently nontrivial normalization.
Q=s.eye(10)
for i in range(9):Q[i,i+1]=i+2
h=s.Rational(1,7);vol=s.Rational(5,11);bare=vol*Q/h
lift=h*(vol*Q).inv()*inject
ck('both normalizations',bare*lift==inject)
native_bare=vol*Q/h;permuted_lift=h*(vol*P*Q).inv()*inject
ck('native permutation right inverse',P*native_bare*permuted_lift==inject)
ck('native six rows identically zero',(native_bare*permuted_lift)[:6,:]==s.zeros(6,4))
ck('missing permutation caught',(native_bare*lift)[:6,:]!=s.zeros(6,4))
ck('missing h caught',bare*(vol*Q).inv()*inject!=inject)
ck('missing volume caught',bare*h*Q.inv()*inject!=inject)
ck('metric smallness scaling',bare*(3*lift)==3*inject)
# Distinguish B462's connection-only premise from the new exact S=0 premise.
ck('spatial contamination detected',S*(inject*s.ones(4,1)+s.eye(10)[:,4])!=s.zeros(6,1))
ck('zero target gives zero response',bare*lift*s.zeros(4,1)==s.zeros(10,1))
files=['explorations/conditional-build/d2-temporal-response-2026-12-21.md','lab/process/d2-partial-propagation-preregistration-2026-12-21.json','explorations/conditional-build/d2-common-harmonics-2026-12-21.md','explorations/conditional-build/d2-metric-initial-jets-2026-12-21.md']
report=dict(id='d2-partial-propagation-2026-12-21',checks_passed=len(checks),checks=checks,row_order=['00','01','02','03','11','12','13','22','23','33'],scope='Finite exact algebra controls; actual native domain and all-m theorem are inherited-map plus written argument, not numerical parameter certification.',owner_hashes={p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');a.add_argument('--verify',action='store_true');arg=a.parse_args();assert arg.write or arg.verify
out=r/'lab/process/d2-partial-propagation-certificates.json'
if arg.write:out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
if arg.verify:assert json.loads(out.read_text())==report
print('PASS',len(checks),'exact controls')
