#!/usr/bin/env python3
"""Bounded stationary event test. Scouts never certify; exact replay does."""
import stationary_continuation_probe as base
from stationary_continuation_probe import Q,Mat,vec,vals,norm
from pathlib import Path
from fractions import Fraction
import json,time,sys,argparse
ROOT=base.ROOT;OUT=ROOT/'lab/process/stationary-event-certificates.json';PREV=ROOT/'lab/process/stationary-continuation-certificates.json'
sys.set_int_max_str_digits(0)

def rounded(q,digits=40):
    unit=10**digits
    return Q((q*unit).floor(),unit)

def eval_native(s,y,h):
    n,sc,S,K,N,qn,fac=s
    P=vals(S+K*vec(y));B=Mat(K)
    for k,i,j,c in N:
        P[k]+=(1 if i==j else 2)*c*y[i]*y[j];B[k,i]+=2*c*y[j]
        if i!=j:B[k,j]+=2*c*y[i]
    I=Mat([[int(i==j) for j in range(n)] for i in range(n)])
    return vec(y)+h*vec(P),I+h*B,vec(P),B

def refine(s,y,h,digits=40):
    history=[]
    for k in range(8):
        F,J,_,_=eval_native(s,y,h);delta=J.solve(F);size=norm(delta);history.append(str(size));y=[rounded(a-b,digits) for a,b in zip(y,vals(delta))]
        if size<Q(1,10**(digits-8)):break
    return y,history

def aug(s,z,pivot):
    n=s[0];y=z[:n];h=z[n];v=z[n+1:];F,J,P,B=eval_native(s,y,h);nn=2*n+1;A=Mat(nn,nn);out=vals(F)+vals(J*vec(v))+[v[pivot]-1]
    for i in range(n):
        A[i,n]=P[i,0];A[n+i,n]=(B*vec(v))[i,0]
        for j in range(n):A[i,j]=J[i,j];A[n+i,n+1+j]=J[i,j]
    for k,i,j,c in s[4]:
        A[n+k,i]+=2*h*c*v[j]
        if i!=j:A[n+k,j]+=2*h*c*v[i]
    A[2*n,n+1+pivot]=1
    return vec(out),A

def refine_aug(s,z,pivot,digits=40):
    history=[]
    for k in range(8):
        F,A=aug(s,z,pivot);delta=A.solve(F);size=norm(delta);history.append(str(size));z=[rounded(a-b,digits) for a,b in zip(z,vals(delta))]
        print(json.dumps({'aug_exact_iteration':k,'correction':float(size)}),flush=True)
        if size<Q(1,10**(digits-8)):break
    return z,history

def aug_certificate(s,z,pivot):
    F,A=aug(s,z,pivot);R=A.inv();e=norm(R*F);r=2*e if e else Q(1,10**30);n=s[0];Y=max(map(abs,z[:n]))+r;H=abs(z[n])+r;V=max(map(abs,z[n+1:]))+r;K=s[3];qn=s[5]
    rows=[2*H*qn[i]+2*sum(abs(K[i,j]) for j in range(n))+4*Y*qn[i] for i in range(n)]
    rows += [4*H*qn[i]+4*V*qn[i]+2*sum(abs(K[i,j]) for j in range(n))+4*Y*qn[i] for i in range(n)]+[Q(0)]
    c=max(sum(abs(R[i,k])*rows[k] for k in range(2*n+1)) for i in range(2*n+1));lip=c*r;image=e+c*r*r/2
    return {'accepted':bool(lip<1 and image<=r),'e':str(e),'radius':str(r),'hessian_preconditioned_bound':str(c),'lipschitz':str(lip),'image_bound':str(image),'h_lower':str(z[n]-r),'h_upper':str(z[n]+r),'display':{'e':float(e),'radius':float(r),'lip':float(lip),'h':float(z[n])}}

def numpy_system(s):
    import numpy as np
    n=s[0];S=np.array([float(x) for x in vals(s[2])]);K=np.array([[float(s[3][i,j]) for j in range(n)] for i in range(n)]);N=np.zeros((n,n,n))
    for k,i,j,c in s[4]:N[k,i,j]=N[k,j,i]=float(c)
    return np,S,K,N

def scout_aug(s,y,h):
    np,S,K,N=numpy_system(s);n=s[0];y=np.array([float(x) for x in y]);h=float(h);J=np.eye(n)+h*(K+2*np.einsum('ijk,k->ij',N,y));u,sv,vh=np.linalg.svd(J);v=vh[-1];pivot=int(np.argmax(np.abs(v)));v=v/v[pivot];z=np.concatenate((y,[h],v));hist=[]
    for it in range(50):
        y=z[:n];h=z[n];v=z[n+1:];P=S+K@y+np.einsum('ijk,j,k->i',N,y,y);B=K+2*np.einsum('ijk,k->ij',N,y);J=np.eye(n)+h*B
        F=np.concatenate((y+h*P,J@v,[v[pivot]-1]));A=np.zeros((2*n+1,2*n+1));A[:n,:n]=J;A[:n,n]=P;A[n:2*n,:n]=2*h*np.einsum('ijk,k->ij',N,v);A[n:2*n,n]=B@v;A[n:2*n,n+1:]=J;A[-1,n+1+pivot]=1
        try:delta=np.linalg.solve(A,F)
        except np.linalg.LinAlgError:break
        z-=delta;hist.append({'h':float(z[n]),'correction':float(np.max(np.abs(delta)))})
        if not np.all(np.isfinite(z)):break
        if np.max(np.abs(delta))<1e-12:break
    return [Q(str(Fraction(format(x,'.20f')))) for x in z],pivot,{'initial_singular_values':list(map(float,sv[-4:])),'history':hist,'scout_only':True}

def point_bridge(s,old,new,h):
    cert=base.tube(s,h,h,new,new);r=Q(cert['radius']);oldr=Q(old['certificate']['radius']);dist=max(abs(a-Q(b)) for a,b in zip(new,old['x1']));inside=dist+r<=oldr
    return {'point_certificate':cert,'center_distance':str(dist),'old_radius':str(oldr),'contained':bool(inside and cert['accepted'])}

def controls():
    # Fold F=x+h*(1+x^2) at x=-1,h=1/2,v=1. Augmented derivative invertible.
    s=(1,[Q(1)],vec([Q(1)]),Mat([[0]]),[(0,0,0,Q(1))],[Q(1)],[]);z=[-Q(1),Q(1,2),Q(1)];F,A=aug(s,z,0);assert not norm(F) and A.det()!=0;assert aug_certificate(s,z,0)['accepted']
    # Central exact differences include cubic mixed terms; derivative at center via symmetric
    # increments with Richardson cancellation eliminates the degree3 error exactly.
    z=[Q(-4,5),Q(2,5),Q(6,5)];F,A=aug(s,z,0);eps=Q(1,17)
    for j in range(3):
        def diff(e):
            zp=z.copy();zm=z.copy();zp[j]+=e;zm[j]-=e
            return (aug(s,zp,0)[0]-aug(s,zm,0)[0])/(2*e)
        deriv=(4*diff(eps/2)-diff(eps))/3
        assert all(deriv[i,0]==A[i,j] for i in range(3))
    return ['exact scalar fold','augmented derivative independent rational differences']

def generate():
    start=time.monotonic();s=base.system();prev=json.loads(PREV.read_text());old=prev['slabs'][-1];h=Q(prev['last_h']);x=list(map(Q,old['x1']));out={'basis_revision':'c73a8f02a0a76c7540851c1c5c5395f89fd82684','preregistration_commit':'dd4cc44f3','bank_sha256':base.sha(base.BANK),'constraints_sha256':base.sha(base.CONSTRAINTS),'previous_certificate_sha256':base.sha(PREV),'controls':controls()}
    x,hist=refine(s,x,h);bridge=point_bridge(s,old,x,h);out['start']={'h':str(h),'x':list(map(str,x)),'newton_history':hist,'bridge':bridge};assert bridge['contained'];print('refined endpoint and containment certified',flush=True)
    z,pivot,scout=scout_aug(s,x,h);out['event_scout']=scout;out['pivot']=pivot
    print(json.dumps({'pivot':pivot,'scout_h':float(z[59]),'sv':scout['initial_singular_values']}),flush=True)
    if h<=z[59]<=Q(3,20):
        z,hist=refine_aug(s,z,pivot);cert=aug_certificate(s,z,pivot);out['event']={'z':list(map(str,z)),'history':hist,'certificate':cert};print(json.dumps({'event':cert['display'],'accepted':cert['accepted']}),flush=True)
    else:out['event']={'status':'UNDETERMINED scout left declared h interval'}
    out['elapsed_seconds']=time.monotonic()-start;OUT.write_text(json.dumps(out,indent=2)+'\n')

def chart_refine(s,y,h,pivot,lam,digits=40):
    n=s[0];keep=[i for i in range(n) if i!=pivot];y=y.copy();y[pivot]=lam
    for it in range(8):
        F,J,P,B=eval_native(s,y,h);A=Mat([[J[i,j] for j in keep]+[P[i,0]] for i in range(n)]);delta=vals(A.solve(F))
        for j,d in zip(keep,delta[:-1]):y[j]=rounded(y[j]-d,digits)
        h=rounded(h-delta[-1],digits)
        if max(map(abs,delta))<Q(1,10**(digits-8)):break
    return y,h

def chart_tube(s,ya,ha,yb,hb,pivot):
    n,sc,S,K,N,qn,fac=s;keep=[i for i in range(n) if i!=pivot];m=[(a+b)/2 for a,b in zip(ya,yb)];d=[(b-a)/2 for a,b in zip(ya,yb)];hm=(ha+hb)/2;dh=(hb-ha)/2
    F,J,I=base.polynomial(n,S,K,N,m,d,hm,dh)
    P0=vals(S+K*vec(m));P1=vals(K*vec(d));P2=[Q(0)]*n
    for k,i,j,c in N:
        f=1 if i==j else 2;P0[k]+=f*c*m[i]*m[j];P1[k]+=f*c*(m[i]*d[j]+d[i]*m[j]);P2[k]+=f*c*d[i]*d[j]
    Ps=[P0,P1,P2];A=[Mat([[J[q][i,j] for j in keep]+[Ps[q][i]] for i in range(n)]) for q in range(3)];R=A[0].inv();RF=[R*f for f in F];RA=[I-R*A[0],-R*A[1],-R*A[2]]
    e=max(sum(abs(f[i,0]) for f in RF) for i in range(n));a=max(sum(sum(abs(z[i,j]) for z in RA) for j in range(n)) for i in range(n));r=2*e/(1-a) if a<1 and e else Q(1,10**30)
    Y=max(abs(m[i])+abs(d[i]) for i in range(n))+r;H=abs(hm)+abs(dh)+r
    rows=[2*H*qn[i]+2*sum(abs(K[i,j]) for j in range(n))+4*Y*qn[i] for i in range(n)];c=max(sum(abs(R[i,k])*rows[k] for k in range(n)) for i in range(n));image=e+a*r+c*r*r/2;lip=a+c*r
    return {'accepted':bool(a<1 and r>0 and image<=r and lip<1),'e':str(e),'a':str(a),'radius':str(r),'hessian_bound':str(c),'image_bound':str(image),'lipschitz':str(lip),'display':{'r':float(r),'a':float(a),'lip':float(lip)}}

def containment(s,chart,y,h,r,pivot):
    ya=list(map(Q,chart['ya']));yb=list(map(Q,chart['yb']));ha=Q(chart['ha']);hb=Q(chart['hb']);cr=Q(chart['certificate']['radius']);delta=yb[pivot]-ya[pivot]
    lo,hi=sorted([ya[pivot],yb[pivot]]);inside=lo<=y[pivot]-r and y[pivot]+r<=hi
    u=(y[pivot]-ya[pivot])/delta
    distances=[]
    for i in range(s[0]):
        if i!=pivot:distances.append(abs(y[i]-(ya[i]+u*(yb[i]-ya[i])))+r+abs((yb[i]-ya[i])/delta)*r)
    distances.append(abs(h-(ha+u*(hb-ha)))+r+abs((hb-ha)/delta)*r)
    bound=max(distances)
    return {'parameter_interval_in_chart':bool(inside),'complement_distance_bound':str(bound),'chart_radius':str(cr),'contained':bool(inside and bound<=cr)}

def curvature(s,chart,pivot):
    from flint import arb,arb_mat,ctx
    ctx.prec=256;n=s[0];keep=[i for i in range(n) if i!=pivot];ya=list(map(Q,chart['ya']));yb=list(map(Q,chart['yb']));ha=Q(chart['ha']);hb=Q(chart['hb']);r=Q(chart['certificate']['radius'])
    # Full interval enclosure of actual curve, not just endpoint predictors.
    y=[arb((a+b)/2)+arb(0,arb(abs(b-a)/2+(Q(0) if i==pivot else r))) for i,(a,b) in enumerate(zip(ya,yb))];h=arb((ha+hb)/2)+arb(0,arb(abs(hb-ha)/2+r))
    P=[arb(v) for v in vals(s[2])];B=[[arb(s[3][i,j]) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):P[i]+=arb(s[3][i,j])*y[j]
    for k,i,j,c in s[4]:
        c=arb(c);P[k]+=(1 if i==j else 2)*c*y[i]*y[j];B[k][i]+=2*c*y[j]
        if i!=j:B[k][j]+=2*c*y[i]
    J=[[arb(int(i==j))+h*B[i][j] for j in range(n)] for i in range(n)];A=arb_mat([[J[i][j] for j in keep]+[P[i]] for i in range(n)])
    try:inv=A.inv()
    except ZeroDivisionError:return {'status':'UNDETERMINED interval inverse'}
    prime=-inv*arb_mat([[J[i][pivot]] for i in range(n)]);yp=[arb(0)]*n;yp[pivot]=arb(1)
    for j,v in zip(keep,[prime[i,0] for i in range(n-1)]):yp[j]=v
    hp=prime[n-1,0];second=[2*hp*sum(B[i][j]*yp[j] for j in range(n)) for i in range(n)]
    for k,i,j,c in s[4]:second[k]+=2*h*(1 if i==j else 2)*arb(c)*yp[i]*yp[j]
    hpp=(-inv*arb_mat([[x] for x in second]))[n-1,0]
    sign='negative' if hpp<0 else ('positive' if hpp>0 else 'UNDETERMINED')
    return {'status':sign,'h_second_derivative_ball':str(hpp),'precision_bits':256,'method':'Arb inclusion inverse on complete actual-root chart box; outward-rounded interval arithmetic'}

def connect(s,out):
    started=time.monotonic();n=s[0];start=out['start'];x0=list(map(Q,start['x']));h0=Q(start['h']);event=out['event'];z=list(map(Q,event['z']));pivot=out['pivot'];ye=z[:n];he=z[n];target=(h0+he)/2;h=h0;x=x0.copy();step=Q(1,10000);slabs=[];fail=[]
    for it in range(1200):
        if h>=target or len(slabs)>=500 or step<Q(1,2**35) or time.monotonic()-started+out['elapsed_seconds']>=2000:break
        end=min(target,h+step);y,hist=refine(s,x,end);cert=base.tube(s,h,end,x,y)
        if cert['accepted']:slabs.append({'h0':str(h),'h1':str(end),'x1':list(map(str,y)),'certificate':cert});h=end;x=y;step=min(2*step,Q(1,1000))
        else:fail.append({'h0':str(h),'h1':str(end),'certificate':cert});step/=2
    out['connection_slabs']=slabs;out['connection_failures']=fail
    if h<target:out['connection_status']='UNDETERMINED fixed-h segment';return
    anchor=base.tube(s,h,h,x,x);assert anchor['accepted'];out['anchor']={'h':str(h),'x':list(map(str,x)),'certificate':anchor}
    # Existing chart coordinate fixed by the sole augmented null-vector normalization.
    # First endpoint is the prior center; the second is one quarter beyond the fold.
    la=x0[pivot];lb=ye[pivot]+(ye[pivot]-la)/4
    ya,ha=chart_refine(s,x0,h0,pivot,la);yb,hb=chart_refine(s,ye,he,pivot,lb)
    chart={'ya':list(map(str,ya)),'ha':str(ha),'yb':list(map(str,yb)),'hb':str(hb)};chart['certificate']=chart_tube(s,ya,ha,yb,hb,pivot);out['chart']=chart
    print(json.dumps({'chart':chart['certificate']['display'],'accepted':chart['certificate']['accepted']}),flush=True)
    if not chart['certificate']['accepted']:out['connection_status']='UNDETERMINED chart contraction';return
    out['anchor_in_chart']=containment(s,chart,x,h,Q(anchor['radius']),pivot);out['event_in_chart']=containment(s,chart,ye,he,Q(event['certificate']['radius']),pivot)
    out['connection_status']='ESTABLISHED' if out['anchor_in_chart']['contained'] and out['event_in_chart']['contained'] else 'UNDETERMINED chart bridge'
    out['chart_curvature']=curvature(s,chart,pivot)
    out['elapsed_seconds']+=time.monotonic()-started
    print(json.dumps({'connection':out['connection_status'],'anchor':out['anchor_in_chart']['contained'],'event':out['event_in_chart']['contained'],'curvature':out['chart_curvature']}),flush=True)

def chart_inside(child,parent,pivot):
    ya=list(map(Q,child['ya']));yb=list(map(Q,child['yb']));pa=list(map(Q,parent['ya']));pb=list(map(Q,parent['yb']));pha=Q(parent['ha']);phb=Q(parent['hb']);radius=Q(child['certificate']['radius']);pr=Q(parent['certificate']['radius']);span=pb[pivot]-pa[pivot]
    bound=Q(0)
    for y,h in [(ya,Q(child['ha'])),(yb,Q(child['hb']))]:
        u=(y[pivot]-pa[pivot])/span;assert 0<=u<=1
        bound=max(bound,abs(h-(pha+u*(phb-pha)))+radius)
        for i in range(len(y)):
            if i!=pivot:bound=max(bound,abs(y[i]-(pa[i]+u*(pb[i]-pa[i])))+radius)
    return {'distance_bound':str(bound),'parent_radius':str(pr),'contained':bool(bound<=pr)}

def subdivide_curvature(s,out):
    started=time.monotonic();parent=out['chart'];pivot=out['pivot'];pa=list(map(Q,parent['ya']));pb=list(map(Q,parent['yb']));pha=Q(parent['ha']);phb=Q(parent['hb']);trials=[]
    # Fixed refinement sequence on the one declared chart; not another branch/pivot.
    for count in (2,4,8,16):
        patches=[];nodes=[(pa,pha)];ok=True
        for k in range(1,count):
            u=Q(k,count);guess=[a+u*(b-a) for a,b in zip(pa,pb)];hg=pha+u*(phb-pha)
            y,h=chart_refine(s,guess,hg,pivot,guess[pivot]);nodes.append((y,h))
        nodes.append((pb,phb))
        for i in range(count):
            if time.monotonic()-started+out['elapsed_seconds']>=2000:ok=False;break
            ya,ha=nodes[i];yb,hb=nodes[i+1];c={'ya':list(map(str,ya)),'ha':str(ha),'yb':list(map(str,yb)),'hb':str(hb)};c['certificate']=chart_tube(s,ya,ha,yb,hb,pivot)
            c['parent_containment']=chart_inside(c,parent,pivot) if c['certificate']['accepted'] else {'contained':False}
            c['curvature']=curvature(s,c,pivot) if c['certificate']['accepted'] and c['parent_containment']['contained'] else {'status':'UNDETERMINED patch'}
            patches.append(c);ok=ok and c['curvature']['status']=='negative'
            print(json.dumps({'curvature_subdivision':count,'patch':i,'accepted':c['certificate']['accepted'],'contained':c['parent_containment']['contained'],'curvature':c['curvature']['status']}),flush=True)
        trials.append({'count':count,'patches':patches,'strictly_negative_all':ok and len(patches)==count})
        if ok and len(patches)==count:break
        if time.monotonic()-started+out['elapsed_seconds']>=2000:break
    out['curvature_subdivisions']=trials;out['first_stationary_fold']='ESTABLISHED' if trials[-1]['strictly_negative_all'] else 'UNDETERMINED curvature bound';out['elapsed_seconds']+=time.monotonic()-started

def derived_bounds(s,d):
    c=d['chart'];ya=list(map(Q,c['ya']));yb=list(map(Q,c['yb']));ha=Q(c['ha']);hb=Q(c['hb']);r=Q(c['certificate']['radius']);pivot=d['pivot'];m=[(a+b)/2 for a,b in zip(ya,yb)];delta=[(b-a)/2 for a,b in zip(ya,yb)];hm=(ha+hb)/2;dh=(hb-ha)/2
    H=max(abs(ha),abs(hb))+r
    assert H>=Q(d['anchor']['h']) and H>=Q(d['start']['h'])
    factors=[]
    for idx,co in s[6]:
        cm=sum(a*b for a,b in zip(co,m));cd=sum(a*b for a,b in zip(co,delta));C=sum(abs(a) for i,a in enumerate(co) if i!=pivot)
        center=1+hm*cm;err=abs(dh*cm+hm*cd)+abs(dh*cd)+(abs(hm)+abs(dh))*r*C+r*(abs(cm)+abs(cd))+r*r*C
        factors.append({'kernel_index':idx,'lower':str(center-err),'upper':str(center+err),'sign':'positive' if center-err>0 else 'UNDETERMINED'})
    return {'chart_parameter_magnitude_bound':str(H),'chart_constraint_factors':factors}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');parser.add_argument('--connect',action='store_true');parser.add_argument('--curvature',action='store_true');parser.add_argument('--bounds',action='store_true');a=parser.parse_args()
    if a.bounds:
        d=json.loads(OUT.read_text());d['derived_bounds']=derived_bounds(base.system(),d);OUT.write_text(json.dumps(d,indent=2)+'\n')
    elif a.curvature:
        d=json.loads(OUT.read_text());subdivide_curvature(base.system(),d);d['derived_bounds']=derived_bounds(base.system(),d);OUT.write_text(json.dumps(d,indent=2)+'\n')
    elif a.connect:
        d=json.loads(OUT.read_text());connect(base.system(),d);OUT.write_text(json.dumps(d,indent=2)+'\n')
    elif a.verify:
        controls();s=base.system();d=json.loads(OUT.read_text())
        assert d['bank_sha256']==base.sha(base.BANK)
        assert d['constraints_sha256']==base.sha(base.CONSTRAINTS)
        assert d['previous_certificate_sha256']==base.sha(PREV)
        old=json.loads(PREV.read_text())['slabs'][-1];t=d['start'];x=list(map(Q,t['x']));h=Q(t['h'])
        assert h==Q(json.loads(PREV.read_text())['last_h'])
        assert point_bridge(s,old,x,h)==t['bridge'] and t['bridge']['contained']
        e=d.get('event',{});assert 'z' in e
        z=list(map(Q,e['z']));ec=aug_certificate(s,z,d['pivot'])
        assert ec==e['certificate'] and ec['accepted']
        assert Q(t['h'])<=Q(ec['h_lower'])<=Q(ec['h_upper'])<=Q(3,20)
        assert e['certificate']['radius']!='0'
        for slab in d.get('connection_slabs',[]):
            assert Q(slab['h0'])==h;end=Q(slab['h1']);assert end>h;y=list(map(Q,slab['x1']))
            assert base.tube(s,h,end,x,y)==slab['certificate'] and slab['certificate']['accepted']
            h=end;x=y
        if d.get('connection_status')=='ESTABLISHED':
            anchor=d['anchor'];assert Q(anchor['h'])==h and list(map(Q,anchor['x']))==x
            ac=base.tube(s,h,h,x,x);assert ac==anchor['certificate'] and ac['accepted']
            chart=d['chart'];cc=chart_tube(s,list(map(Q,chart['ya'])),Q(chart['ha']),list(map(Q,chart['yb'])),Q(chart['hb']),d['pivot'])
            assert cc==chart['certificate'] and cc['accepted']
            anchor_bridge=containment(s,chart,x,h,Q(ac['radius']),d['pivot'])
            event_bridge=containment(s,chart,z[:59],z[59],Q(ec['radius']),d['pivot'])
            assert anchor_bridge==d['anchor_in_chart'] and anchor_bridge['contained']
            assert event_bridge==d['event_in_chart'] and event_bridge['contained']
            cv=curvature(s,chart,d['pivot']);assert cv==d['chart_curvature']
            assert h<Q(ec['h_lower'])
            # Forced corrupted radius fails the strict equality acceptance seam.
            wrong=dict(cc);wrong['radius']=str(Q(cc['radius'])+1);assert wrong!=chart_tube(s,list(map(Q,chart['ya'])),Q(chart['ha']),list(map(Q,chart['yb'])),Q(chart['hb']),d['pivot'])
        for trial in d.get('curvature_subdivisions',[]):
            patches=trial['patches'];assert len(patches)==trial['count']
            assert patches[0]['ya']==d['chart']['ya'] and patches[0]['ha']==d['chart']['ha']
            assert patches[-1]['yb']==d['chart']['yb'] and patches[-1]['hb']==d['chart']['hb']
            for k,c in enumerate(patches):
                if k:assert c['ya']==patches[k-1]['yb'] and c['ha']==patches[k-1]['hb']
                cc=chart_tube(s,list(map(Q,c['ya'])),Q(c['ha']),list(map(Q,c['yb'])),Q(c['hb']),d['pivot'])
                assert cc==c['certificate'] and cc['accepted']
                assert chart_inside(c,d['chart'],d['pivot'])==c['parent_containment'] and c['parent_containment']['contained']
                assert curvature(s,c,d['pivot'])==c['curvature']
            assert trial['strictly_negative_all']==all(c['curvature']['status']=='negative' for c in patches)
        assert (d['first_stationary_fold']=='ESTABLISHED')==d['curvature_subdivisions'][-1]['strictly_negative_all']
        assert derived_bounds(s,d)==d['derived_bounds']
        print(json.dumps({'exact_event':True,'fixed_h_slabs':len(d.get('connection_slabs',[])),'connection':d.get('connection_status','UNDETERMINED'),'curvature':d.get('chart_curvature',{}).get('status','UNDETERMINED'),'controls':3}))
    else:
        generate()
        d=json.loads(OUT.read_text())
        if d.get('event',{}).get('certificate',{}).get('accepted'):
            connect(base.system(),d);OUT.write_text(json.dumps(d,indent=2)+'\n')

    if not (a.verify or a.connect or a.curvature or a.bounds):
        d=json.loads(OUT.read_text())
        if d.get('connection_status')=='ESTABLISHED':
            subdivide_curvature(base.system(),d);d['derived_bounds']=derived_bounds(base.system(),d);OUT.write_text(json.dumps(d,indent=2)+'\n')
