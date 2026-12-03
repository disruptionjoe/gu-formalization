#!/usr/bin/env python3
"""Generated query view, not a claim/status ledger. Source owners remain authoritative.

Catalog entries are editorial questions and selectors only. Statements, acceptance,
scope, source bridges and next conditions are read anew. No view status is hand-set.
Run --write after source updates; --check rejects stale snapshots. research_context
--rule-layers computes the live view without writing. Missing evidence stays visible.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
JSON_OUT = 'lab/process/rule-layer-view.json'
HTML_OUT = 'lab/process/rule-layer-view.html'
NOTICE = ('GENERATED READING AID — no authority or new acceptance. Query labels, grouping and '
          'suggested dependencies are editorial, not proved implications. OWNED means recorded '
          'at the source scope and grade, not SOURCE-selected physics. Mixed outcomes stay mixed. '
          'UNVERIFIED means this selector has no verified evidence, not that no candidate exists '
          'anywhere. Stored next tests are owner-local history, not current work selection.')
LAYERS = {'L0':'Premises','L1':'Admissibility / fine scale','L2':'Gauge / constraints',
          'L3':'Stability / background','L4':'Views / positivity','L5':'Agreement',
          'L6':'Commit / finality','L7':'Physical output','R':'Compatibility referee','FLAG':'Scope flags'}

def ref(slug, pointer):
    return ('lab/process/'+slug+'.json', pointer)

def query(id, label, sources=(), *, kind='owned result', depends=(), note='', track='GU*'):
    return dict(id=id, layer=id.split('.')[0], query=label, selectors=list(sources),
                type=kind, depends_on=list(depends), query_note=note, track=track)

# These are lookup questions, not another owner for the answers. An uncited seed
# is deliberately retained as UNVERIFIED rather than filled with plausible prose.
CATALOG = [
 query('L0.1','K95 working premise; source signature remains open', [ref('ph04-constraint-map-feasibility','/scientific_payload/class_covered')],kind='premise'),
 query('L0.2','Trace-reversed fibre form, trace sign and non-Fisher Frobenius', [('GEOMETER-VS-PHYSICS-OBJECTS.md','section:T01')],kind='premise',note='Lorentzian Frobenius is not standard positive-semidefinite Fisher information.'),
 query('L0.3','Four negative fibre directions in an adapted K95 frame',[ref('ph04-constraint-map-feasibility','/scientific_payload/outcomes/geometry')],depends=['L0.1','L0.2']),
 query('L0.4','Section observation is contraction, not an arbitrary projection',[('GEOMETER-VS-PHYSICS-OBJECTS.md','section:T04')],kind='premise'),
 query('L0.5','What the source asserts about the metric bundle',[('lab/sources/source-claim-register.yaml','claim:SC-GEO-03')],kind='source assertion',track='SOURCE'),
 query('L0.6','Historical H4: indefinite state versus positive views',[ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/frontier_H4')],kind='hypothesis',depends=['L0.1','L4.1','L4.8'],note='Original grade preserved; additional conditional-build evidence does not validate all historical H4 claims.'),
 query('L1.1','Linear connection admission and global compatible-state lifting',[ref('cw-fullsystem-domain','/three_state/ESTABLISHED'),ref('cw-state-lifting','/results/lift')],depends=['L0.1']),
 query('L1.2','Connection admission reaching fermion data',[ref('dirac-threshold-memory','/scientific_payload/outcomes/CW_admitted'),ref('structural-wave','/scientific_payload/outcomes/3'),ref('joint-admission-defects','/scientific_payload/outcomes')],depends=['L1.1']),
 query('L1.3','Strict John closure versus weighted first-quadratic deformation',[ref('observer-polarization','/scientific_payload/outcomes/M06'),ref('john-packet-deformation','/scientific_payload/actual_delta'),ref('john-cubic-continuation','/scientific_payload/actual_delta'),ref('john-nonlinear-family','/scientific_payload/actual_delta')],depends=['L1.4'],note='Strict unchanged John range, weighted first-quadratic deformation, and the later phase-corrected single-phase analytic family are different targets. Transverse instability persists; no general interacting CW product closure or physical stability follows.'),
 query('L1.4','Linear John lift and its state-space limits',[ref('k2-john-range','/scientific_payload/actual_delta')]),
 query('L1.5','Strict full-field nonlinear cutoff',[ref('cw-fullsystem-domain','/three_state/RULED_OUT')]),
 query('L1.6','Actual cubic compatibility, local scope',[ref('cubic-global-check','/results/cubic')],depends=['L1.1']),
 query('L1.7','Ordinary-Sobolev instantaneous elimination class',[ref('cw-nonlinear-completion','/three_state/RULED_OUT')]),
 query('L2.1','First-class generators with orbits along extra fibre directions',[ref('dirac-residual-boundary','/scientific_payload/three_state/UNDETERMINED')],kind='hypothesis',depends=['L0.3'],note='Formal own-wedge Xi=0 is not first-class closure. Native Omega/chi, boundary chain and transfer to the printed/fermion system remain uncomputed; no gauge generator selected.'),
 query('L2.2','Own-wedge spatial second-class subblock; coupled physical transfer open',[ref('dirac-integrated-chain','/scientific_payload/three_state/ESTABLISHED'), ref('dirac-integrated-chain','/scientific_payload/three_state/RULED_OUT'), ref('dirac-integrated-chain','/scientific_payload/three_state/UNDETERMINED'),ref('dirac-residual-boundary','/scientific_payload/three_state/ESTABLISHED'), ref('dirac-residual-boundary','/scientific_payload/three_state/RULED_OUT'), ref('dirac-residual-boundary','/scientific_payload/three_state/UNDETERMINED')],kind='hypothesis',depends=['L2.1'],note='Six formal bulk acceleration pairs at large absolute kappa on the compact nonnull native-volume class. Rank12 is not full rank; no physical degree count or same-phase-space fermion transfer.'),
 query('L2.3','Observers as gauge fixing or clock choice',kind='hypothesis',depends=['L2.1','L0.4']),
 query('L2.4','Pure local metric Weyl identity in the leading wedge class',[ref('wedge-shape-factorization','/three_state/RULED_OUT/2')]),
 query('L2.5','Nonzero fixed-linear Shiab under exact variation matching',[ref('shiab-classification-formalization','/scientific_payload/actual_delta')],note='Zero is the forced solution in the declared class; the zero operator itself is not ruled out. Lean scope is the fixed-linear matrix class.'),
 query('L2.6','CW-to-metric constraint map',[ref('ph04-constraint-map-feasibility','/scientific_payload/outcomes/comparison'),ref('structural-wave','/scientific_payload/outcomes/4b')],depends=['L1.1','L0.4']),
 query('L3.1','Lower-term instability and zero visibility onset',[ref('dirac-threshold-memory','/scientific_payload/outcomes/unrestricted'),ref('fermion-instability-origin','/scientific_payload/outcomes/lower')],note='The small-coupling onset question is owned; a stable physical phase or all-strength classification is not supplied.'),
 query('L3.2','Background / full-operator admission / quotient / changed lower completion',[ref('structural-wave','/scientific_payload/outcomes/1'),ref('fermion-instability-origin','/scientific_payload/outcomes/joint_admission')],depends=['L1.2'],note='Alternative candidate routes, not a requirement to construct a new background. Current direction: existing operators and domain only.'),
 query('L3.3','One-sided boundary prescription and physical arrow',[ref('arrow-admissibility-observer-bit','/outcomes/mathematical_boundary'),ref('arrow-admissibility-observer-bit','/outcomes/physical_H7')]),
 query('L3.4','Principal versus lower-order growth',[ref('fermion-instability-origin','/scientific_payload/outcomes/principal'),ref('fermion-instability-origin','/scientific_payload/outcomes/formal_cone_filter'),ref('fermion-instability-origin','/scientific_payload/outcomes/uniform_tangential')]),
 query('L3.5','Historical H6: lower completion versus Lichnerowicz curvature',[ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/frontier_H6'),ref('fermion-lower-decomposition','/scientific_payload/three_state/ESTABLISHED'), ref('fermion-lower-decomposition','/scientific_payload/three_state/RULED_OUT'), ref('fermion-lower-decomposition','/scientific_payload/three_state/UNDETERMINED')],kind='hypothesis',depends=['L3.4'],note='The exact shape/frozen SE-family diagnostic is now owned. Full covariant Lichnerowicz identification and physical admitted stability remain open; frozen nonscalar remainder is not scalar R/4.'),
 query('L3.6','Invariant-manifold comparator for the native graph-preservation gate',[ref('layer-aware-observer-synthesis','/graph_preservation_comparator')],kind='comparator',depends=['L1.2','L3.1','L5.4'],note='Compare direct invariance, transverse/tangent rates and graph transversality on the SAME domain. The old O8/F0.735 cluster is not the pending M/kernel spectrum; gap failure is not a no-go.'),
 query('L4.1','Partial and moving positive views',[ref('source-layer-state-closure','/results/moving'),ref('joint-view-cover','/results/moving')]),
 query('L4.2','Scoped positivity/readout incompatibilities',[ref('wedge-state-quotient','/three_state/RULED_OUT'),ref('compact-invariant-state','/three_state/RULED_OUT')],note='These owners impose different domain/form/readout premises. They are not one universal global-observer no-go.'),
 query('L4.3','Compatible local and joint physical positivity',[ref('joint-view-cover','/results/positive_amalgamation'),ref('positivity-gate','/principal'),ref('joint-record-transfer','/scientific_payload/physical_bridge'),ref('bet-2plus1-graph-current-reality','/scientific_payload/outcomes/positive_bare_current')],depends=['L4.1','L5.4'],kind='hypothesis',note='Local and joint positivity are compatible requirements, not exclusive layers. The held unrestricted pointwise energy exclusion does not exclude all restricted/quotient/nonlocal norms. LC graph-current comparison remains unabsorbed ledger evidence. L2.1 is needed only for a proposed BRST implementation, not every positive-state route.'),
 query('L4.4','Net of local algebras / deformation under interactions',[ref('layer-aware-observer-synthesis','/proposed_candidate')],kind='comparator',depends=['L4.3']),
 query('L4.5','Relational physical observables',kind='hypothesis',depends=['L0.4','L4.3']),
 query('L4.6','Hidden modes as shares with secrecy',kind='interpretation',depends=['L5.4'],note='Joint observability is not secrecy. No secrecy map or threat model is cited.'),
 query('L4.7','Bounded readout estimation error',[ref('dirac-threshold-memory','/scientific_payload/actual_delta')],note='Auxiliary detectability is not state stability or a physical detector.'),
 query('L4.8','Native quaternionic construction and positivity',[ref('observer-polarization','/scientific_payload/outcomes/PH05')],note='Neutral128/128 concerns this H/J construction; do not exclude all quaternionic or moving positive forms.'),
 query('L4.9','Action-current descent with moving views',[ref('moving-view-current','/scientific_payload/actual_delta'),ref('native-graph-variation','/scientific_payload/outcomes'),ref('bet-2plus1-graph-current-reality','/scientific_payload/outcomes'),ref('native-boundary-current','/scientific_payload/outcomes'),ref('native-boundary-causality','/scientific_payload/outcomes'),ref('native-joint-current','/scientific_payload/outcomes'),('explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md','/actual_delta'),ref('native-ambient-green','/physical_bar'),ref('native-repair-response','/scientific_payload/actual_delta')],depends=['L4.1'],note='Coefficient CTP survives fixed initial data and terminal gluing, with inverse-versus-adjoint gap. Green/repair results retain fixed bar, density, geometry and readouts; physical current/positivity remains open.'),
 query('L5.1','Native causal partial order for physical view exchange',kind='hypothesis'),
 query('L5.2','Consistent cuts without a privileged cut',[ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/H_D2')],kind='hypothesis',depends=['L5.1','L3.3']),
 query('L5.3','Consistency over immediate literal readout',[ref('layer-aware-observer-synthesis','/actual_delta')],kind='pattern',depends=['L5.6'],note='Recurring scoped results do not select this as a physical principle.'),
 query('L5.4','Joint recovery and known ordered updates',[ref('joint-view-cover','/results/joint_target'),ref('joint-record-transfer','/scientific_payload/survivor')]),
 query('L5.5','Record-kernel preservation under native interactions',[ref('joint-record-transfer','/scientific_payload/survivor'),ref('joint-record-transfer','/scientific_payload/exclusion'),('lab/process/joint-record-transfer-certificates.json','/checks/noncommuting native pair')],depends=['L5.4'],note='Replaces the stale commutation question. C4(T45),C5(T45) preserve the record despite noncommutation; C6(T45) has the stated target defect.'),
 query('L5.6','Minimum task-conditioned extra linear information',[ref('joint-record-transfer','/scientific_payload/one_task_survivor'),ref('joint-record-transfer','/scientific_payload/negative_control')],depends=['L5.4'],note='128 complex linear coordinates necessary and sufficient for the named response; not bits, entropy, physical communication bandwidth or theory parameters.'),
 query('L5.7','CW-to-view physical gluing',[ref('joint-view-cover','/three_state/NOT_MODELED_UNDETERMINED/1')],depends=['L1.1','L5.4']),
 query('L5.8','Leading John transfer and quadratic information cost',[ref('john-view-transfer','/scientific_payload/outcomes')],depends=['L1.3','L5.5'],note='Fixed instantaneous linear refinements retaining the augmented summary; histories, moving summaries and admitted-domain restrictions remain open.'),
 query('L5.9','Bell nonlocality as a sheaf-type obstruction',[ref('layer-aware-observer-synthesis','/proposed_comparators/bell_sheaf_agreement')],kind='comparator',depends=['L5.4','L5.7','L4.3'],note='CANDIDATE comparator only. Deferred until record-update work makes the empirical-model bridge relevant; no reprioritization. CW nonlocal admission is not established Bell nonlocality.'),
 query('L5.10','Historical H-C2 / T-C4: records gluing versus positive views',[ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/H_C2')],kind='hypothesis',depends=['L5.4','L5.5','L5.8'],note='A record sheaf is not supplied by a scoped positive-view no-go. Original registry grade retained.'),
 query('L6.1','Slice commit rule',[ref('joint-record-transfer','/scientific_payload/physical_bridge'),ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/H_F4')],kind='hypothesis',depends=['L4.3']),
 query('L6.2','Shared commit rule',[ref('joint-record-transfer','/scientific_payload/physical_bridge'),ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/H_F2')],kind='hypothesis',depends=['L5.7']),
 query('L6.3','Global finality rule',[ref('arrow-admissibility-observer-bit','/outcomes/physical_H7')],kind='hypothesis',depends=['L3.3']),
 query('L6.4','Finite reversible closure versus irreversible decay',[ref('arrow-admissibility-observer-bit','/outcomes/finite_time_decay'),ref('dirac-threshold-memory','/scientific_payload/outcomes/memory')],kind='comparator',note='Do not promote "irreversibility needs a continuum" without finite closed reversible premises and a specified limit. A finite open dissipative model is a different object.'),
 query('L6.5','Physical commit cost',kind='comparator',depends=['L6.1','L6.2']),
 query('L7.1','Universal native matter coupling',[ref('wedge-material-matching','/three_state/NOT_MODELED_UNDETERMINED')]),
 query('L7.2','Einstein weight and a scale-breaking reference',[ref('wedge-reference-scaling','/three_state/RULED_OUT'),ref('wedge-reference-scaling','/three_state/NOT_MODELED_UNDETERMINED')],note='Finite linear fixed-dilation-invariant regularization class only; no general impossibility of Einstein gravity.'),
 query('L7.3','Action-derived physical current and readout',[ref('compact-invariant-state','/three_state/NOT_MODELED_UNDETERMINED'),ref('native-joint-current','/scientific_payload/outcomes/physical_section_pushability')],depends=['L4.9']),
 query('L7.4','Complete observables as physical outputs',kind='hypothesis',depends=['L7.3','L2.1']),
 query('L7.5','Trace reversal as information-geometric departure',kind='interpretation',depends=['L0.2'],note='Speculative identification; plain Lorentzian Frobenius is already indefinite and is not ordinary Fisher information.'),
 query('L7.6','Commit counting on the trace direction',kind='interpretation',depends=['L6.1','L0.2']),
 query('L7.7','Commit counting fixes Newton scale',kind='interpretation',depends=['L7.6','L7.2'],note='No native count-to-measure map cited; scale is not fixed by naming a count.'),
 query('L7.8','Historical H-A1/A3: hosting a datum versus supplying scale',[ref('layer-aware-observer-synthesis','/historical_hypothesis_annotations/items/H_A1_A3')],kind='hypothesis',depends=['L7.2'],note='Form of a reference rule and what causes it remain separate; no sigma-to-scale map.'),
 query('FLAG.1','Off-shell C4(T45) lineage',[('explorations/conditional-build/fermion-instability-origin-2026-11-29.md','section:5. Off-shell')],kind='scope flag',note='Exact coefficient/control conclusions retain their grades; coupled physical instability requires an on-shell common-domain bridge.'),
 query('R.1','Combined-system compatibility / involutivity',[ref('structural-wave','/scientific_payload/outcomes/3')],kind='hypothesis',depends=['L1.2','L2.1','L4.3','L5.7'],note='First specify the common operators, domain, readout and local/nonlocal rule. An abstract image criterion is not native involutivity.'),
 query('R.2','Freedoms removed versus choices added',[ref('arrow-admissibility-observer-bit','/choice_budget/historical_grouped_baseline'),ref('john-view-transfer','/scientific_payload/new_physical_choices')],kind='pattern',note='No per-layer independent-parameter count is owned. State coordinates, gauge dimensions, information ranks and law choices are different quantities.'),
 query('L5.11','Sibling A1: Typed forgetting and record-kernel transport',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A1')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L4.10','Sibling A2: Bounded Fiber guardrail for physical positivity',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A2')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L5.12','Sibling A3: Coefficient-aware sheaf and contextuality controls',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A3')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.6','Sibling A4: Finite closed-reversible arrow obstruction',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A4')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L7.9','Sibling A5: Finite-colimit spacetime caution',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A5')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L5.13','Sibling A6: Readable global tick and priced causal rival',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A6')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.7','Sibling A7: Self-certification and hosted datum caution',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A7')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('R.3','Sibling A8: CompletionClass v1 bounded absorption audit',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A8')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.8','Sibling A9: Stratified and causal-future finality templates',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/A9')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.9','Sibling B1: Observer issuance as an interpretation',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/B1')],kind='interpretation',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.10','Sibling B2: Two-source reversal-cost mu',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/B2')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L5.14','Sibling B3: Typed transition diagnosis: records versus access',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/B3')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L5.15','Gossip-about-gossip DAG + metastable finality (L5/L6; partial order only)',[ref('layer-aware-observer-synthesis','/dag_metastable_finality_comparator')],kind='comparator',depends=['L5.4','L5.6','L6.1','R.3'],note='CANDIDATE comparator only; six tests gated on native causal record/history maps. T588 scope, task-specific information costs and physical/protocol finality remain distinct; no priority effect.'),
 query('L7.10','Sibling B4: Influence-weighted count and Lambda',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/B4')],kind='interpretation',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
 query('L6.11','Sibling B5: Sharp finality-knee seam',[ref('layer-aware-observer-synthesis','/sibling_reference_annotations/items/B5')],kind='comparator',note='Pinned sibling reference only; original grades and import limits remain in the owner record. No GU status promotion or priority effect.'),
]
TEST_ROWS = {'local_product_closure':'L1.3','stability_threshold':'L3.1',
             'interaction_commutation_replaced_by_kernel_preservation':'L5.5',
             'minimal_information':'L5.6','first_class_classification':'L2.1',
             'involutivity_and_parameter_count':['R.1','R.2']}

def pointer(value, path):
    if not path: return value
    if not path.startswith('/'): raise ValueError('not a JSON pointer: '+path)
    for bit in path[1:].split('/'):
        bit = bit.replace('~1','/').replace('~0','~')
        value = value[int(bit)] if isinstance(value,list) else value[bit]
    return value

def safe_path(root, path):
    p=(root/path).resolve()
    if Path(path).is_absolute() or '..' in Path(path).parts or not p.is_relative_to(root.resolve()):
        raise ValueError('reference escapes root: '+path)
    return p

def stringify(x): return x if isinstance(x,str) else json.dumps(x,ensure_ascii=False,sort_keys=True,default=str)

def inherited(data, names):
    for prefix in ['', '/scientific_payload']:
        for key in names:
            try:return pointer(data,prefix+'/'+key)
            except (KeyError,TypeError):pass
    return None

def classify(statement, selector, acceptance, kind):
    """No universal regex semantics: only declared three-state labels, schema keys,
    or an accepted owner containing the exact quoted result. Proposals never promote.
    """
    if acceptance and any(x in acceptance.lower() for x in ('proposal','proposed','speculat','pending','provisional','withdrawn','draft','unreviewed')):
        return 'CANDIDATE','NOT MODELED / UNDETERMINED','owner is a proposal'
    if kind=='source assertion':
        return 'OWNED (at scope)','ESTABLISHED attribution only','source register polarity; not verified physics'
    explicit = {'ESTABLISHED': ('OWNED (at scope)', 'ESTABLISHED'),
                'RULED_OUT': ('RULED OUT (class)', 'RULED OUT'),
                'NOT_MODELED_UNDETERMINED': ('OPEN', 'NOT MODELED / UNDETERMINED')}
    bits=selector.split('/')
    if len(bits)>2 and bits[-2]=='three_state' and bits[-1] in explicit:
        return (*explicit[bits[-1]], 'explicit owner three-state field')
    if 'three_state' in bits:
        key=bits[bits.index('three_state')+1]
        if key in explicit:return (*explicit[key], 'explicit owner three-state field')
    text=stringify(statement).replace('_',' ')
    tags=[]
    for tag,pattern in [('ESTABLISHED',r'\bESTABLISHED\b'),('RULED OUT',r'\bRULED[ _]OUT\b'),
                        ('NOT MODELED / UNDETERMINED',r'\b(?:NOT[ _]MODELED|UNDETERMINED)\b')]:
        if re.search(pattern,text+' '+selector,re.I):tags.append(tag)
    if len(tags)>1:return 'MIXED — read scope','; '.join(tags),'multiple explicit owner outcomes; not collapsed'
    if tags:
        return {'ESTABLISHED':'OWNED (at scope)','RULED OUT':'RULED OUT (class)',
                'NOT MODELED / UNDETERMINED':'OPEN'}[tags[0]],tags[0],'explicit owner three-state wording'
    if selector.endswith('/exclusion'):return 'RULED OUT (class)','RULED OUT','owner exclusion field'
    if acceptance and (acceptance.startswith(('accepted_internal','internal_T')) or acceptance=='active_research'):
        return 'OWNED (at scope)','ESTABLISHED at recorded grade','accepted owner, exact quoted field; no stronger interpretation'
    return 'UNVERIFIED','NOT MODELED / UNDETERMINED','no supported acceptance/three-state declaration'

class Sources:
    def __init__(self,root):self.root=Path(root);self.cache={};self.manifest={}
    def load(self,path):
        if path in self.cache:return self.cache[path]
        p=safe_path(self.root,path);raw=p.read_bytes();text=raw.decode();data=None
        if p.suffix=='.json':data=json.loads(text)
        elif p.suffix in {'.yaml','.yml'}:data=yaml.safe_load(text)
        elif text.startswith('---\n'):data=yaml.safe_load(text.split('---',2)[1])
        # Content identity is stable when a snapshot and its owners share a commit.
        # Embedding that not-yet-created commit would make every regeneration stale.
        self.manifest[path]={'sha256':hashlib.sha256(raw).hexdigest()}
        self.cache[path]=(text,data or {});return self.cache[path]
    def excerpt(self,path,selector,kind):
        text,data=self.load(path);line=None
        if selector.startswith('section:'):
            label=selector[8:];lines=text.splitlines();start=next(i for i,l in enumerate(lines)if
                 (l.startswith('- **'+label) if label.startswith('T') else l.startswith('## '+label)))
            end=next((i for i in range(start+1,len(lines))if lines[i].startswith(('- **T','## '))),len(lines))
            value='\n'.join(lines[start:end]).strip();line=start+1
        elif selector.startswith('claim:'):
            claim=next(c for c in data['claims']if c['id']==selector[6:]);value={k:claim[k]for k in ['id','polarity','claim','locus','grade','notes']if k in claim}
        else:value=pointer(data,selector)
        acceptance=data.get('status');status,three,basis=classify(value,selector,acceptance,kind)
        scope=inherited(data,['class_covered','scope','class_C_representativeness'])
        report=inherited(data,['report','report_ref'])
        if isinstance(report,str):
            self.load(report)
            if not scope:scope=inherited(self.cache[report][1],['class_covered','scope'])
        nxt=inherited(data,['next_condition']) or data.get('follow_through')
        return {'path':path,'selector':selector,'line':line,'statement':value,'status':status,
                'three_state':three,'status_basis':basis,'recorded_acceptance':acceptance,'recorded_basis_revision':inherited(data,['basis_revision','revision_basis']),
                'recorded_scope':scope,'source_bridge':inherited(data,['source_bridge']),
                'report':report,'recorded_next_test_or_revival':nxt,
                'recorded_kill':inherited(data,['kill_condition']),**self.manifest[path]}

def leaves(x, prefix=''):
    if isinstance(x,dict):
        for k,v in x.items():yield from leaves(v,prefix+'/'+str(k).replace('~','~0').replace('/','~1'))
    elif isinstance(x,list):
        for i,v in enumerate(x):yield from leaves(v,prefix+'/'+str(i))
    elif isinstance(x,str):yield prefix,x

def build(root=ROOT,catalog=CATALOG):
    root=Path(root);src=Sources(root);rows=[];warnings=[]
    ids=[q['id']for q in catalog]
    if len(ids)!=len(set(ids)):raise ValueError('duplicate row ID')
    for q in catalog:
        if q['layer']not in LAYERS or set(q['depends_on'])-set(ids):raise ValueError('invalid layer/dependency: '+q['id'])
        row={k:v for k,v in q.items()if k!='selectors'};ev=[]
        row['query_role']=q['type']
        row['type']={'premise':'owned result','source assertion':'owned result','scope flag':'pattern'}.get(q['type'],q['type'])
        for path,sel in q['selectors']:
            try:ev.append(src.excerpt(path,sel,q['type']))
            except (OSError,ValueError,KeyError,TypeError,IndexError,StopIteration)as e:
                warnings.append(q['id']+': '+path+'#'+sel+' unavailable ('+type(e).__name__+')')
        row['evidence']=ev;row['evidence_complete']=len(ev)==len(q['selectors'])
        row['statement']=[e['statement']for e in ev]or ['UNVERIFIED: no candidate or statement cited in this query; no repository-wide absence claim.']
        statuses=list(dict.fromkeys(e['status']for e in ev));states=list(dict.fromkeys(e['three_state']for e in ev))
        row['status']=statuses[0]if len(statuses)==1 else ('MIXED — read scope'if statuses else 'OPEN')
        row['three_state']=states or ['NOT MODELED / UNDETERMINED']
        row['evidence_flag']='CITED'if ev and row['evidence_complete']else 'UNVERIFIED'
        if not row['evidence_complete']:row['status']='UNVERIFIED'
        rows.append(row)
    # Exact lexical backlinks are navigation only, never evidence of logical dependence.
    contract='lab/methods/research-evidence-contract-v1.0.json';_,cd=src.load(contract)
    ledger=cd['standing_ledger']['ref']
    containers=[('matrix','lab/process/action-constraint-matrix.json'),('progress','lab/process/falsification-progress-map.json'),('physics ledger',ledger),('versionless delta index','lab/process/conditional-evidence-deltas/index.json')]
    pools=[]
    for label,path in containers:
        _,data=src.load(path);pools.append((label,path,list(leaves(data))))
    _,di=src.load(containers[-1][1])
    for delta in di.get('deltas',[]):
        path=delta.get('path')
        if path:
            _,data=src.load(path);pools.append(('versionless delta ('+str(delta.get('status'))+')',path,list(leaves(data))))
    for row in rows:
        needles={e['path']for e in row['evidence']}|{e['report']for e in row['evidence']if e.get('report')}
        needles|={Path(p).name for p in needles};hits=[]
        for label,path,vals in pools:
            for ptr,val in vals:
                if any(n in val for n in needles):hits.append({'owner':label,'path':path,'pointer':ptr})
        row['cross_references']=hits
    summary={layer:{'rows':sum(r['layer']==layer for r in rows),
       'cited_rows':sum(r['layer']==layer and r['evidence_flag']=='CITED'for r in rows),
       'unverified_rows':sum(r['layer']==layer and r['evidence_flag']=='UNVERIFIED'for r in rows)}for layer in LAYERS}
    return {'schema_version':'1.0','notice':NOTICE,'generator':'scripts/rule_layer_view.py',
      'generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'refresh':'python scripts/rule_layer_view.py --write; --check checks freshness. python scripts/research_context.py --rule-layers always reads live owners.',
      'coverage':'Curated seed queries plus cited successor results. Counts measure documentation coverage, not probability, completeness or scientific strength. No new ledger authority.',
      'layers':LAYERS,'layer_summary':summary,'pending_test_mapping':TEST_ROWS,'rows':rows,
      'input_manifest':dict(sorted(src.manifest.items())),'warnings':warnings,
      'budget_notice':'No per-layer physical parameter count inferred; complex information coordinates are not law parameters. No physical rule adopted by this view.'}

def render(view):
    esc=lambda x:html.escape(stringify(x))
    def link(path,line=None):return '<a href="../../'+html.escape(path,quote=True)+(('#L'+str(line))if line else '')+'">'+esc(path)+'</a>'
    parts=['<!doctype html><html lang="en"><meta charset="utf-8"><title>GU rule-layer view</title>',
      '<style>body{font:16px system-ui;max-width:1200px;margin:2em auto;padding:0 1em;color:#172233;background:#f8fafc}h1,h2{line-height:1.2}table{border-collapse:collapse;width:100%;margin:1em 0}td,th{padding:.6em;text-align:left;vertical-align:top;border-bottom:1px solid #cdd5df}summary{cursor:pointer;font-weight:600}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px ui-monospace}article{background:white;border:1px solid #ccd5df;border-radius:8px;padding:1em;margin:1em 0}small{color:#465469}.badge{font-weight:700}input{width:95%;padding:.7em;font:inherit}a{color:#1454a0}</style>',
      '<h1>GU rule-layer view</h1><p>'+esc(view['notice'])+'</p><p>'+esc(view['refresh'])+'</p>',
      '<p>'+esc(view['coverage'])+'</p><p>Status badges describe the cited statements, not an affirmative answer to the query heading. MIXED preserves distinct owner outcomes.</p><input id="filter" aria-label="Filter rows" placeholder="Filter by row, topic, status or evidence">',
      '<h2>Coverage, not scientific strength</h2><table><tr><th>Layer</th><th>Cited / queried</th><th>Unverified</th></tr>']
    for layer,s in view['layer_summary'].items():parts.append('<tr><td>'+esc(layer+' '+LAYERS[layer])+'</td><td>'+str(s['cited_rows'])+' / '+str(s['rows'])+'</td><td>'+str(s['unverified_rows'])+'</td></tr>')
    parts.append('</table><h2>Test cross-reference</h2><pre>'+esc(view['pending_test_mapping'])+'</pre>')
    for r in view['rows']:
        parts.append('<article id="'+esc(r['id'])+'"><h2>'+esc(r['id']+' · '+r['query'])+'</h2><p class="badge">'+esc(r['status']+' · '+r['evidence_flag'])+'</p><small>'+esc(r['track']+' · '+r['type']+' · '+', '.join(r['three_state']))+'</small><p>'+esc(r['query_note'])+'</p>')
        if not r['evidence']:parts.append('<p>'+esc(r['statement'][0])+'</p>')
        for e in r['evidence']:
            snippet=stringify(e['statement'])
            parts.append('<p>'+esc(snippet[:400])+('…' if len(snippet)>400 else '')+'</p>')
            parts.append('<details><summary>'+esc(e['status']+' — '+e['path']+'#'+e['selector'])+'</summary><p>'+link(e['path'],e['line'])+'</p><pre>'+esc(e['statement'])+'</pre><p><b>Scope:</b> '+esc(e['recorded_scope']or 'Not separately normalized here; inspect source and report.')+'</p><p><b>Grade:</b> '+esc(e['recorded_acceptance'])+'; '+esc(e['status_basis'])+'</p><p><b>Source bridge:</b> '+esc(e['source_bridge'])+'</p><p><b>Owner next / revival:</b> '+esc(e['recorded_next_test_or_revival'])+'</p><p><b>Owner kill:</b> '+esc(e['recorded_kill'])+'</p><small>Owner-recorded basis (not current file revision) '+esc(e['recorded_basis_revision'])+' · Content SHA256 '+esc(e['sha256'])+'</small></details>')
        parts.append('<p>Suggested query dependencies: '+(' · '.join('<a href="#'+esc(x)+'">'+esc(x)+'</a>'for x in r['depends_on'])or 'none declared')+'</p>')
        parts.append('<details><summary>Exact source backlinks ('+str(len(r['cross_references']))+')</summary><ul>')
        for x in r['cross_references']:parts.append('<li>'+esc(x['owner'])+' · '+link(x['path'])+' <code>'+esc(x['pointer'])+'</code></li>')
        parts.append('</ul></details></article>')
    parts+=['<h2>Limits</h2><p>'+esc(view['budget_notice'])+'</p><pre>'+esc(view['warnings'])+'</pre>',
      '<script>document.getElementById("filter").addEventListener("input",e=>{let q=e.target.value.toLowerCase();document.querySelectorAll("article").forEach(a=>a.hidden=!a.textContent.toLowerCase().includes(q))});</script></html>']
    return '\n'.join(parts)+'\n'

def outputs(view):return {JSON_OUT:json.dumps(view,indent=2,ensure_ascii=False,default=str)+'\n',HTML_OUT:render(view)}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group();g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args(argv)
    view=build();out=outputs(view)
    if a.write:
        for path,text in out.items():safe_path(ROOT,path).write_text(text)
    elif a.check:
        stale=[path for path,text in out.items()if not safe_path(ROOT,path).exists()or safe_path(ROOT,path).read_text()!=text]
        if stale:print('STALE: '+', '.join(stale),file=sys.stderr);return 1
    else:print(out[JSON_OUT],end='')
    if a.write or a.check:print(json.dumps({'rows':len(view['rows']),'warnings':view['warnings'],'layers':view['layer_summary']}))
    return 1 if view['warnings'] else 0

if __name__=='__main__':sys.exit(main())
