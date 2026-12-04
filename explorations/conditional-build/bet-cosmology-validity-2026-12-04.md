---
title: Certified local validity of the reduced scalaron trajectory
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Certify a finite-time remainder estimate for the owned leading homogeneous
  cosmology model.
actual_delta: "ESTABLISHED a35/4 times |epsilon|\xB3 finite-time remainder bound in\
  \ the declared homogeneous reduced model; omitted14D and tensor remainders remain\
  \ UNDETERMINED."
class_covered: Owned leading reduced homogeneous Einstein-variable model at g1/2,
  normalized F0=H0=P=1, fixed small amplitude and finite interval.
premises:
- explorations/conditional-build/bet-cosmology-retarded-transfer-2026-12-04.md
- explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md
- lab/process/cosmology-validity.json
source_bridge:
  status: conditional
  reason: Owned leading reduced homogeneous action; no omitted14D remainder or physical
    normalization supplied.
kill_condition: Only the fixed approximation and bootstrap are tested; an insufficient
  bound is UNDETERMINED, not a theory kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Certified local validity of the reduced scalaron trajectory

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Bound the remainder in the owned leading homogeneous cosmology model.
actual_delta: ESTABLISHED a35/4 times |epsilon|³ finite-time remainder bound in the declared homogeneous reduced model; omitted14D and tensor remainders remain UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95; no SOURCE or physical-state transfer. `observer_readout_premise`: no physical detector used. `property_layer`: observed-model homogeneous histories in an auxiliary coordinate norm.

```gu-typed-objects
result: cosmology-validity
carrier: homogeneous reduced Einstein-scalar histories LAYER=observed BRIDGE=conditional CHIRALITY=N/A
pairing: auxiliary coordinate maximum norm, not energy ON=reduced_ODE
real_structure: real scalar and expanding real H branch
grading: perturbative order epsilon, not matter grading
action_owner: repository-construction -- owned leading own-wedge cosmological reduction
target: finite-time approximation bound MAP-TYPE=restriction
```

## Fixed control and exact coefficients

This due LC slot is separate from the three John waves. Preregistered77725da96: fixed g=1/2, F0=H0=P=1, q=153/4; |epsilon|<=1/1000 and0<=t<=1/4. These are dimensionless auxiliary coordinates, not calibrated physical units. The choice is one declared regular point in the owned moment range, not fitted to the result. No action variant introduced.

The existing homogeneous Einstein-variable equations of the leading reduced R+Ricci²/R² model are

    psi_dot=v, v_dot=-3Hv-V'(psi), H_dot=-v²/4, ell_dot=H,
    V=27/8+(21/4)exp(-psi/sqrt3)-(21/8)exp(-2psi/sqrt3),
    6H²=v²/2+V, ell=log a_E.

The parameter dictionary is a=119/153,b=34/459,c=238/51, with b=17alpha/6 and alpha=4/153. It gives F0=4bc/a-a=1, H0²=c/(6a)=1, mu²=a/(6b)=7/4, hence g(g+3)=7/4 and q=F0/alpha=153/4. The scalar growth exponent is thus the owned one, not a new model. Initial psi=epsilon,v=epsilon/2,ell=0 and H=positive sqrt((epsilon²/8+V(epsilon))/6) satisfy the full reduced Hamiltonian constraint.

Let

    p2(t)=sqrt3[-7 exp(t)/18+7 exp(t/2)/16-7 exp(-7t/2)/144].

The approximation fixed by the same initial data through second order is

    psi_app=epsilon exp(t/2)+epsilon² p2(t),
    v_app=epsilon exp(t/2)/2+epsilon² p2'(t),
    H_app=1-epsilon² exp(t)/16,
    ell_app=t-epsilon²[exp(t)-1]/16.

Exact symbolic checks show the ODE residual and initial error vanish through order epsilon². The full reduced Friedmann constraint is exactly conserved by the ODE. This is Einstein-frame cosmic-time parametrization; it does not silently substitute the previous conformal-time tensor expression.

## Directed-interval remainder certificate

Declare the fixed tube |psi|,|v|<=1/10, |H-1|<=1/10, |ell|<=1 and the auxiliary coordinate maximum norm. Directed60-digit interval arithmetic gives conservative integer bounds:

| Quantity | Certified bound |
|---|---:|
| ODE residual | 3 times absolute epsilon cubed |
| Initial error | absolute epsilon cubed |
| Vector-field Lipschitz constant on tube | 6 |
| exp(6/4) | <5 |

Taylor's theorem in epsilon bounds the residual by the third epsilon derivative divided by6. The Lipschitz/Gronwall estimate, while the exact solution is in the tube, is

    ||z(t)-z_app(t)||_infinity <= (1+3t)exp(6t)|epsilon|³
                                  <=35|epsilon|³/4.

At maximum declared amplitude the error is at most7/800000000. The approximate trajectory's certified distances from the tube faces are at least49/500,99/1000,99/1000,749/1000 respectively. The error is smaller, so a continuation/bootstrap argument closes existence and the estimate throughout the fixed interval. Also error<=0.00875 epsilon². The estimate is conservative and does not claim the largest valid interval or an asymptotically long cosmological era.

All interval-to-integer bounds are rounded outward before taking ceilings. Reproduction is byte-identical. No random sampling, fitted norm, trajectory fit or numerical tolerance is the certificate.

## Three-state result and limits

| Question | Result |
|---|---|
| Uniform local error for this leading reduced background ODE | ESTABLISHED, bound above |
| Second-order coefficients valid on the declared interval/amplitude class | ESTABLISHED in auxiliary coordinate norm |
| How long the approximation stays valid beyond t1/4 | UNDETERMINED |
| Remainder of the full14D GU* reduction | UNDETERMINED; omitted-term estimate not owned |
| Uniform remainder for the full retarded tensor waveform | UNDETERMINED; background bound is not that theorem |
| Physical energy, stable vacuum or measured cosmological prediction | UNDETERMINED |

This test could certify finite-interval local validity and did. It could not detect an error in the absent14D completion map. It is conditional on the existing reduced action and its parameter dictionary; no GU/SOURCE corroboration is inferred from a standard ODE estimate.

[Probe](../../tests/program-focus/cosmology_validity_probe.py), [certificate](../../lab/process/cosmology-validity-certificates.json), [preregistration](../../lab/process/cosmology-validity.json). Run with `--verify`. Forecast [.65,.10,.25] resolves ESTABLISHED, Brier .195; named attempt1. BET-COSMOLOGY18->19/24; counter279->280, LB unchanged165. No SOURCE/ledger/pillar/priority/choice change. The next John wave resumes after this scheduled slot.
