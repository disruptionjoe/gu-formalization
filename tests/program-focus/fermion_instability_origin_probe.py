#!/usr/bin/env python3
"""Exact completed-member principal symbol and certified lower-term growth.

The source displayed southeast-zero symbol is a different object. Numerical
Schur vectors initialize an interval/error-bounded graph certificate only.
"""
from pathlib import Path
from fractions import Fraction as R
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
import numpy as np
import mpmath as mp
import dirac_dressed_quotient_probe as o
import dirac_threshold_memory_probe as b
from cw_driven_fermion_probe import baseline_graph
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
ROOT=Path(__file__).resolve().parents[2]

def run():
    mp.mp.dps=80;mp.iv.dps=80
    checks=[]
    def ck(name,v):
        assert v,name
        checks.append(name)
    n,red,F,O,ops=o.native(ROOT)
    comp,add,scale=n['qcomp'],n['qoadd'],n['qos']
    Id={(a,a):n['qI'] for a in range(15)}
    I8={(a,a):n['qI'] for a in range(8)}
    ck('actual temporal inverse',n['qinv'](n['qraw'](0))==Id)
    N={a:n['qinv'](n['qraw'](a)) for a in range(1,14)}
    for a in N:
        ck('full principal square '+str(a),comp(N[a],N[a])==scale(Id,R(1,n['signs'][a])))
        for c in range(a+1,14):
            ck('full principal anticommutator '+str((a,c)),not add(comp(N[a],N[c]),comp(N[c],N[a])))
    ck('record tangential square',comp(red['N1'],red['N1'])==I8)
    ck('lower and principal fail to commute',bool(add(comp(red['L'],red['N1']),scale(comp(red['N1'],red['L']),-1))))
    ck('lower term invisible to F',not comp(F,red['L']))
    ck('tangential principal descends to Dirac F',comp(F,red['N1'])==comp({(0,0):n['qm'](n['qg'][0],n['qg'][1])},F))
    # Cone controls: zero-normal tangential axis is allowed by the free scalar cone.
    xi={1:R(1)};Q=sum(x*x/R(n['signs'][a]) for a,x in xi.items())
    ck('tangential k1 strictly positive scalar cone',Q==1)
    ck('negative normal direction has negative scalar cone',R(1,n['signs'][10])==-R(1,2))
    # Nonzero null symbol: eta1=1, eta13=2. This is a Jordan boundary, not bounded oscillation.
    null=add(N[1],scale(N[13],2))
    ck('nonzero nilpotent at cone boundary',bool(null) and not comp(null,null))
    # Exact small controls calibrate principal-vs-lower distinction and joint image criterion.
    sig=s.diag(1,-1);rot=s.Matrix([[0,1],[1,0]])
    ck('ordinary Dirac principal control',(-s.I*sig)**2==-s.eye(2))
    ck('unstable lower-only control',s.diag(1,-1).charpoly().as_expr()==s.Symbol('lambda')**2-1)
    # Injective J does not restrict u when the connection can realize every forcing.
    BB=s.eye(2);JJ=s.eye(2);KK=s.zeros(2);DD=s.zeros(2)
    ck('nonzero injective current need not restrict tangent',BB*JJ==JJ and DD+KK*JJ==s.zeros(2))
    # First boson equation is soluble for all u, but second equation rejects every nonzero u.
    KK=s.eye(2)
    ck('bosonic image membership insufficient for joint admission',BB==s.eye(2) and (DD+KK*JJ).det()==1)
    # Deterministic rational norm bounds use submultiplicativity of Clifford generators.
    # Concrete gamma_j operator2 norm=sqrt(abs(dj)); each block norm bounded by blade norms.
    def block_bound(op,slots):
        rows=[s.Integer(0)]*slots
        for(a,c),cl in op.items():
            rows[a]+=sum(abs(s.Rational(v.numerator,v.denominator))*s.sqrt(s.prod(abs(n['signs'][j]) for j in range(14) if mask>>j&1)) for mask,v in cl.items())
        return rows
    # Sum of all nonnegative row bounds is a conservative bound in max-block Hilbert norm.
    nbound=sum(block_bound(red['N1'],8));lbound=sum(block_bound(red['L'],8))
    # Round each radical upwards exactly by sqrt(m)<=m for integer m>=1.
    def rational_bound(op):
        return sum(abs(v)*s.prod(abs(n['signs'][j]) for j in range(14)if mask>>j&1) for cl in op.values() for mask,v in cl.items())
    nr=R(rational_bound(red['N1']));lr=R(rational_bound(red['L']));K=1+nr;rate=K*lr
    ck('positive uniform-in-k finite coefficient bound',nr>0 and lr>0)
    # Fresh directed-interval entry reconstruction. Exact support defines independent blocks.
    en=o.exact_entries(red['L'],n['signs']);A,ae=b.dense(en,1024,1024)
    nc,labels=connected_components(csr_matrix(A),directed=False)
    ck('lower support has two512 blocks',nc==2 and list(np.bincount(labels))==[512,512])
    ck('lower blocks exactly invariant',all(labels[i]==labels[j] for i,j in en))
    graphs=[]
    center=complex(1.235710262883134,.084821381074517)
    for ib in range(2):
        ids=np.flatnonzero(labels==ib)
        _,err,g=baseline_graph(A[np.ix_(ids,ids)],ae,center)
        ck('certified lower-only growing cluster block'+str(ib),R(g['center'][0])-R(g['generator_disk_radius'])>R(12353,10000))
        graphs.append(g)
        print('PASS lower-only graph',ib,'radius',g['generator_disk_radius'],flush=True)
    deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/dirac_threshold_memory_probe.py','tests/program-focus/cw_driven_fermion_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'source_revision':'cc23731b21d61b8104f7a536c4e02b84324e918d','principal_squares':{str(a):str(R(1,n['signs'][a])) for a in N},'lower_only_graphs':graphs,'uniform_tangential_bound':{'norm':'max of8standard128-spinor Hilbert norms; auxiliary only','N_bound':str(nr),'L_bound':str(lr),'K':str(K),'exponent_bound':str(rate),'formula':'norm(exp(t*(L-i*k*N1)))<=K*exp(K*L_bound*t), t>=0, all real k','ceiling':'Conservative coefficient bound, not a physical growth rate or normal-momentum bound.'},'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['Completed wedge/SE member, not the printed source southeast-zero symbol.','Lower-only growing clusters are not claimed to continue to the previously certified k=1 clusters.','Principal scalar cone is not the full bosonic19-cluster domain or a joint physical-state rule.','No condensate, common coupled background, physical normalization or K77 transfer supplied.']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path);args=p.parse_args();out=run();txt=json.dumps(out,indent=2)+'\n'
    if args.output:args.output.write_text(txt)
    else:print(txt)
