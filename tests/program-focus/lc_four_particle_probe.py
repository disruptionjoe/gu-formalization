"""Exact M=1 Wick-channel controls for the existing strict-cone scalar toy."""
import sys,json,hashlib,itertools,math
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,b):
 assert b,n
 checks.append(n)
def matrix_element(bra,ket,creators=None):
 # Ordered expansion q^4/4, normal ordered. Momentum labels +-1;
 # creation contributes -n, annihilation +n. Each field factor 1/sqrt(2).
 out=0
 for c in range(5):
  if creators is not None and c!=creators:continue
  for ns in itertools.product([0,1],repeat=4):
   moment=lambda j:1 if j==0 else -1
   if -sum(moment(n)for n in ns[:c])+sum(moment(n)for n in ns[c:])!=0:continue
   occ=list(ket);amp=s.Integer(1)
   for j in reversed(ns[c:]):
    if occ[j]==0:amp=0;break
    amp*=s.sqrt(occ[j]);occ[j]-=1
   if amp:
    for j in reversed(ns[:c]):amp*=s.sqrt(occ[j]+1);occ[j]+=1
   if tuple(occ)==bra:out+=s.binomial(4,c)*amp/16
 return s.simplify(out)
def run():
 states=[(j,j)for j in range(5)]
 V=s.Matrix([[matrix_element(a,b)for b in states]for a in states])
 ck('Hermitian finite matrix',V==V.T)
 ck('vacuum column g=3/4',V[2,0]==s.Rational(3,4))
 ck('four-sector diagonal=15/2',V[2,2]==s.Rational(15,2))
 ck('four-to-six omitted=9',V[3,2]==9)
 ck('four-to-two omitted=3',V[1,2]==3)
 ck('four diagonal only two creation',all(matrix_element((2,2),(2,2),c)==(s.Rational(15,2)if c==2 else 0)for c in range(5)))
 # Independent diagonal number formula for two admitted modes.
 for j in range(5):ck('independent number formula '+str(j),V[j,j]==s.Rational(3,8)*(2*j*(j-1)+4*j*j))
 ck('positive number preserving diagonal',all(V[j,j]>=0 for j in range(5)))
 ck('full Wick not positive from positive diagonal',s.det(V.extract([0,2],[0,2]))<0)
 c=s.symbols('c',real=True);g=s.Rational(3,4);D=s.Rational(23,2)
 H=s.Matrix([[c,g],[g,D]]);R=(H-s.I*s.eye(2)).inv();sig=g*g/(D-s.I)
 ck('restored Schur',s.simplify(R[0,0]-1/(c-s.I-sig))==0)
 ck('restored weight',g*g/(D*D+1)==s.Rational(9,2132))
 ck('old weight',g*g/(4*4+1)==s.Rational(9,272))
 ck('omitted block changes weight',s.Rational(9,2132)<s.Rational(9,272))
 ck('imaginary self energy',s.simplify(s.im(sig)-s.Rational(9,2132))==0)
 # P4 :q^4: P4 retains precisely binomial(4,2)/4 times q+^2 q-^2.
 ck('positive factorization coefficient',s.binomial(4,2)/4==s.Rational(3,2))
 out=dict(outcome='ESTABLISHED',scope='Finite-cutoff number-preserving form and exact M1 compression only; infinite-cutoff interacting limit UNDETERMINED.',checks=checks,check_count=len(checks),M1_zero_momentum_states=[list(v)for v in states],V=[[str(x)for x in row]for row in V.tolist()],four_particle_block='P4 V P4=(3/2) integral (q_minus^2)^dagger q_minus^2 on H4',restored_weight='9/2132',old_exchange_weight='9/272',omitted_4_to_6='9',omitted_4_to_2='3',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
 return out
if __name__=='__main__':
 x=run();p=ROOT/'lab/process/lc-four-particle-certificates.json'
 if '--write' in sys.argv:p.write_text(json.dumps(x,indent=2)+'\n')
 if '--verify' in sys.argv:assert json.loads(p.read_text())==x
 print(x['outcome'],x['check_count'],'checks',x['V'])
