# Scalaron–tensor internal T1 review

Two independent noncontributing specialists and a hostile reviewer accepted the final five hashes and nine dependency pins. Root executed 45 exact controls with deterministic replay and checked 11 finite Lean lemmas. Conformal geometry, full-row recovery, convergent series and future integrals remain independently reviewed prose, not full PDE formalization or external certification.

Hostile review required a precise initial-variable distinction: z is the mean traceless cosmological-Einstein curvature, and zero z data is not zero Weyl data. A bounded quadratic graph can begin with zero mean Weyl and its derivative while z is nonzero; that countercontrol is now exact- and Lean-checked. Balanced scalar superpositions can cancel mean anisotropy. Einstein and homogeneous FLRW subsectors survive. No all-orders invariant domain, causal implementation, physical norm or source-GU verdict is established.

```json
[
  {
    "reviewer": "grading_review_b \u2014 independent mathematical specialist",
    "independent": true,
    "accepted": true,
    "decision": "accepted",
    "blockers": [],
    "basis_revision": "9a38c18d0d04190b1249a815acf8e4afbfd0b8c7",
    "scope": "Formal second-order extension in the declared leading positive-reference metric class, for a nonzero future-decaying single Fourier scalaron on the de Sitter torus quotient and its forced homogeneous traceless polarization. Acceptance includes the full-row construction and the necessary/sufficient bounded-response relation for this tensor ODE. It does not establish all-orders nonlinear stability, all scalar superpositions, all output tensor modes, physical admission, a positive quantum norm, source-GU falsification or acausality.",
    "findings": [
      "Independently derived the Legendre potential and conformal normalization: psi=sqrt(3F0) log(F/F0) yields kinetic coefficient -1/2, V0=6F0 H^2, Vprime0=0 and Vsecond0=-a/(6b). Four-dimensional Weyl-square density keeps its coefficient. The auxiliary scalar exposes an existing metric degree of freedom rather than adding matter.",
      "Checked the source normalization Egravity=T/2 and tensor strength F0/alpha-2H^2=66H^2-17mu^2>0 in the positive moment class. Positive F and canonical scalar kinetic sign do not assert positivity of the complete higher-derivative theory.",
      "Verified the decaying KG Frobenius recurrence 4n(n+nu) a_n=-a_(n-1). Its coefficient ratio gives entire convergence in (k/H)^2 exp(-2Ht), including differentiated series on finite intervals and future half-lines; the normalized asymptotic f~exp((-3H-g)t) follows.",
      "Computed the scalar squared stress and its divergence from the on-shell KG equation. The mean density/pressure obey conservation, mean momentum vanishes and the selected single mode has mean anisotropy diag(2,-1,-1) k^2 f^2/(6 a_scale^2). The second scalar coefficient does not enter this stress order because the background scalar is constant and Vprime0=0.",
      "Checked full Einstein-Weyl row recovery in the b_E=0 case: rho=-tr(tau)/F0 is algebraic; solving the S equation gives a homogeneous equation for trS+rho. The constant-curvature divergence commutator then gives homogeneous divergence constraints, and metric recovery propagates de Donder. Thus there is no division by the vanishing scalar coefficient or missing constraint row.",
      "Checked the Einstein seed on T3 rather than assuming arbitrary compact-Cauchy constraints are soluble. At zero spatial-metric perturbation, H>0 lets the trace of extrinsic curvature match the Hamiltonian source. At nonzero spatial frequencies the remaining longitudinal extrinsic-curvature components solve momentum constraints by the spatial Laplacian; the only zero-mode momentum obstruction vanishes for the stated scalar wave. Conservation propagates these constraints.",
      "A cutoff of that Einstein seed gives a conserved past-compact extension equal to the actual scalar stress in the target future, without claiming a physical source switch. Normally hyperbolic recovery applies on finite globally hyperbolic slabs and uniqueness glues them. Homogeneous tensor additions adjust the two selected tensor-curvature data without violating scalar constraints. This is a formal order-two solution, not nonlinear global existence.",
      "Independently varied the tensor quadratic action and checked the forcing sign and factor: zdd+3H zd-tau^2 z=-k^2 f^2/(12alpha a_scale^2). The GR comparator reproduces its positive algebraic response. Tensor-free z is incompatible with the selected nonzero scalar mode.",
      "Checked the retarded kernel, growing coefficient -I/(r-s), I>0 and finite, and the nonzero Weyl gain (r+H)/(2(r+3H)). Scalar f may have isolated zeros, but a nonzero solution cannot vanish on an interval, so the positive integral cannot cancel. Background and first-order Weyl vanish, making the second-order coefficient gauge invariant; conformal transport preserves its nonzero value at this order.",
      "Checked the exact cancellation condition z1-s z0=I and bounded solution. If forcing decays more slowly than the homogeneous stable mode, its convolution still decays at the forcing rate; equality of rates produces a polynomial times exp(st), also decaying. Hence resonance introduces no exception. The long-wavelength leading coefficient follows by the convergent KG expansion at fixed coefficients.",
      "The final balanced-superposition countercontrol is correct: several directional waves can cancel mean anisotropy. The sign-definite conclusion quantifies the selected single mode and polarization, while nonzero output modes remain open. Exact Einstein and isotropic scalar sectors are also correctly retained.",
      "Read current governance and verified unchanged source/geometer/routing pins against already inspected prerequisites. Checked primary conformal-method and normally-hyperbolic references with their actual assumptions. Neither the one-form source dark-energy claim nor the printed CW domain is identified with this reduced scalaron state space.",
      "Read the final 45-control probe and eleven finite Lean cores. Root reports deterministic exact replay and eleven Lean declarations passed with stylistic warnings only. No heavy jobs were run by this reviewer. Verified all five final hashes, nine dependency pins and certificate/verification consistency.",
      "Final initial-data correction verified: z is mean traceless cosmological-Einstein curvature S, not Weyl. W=-(e/2)(z-2H chi_prime). Choosing z0=I/(r+2H), z1=-H z0 and chi_prime0=z0/(2H) gives both zero initial mean Weyl data and the bounded graph relation. Thus zero Weyl data does not imply the excluded zero-z prescription. Inspected all three added exact controls and the eleventh Lean lemma, including its final denominator-factorization proof tactics.",
      "Resealed after root confirmation of targeted Lean exit 0 in /private/tmp/gu-st-lean-result.json. Independently rechecked all five final hashes, nine dependency pins, and certificate/verification equality. No heavy jobs run by this reviewer."
    ],
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d",
      "tests/program-focus/scalaron_tensor_probe.py": "edfe99dfac801d9d307ebdf4d423e3c8dbf5b8f9db9f9091eeb0ce2288e5a3fe",
      "Lean/GUFormalization/ScalaronTensor.lean": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
      "lab/process/scalaron-tensor-certificates.json": "5fcb60ee1add6506fa1f367e13ff054e6c349fd77d50fb6b1c4ff20acb867527",
      "lab/process/wedge-scalaron-tensor-coupling.json#scientific_payload": "3daf45f827c7fd9e2beb07b34668175682f5e2658c173e93e5308306eb805e33"
    },
    "dependencychecks": {
      "all_verified": true,
      "count": 9,
      "pins": {
        "lab/sources/source-claim-register.yaml": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
        "GEOMETER-VS-PHYSICS-OBJECTS.md": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
        "lab/methods/source-native-comparator-routing.md": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
        "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
        "explorations/conditional-build/localized-gravity-response-2026-11-28.md": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
        "explorations/conditional-build/wedge-causal-source-response-2026-11-28.md": "372b7f97034fe15be016368815fb49e6e54f3de7a74d2829d2613dc9b35a2688",
        "explorations/conditional-build/wedge-future-branch-2026-11-28.md": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
        "explorations/conditional-build/bet-cosmology-tensor-stability-2026-11-28.md": "292c6a9f027fd1b0c570563bd72a160d414646bfee5d1abc25a4f8235f2c21b0",
        "explorations/conditional-build/unimodular-lambda-and-scalar-2026-11-28.md": "471a58179b2f6b8551a422256789b856f689b6fe80231a827a51daabfcbd9ea6"
      }
    },
    "resolved_scope_clarification": "The final report explicitly records balanced directional superpositions and restricts the sign-definite mean result to the selected single mode/polarization. The final report also explicitly restricts all zero-data exclusions to z(0)=z_prime(0)=0 and preserves the zero-mean-Weyl-data bounded countercontrol.",
    "limitations": [
      "Scientific payload hash excludes status and verification by the specified sorted compact JSON recipe.",
      "The source is determined by the admitted scalar data; its future-integral representation alone proves neither acausality nor a causal local implementation.",
      "One free decaying amplitude refers to the selected forced curvature polarization. Other tensor modes and the kernel of L0 require their own state accounting.",
      "Exponential growth belongs to a perturbative coefficient; fixed nonzero perturbations eventually leave the uniformly small regime, so no nonlinear singularity deadline follows."
    ],
    "reseal_note": "Final review supersedes the earlier pending receipt. Formal second-order theorem accepted; all physical and all-orders ceilings retained."
  },
  {
    "reviewer": "fermion_response_native_review \u2014 independent native/source and geometric-domain specialist",
    "independent": true,
    "independence_statement": "No contribution to this wave\u2019s derivation, probe, Lean, report or selection. Earlier reviews of dependency artifacts do not constitute contribution to this new same-action scalaron interaction proof.",
    "accepted": true,
    "blockers": [],
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d",
      "tests/program-focus/scalaron_tensor_probe.py": "edfe99dfac801d9d307ebdf4d423e3c8dbf5b8f9db9f9091eeb0ce2288e5a3fe",
      "Lean/GUFormalization/ScalaronTensor.lean": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
      "lab/process/scalaron-tensor-certificates.json": "5fcb60ee1add6506fa1f367e13ff054e6c349fd77d50fb6b1c4ff20acb867527",
      "lab/process/wedge-scalaron-tensor-coupling.json#scientific_payload": "3daf45f827c7fd9e2beb07b34668175682f5e2658c173e93e5308306eb805e33"
    },
    "dependency_checks": [
      {
        "ref": "lab/sources/source-claim-register.yaml",
        "sha256": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
        "hash_match": true
      },
      {
        "ref": "GEOMETER-VS-PHYSICS-OBJECTS.md",
        "sha256": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
        "hash_match": true
      },
      {
        "ref": "lab/methods/source-native-comparator-routing.md",
        "sha256": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md",
        "sha256": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/localized-gravity-response-2026-11-28.md",
        "sha256": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/wedge-causal-source-response-2026-11-28.md",
        "sha256": "372b7f97034fe15be016368815fb49e6e54f3de7a74d2829d2613dc9b35a2688",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/wedge-future-branch-2026-11-28.md",
        "sha256": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/bet-cosmology-tensor-stability-2026-11-28.md",
        "sha256": "292c6a9f027fd1b0c570563bd72a160d414646bfee5d1abc25a4f8235f2c21b0",
        "hash_match": true
      },
      {
        "ref": "explorations/conditional-build/unimodular-lambda-and-scalar-2026-11-28.md",
        "sha256": "471a58179b2f6b8551a422256789b856f689b6fe80231a827a51daabfcbd9ea6",
        "hash_match": true
      }
    ],
    "checks": [
      "Independently checked the Legendre identity, positive-F conformal normalization, F0 and scalar potential curvature. The scalar is an existing metric degree of freedom, not an imported Higgs or matter action.",
      "Checked the same-action quadratic scalar stress, its on-shell covariant conservation, mean Hamiltonian/trace constraints, zero mean momentum, and the single-mode tracefree spatial average.",
      "Checked E_gravity=T/2 normalization, Einstein-Weyl b_E=0 algebraic trace, full curvature/metric reconstruction and the conserved Einstein-seed past extension. The cutoff is a mathematical extension, not physical source preparation.",
      "Checked the forced homogeneous tensor factor and positivity of Q, the growing residue for z0=zd0=0, and the quadratic future-bounded amplitude relation with surviving decaying tensor freedom.",
      "Checked that z is mean traceless linearized cosmological-Einstein curvature, not Weyl. The added zero-mean-Weyl countercontrol satisfies both W0=Wdot0=0 and the bounded graph; its scope is explicitly homogeneous.",
      "Checked nonzero second-order Weyl transport to Jordan frame: background and first-order Weyl vanish, so the leading Weyl coefficient is perturbative-gauge invariant; conformal transport supplies no quantum norm or physical detector.",
      "Checked the GR, exact Einstein, homogeneous FLRW and balanced-spatial-superposition controls. The exclusion is not every scalar profile or every tensor domain.",
      "Read probe, finite Lean statements and final scientific payload. Verified all five frozen hashes and nine dependency hashes; did not rerun heavy checks.",
      "Reseal: inspected final denominator-factorization tactics in zero_mean_weyl_graph; theorem statements unchanged. Other four payload hashes unchanged. Root targeted Lean exit0 for all11 lemmas matches final Lean hash3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d."
    ],
    "source_checks": [
      "SC-ACT-02 draft p45 eq9.8 and SC-ACT-05 p46 eq9.20 are source templates, not a selection of this reduced action or domain.",
      "SC-COS-50/51/52 concern the source one-form dark-energy proposal; the scalaron is not identified with it. SC-META-52 acknowledges a domain debt without supplying this constraint.",
      "Positive finite K95 reference and native indefinite metric contractions remain distinct from unregulated native volume, K77, and a positive physical Hilbert space.",
      "Geometer/physics T02, T03, T09, T11, T12, T15 and T16 boundaries are respected: no source-GU kill, physical quotient, full14D reduction theorem, empirical prediction or GR recovery is credited."
    ],
    "external_method_checks": [
      {
        "url": "https://arxiv.org/html/1002.4928v2",
        "checked": "Section2.3 positive-F conformal transformation; local normalization independently derived."
      },
      {
        "url": "https://arxiv.org/html/1101.1971v3",
        "checked": "Equation6 full constant-curvature linear metric operator; AdS domain/energy conclusions not transferred."
      },
      {
        "url": "https://arxiv.org/html/0806.1036v1",
        "checked": "Theorem3.2.11 normally hyperbolic Cauchy existence; noncompact future forcing handled by finite-slab uniqueness/gluing on R x T3."
      }
    ],
    "scope": [
      "Class-level conditional result for the declared leading positive-reference wedge metric family and periodic single scalar mode through second perturbative order.",
      "Mean tensor channel only. No all-spatial-mode or all-orders interacting state-domain proof, uniform finite-amplitude future existence, nonlinear singularity theorem or physical positivity conclusion.",
      "The future integral depends on the scalar\u2019s own determined evolution. It neither proves acausality nor itself introduces a new free choice; physical adoption of the restricted domain remains open.",
      "This review accepts the mathematical/source scope and records the root-owned targeted Lean pass. Other required T1 acceptance gates remain root-owned."
    ],
    "verification_limit": "Independent written review and hash binding; finite symbolic/Lean execution is root-owned. No owner files edited.",
    "targeted_lean_confirmation": {
      "exit_code": 0,
      "lemmas": 11,
      "command": "lake env lean -j1 /private/tmp/gu-scalar-tensor-20261128/Lean/GUFormalization/ScalaronTensor.lean",
      "sha256": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
      "warnings": "unnecessarySeqFocus stylistic only"
    }
  },
  {
    "reviewer": "fermion_response_hostile_review",
    "role": "independent hostile T1 reviewer",
    "independent": true,
    "contributed_to_result": false,
    "decision": "accepted",
    "accepted": true,
    "blockers": [],
    "basis_revision": "9a38c18d0d04190b1249a815acf8e4afbfd0b8c7",
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d",
      "tests/program-focus/scalaron_tensor_probe.py": "edfe99dfac801d9d307ebdf4d423e3c8dbf5b8f9db9f9091eeb0ce2288e5a3fe",
      "Lean/GUFormalization/ScalaronTensor.lean": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
      "lab/process/scalaron-tensor-certificates.json": "5fcb60ee1add6506fa1f367e13ff054e6c349fd77d50fb6b1c4ff20acb867527",
      "lab/process/wedge-scalaron-tensor-coupling.json#scientific_payload": "3daf45f827c7fd9e2beb07b34668175682f5e2658c173e93e5308306eb805e33"
    },
    "dependencies_verified": true,
    "dependencies": [
      {
        "ref": "lab/sources/source-claim-register.yaml",
        "sha256": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
        "verified": true
      },
      {
        "ref": "GEOMETER-VS-PHYSICS-OBJECTS.md",
        "sha256": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
        "verified": true
      },
      {
        "ref": "lab/methods/source-native-comparator-routing.md",
        "sha256": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md",
        "sha256": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/localized-gravity-response-2026-11-28.md",
        "sha256": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/wedge-causal-source-response-2026-11-28.md",
        "sha256": "372b7f97034fe15be016368815fb49e6e54f3de7a74d2829d2613dc9b35a2688",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/wedge-future-branch-2026-11-28.md",
        "sha256": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/bet-cosmology-tensor-stability-2026-11-28.md",
        "sha256": "292c6a9f027fd1b0c570563bd72a160d414646bfee5d1abc25a4f8235f2c21b0",
        "verified": true
      },
      {
        "ref": "explorations/conditional-build/unimodular-lambda-and-scalar-2026-11-28.md",
        "sha256": "471a58179b2f6b8551a422256789b856f689b6fe80231a827a51daabfcbd9ea6",
        "verified": true
      }
    ],
    "scope": "Internal mathematical acceptance of the same-action scalaron-to-mean-tensor interaction and quadratic data relation through second perturbative order on the declared de Sitter torus and positive-reference leading K95 wedge class. The sign-definite witness is the specified single real Fourier mode. Zero-data statements refer to z=S_mean^TF/e in the Einstein frame, not merely zero Weyl data.",
    "scientific_json": {
      "path": "lab/process/wedge-scalaron-tensor-coupling.json",
      "full_reviewed_sha256": "3bed36eba027f2ac83635ba7effff6996f96f1937db63eda8fac9cd096e3aa79",
      "scientific_payload_sha256": "3daf45f827c7fd9e2beb07b34668175682f5e2658c173e93e5308306eb805e33",
      "excluded_top_level_keys": [
        "status",
        "verification"
      ],
      "canonicalization": "json.dumps(payload,sort_keys=True,separators=(comma,colon)), default ensure_ascii=True, UTF-8"
    },
    "substantive_findings": [
      "Checked the Legendre rewrite and conformal normalization: g_E=(F/F0)g_J, psi=sqrt(3F0)*log(F/F0), and V=F0^2 U/F^2 give the declared kinetic coefficient and Vdd=-mu^2. The constant-coefficient four-dimensional Weyl-square density remains unchanged. This exposes an existing metric degree of freedom rather than inserting independent external matter.",
      "Verified the future-decaying scalar recurrence from the indicial exponent lambda=-3H-g. Denominators 4n(n+nu) are nonzero; factorial-type decay gives an entire series in the redshifting momentum variable with termwise derivatives on future half-lines. Its nonzero real solution yields Q>=0, Q not identically zero and the stated exp(-(8H+2g)t) decay.",
      "Derived the averaged scalar stress, conservation and nonzero traceless coefficient e*k^2*f^2/(6*a_scale^2). The standing wave has zero mean momentum, so the torus zero-mode momentum constraint is not omitted. Balanced multi-direction superpositions can cancel the mean, and are properly retained as outside the sign-definite single-mode witness.",
      "Checked the E_gravity=T/2 normalization against variation of logarithmic anisotropy u_i=e_i*chi. The gravity Euler term and anisotropic scalar stress give alpha*L0^2 chi-B*L0 chi=-k^2*f^2/(12*a_scale^2), with the correct GR control when alpha=0.",
      "Checked full-row recovery at b_E=0. Tracing the Einstein-Weyl operator gives rho=-tr(tau)/F0 algebraically; the trace/divergence defects obey homogeneous normally hyperbolic equations. De Donder recovery then produces a metric satisfying every tensor row. No division by a nonexistent scalar wave coefficient occurs.",
      "The conserved past extension is a mathematical existence construction, not scalar source preparation. On T3, H>0 allows the initial extrinsic-curvature trace to meet the Hamiltonian constraint; nonzero Fourier momentum constraints can be solved by the tracefree extrinsic curvature, and the mean momentum vanishes. Cutting off an Einstein seed q and taking G_L[cutoff*q] preserves conservation. Finite-slab hyperbolic uniqueness permits gluing for the unbounded future time interval.",
      "The zero-z-data Green solution has strictly negative growing coefficient -I/(r-s), with 0<I<infinity. Nodes or sign reversal of the scalar do not cancel the positive square integral. The result holds coefficient by coefficient in the stated positive moment cone and for every admitted nonzero single-mode k.",
      "The growing z mode has nonzero mean Weyl gain (r+H)/(2*(r+3H)). Because both background and first-order Weyl vanish, the second-order Weyl coefficient is invariant under perturbative diffeomorphisms. Conformal transport to the Jordan metric preserves this nonzero coefficient at the same order; no corresponding Jordan-frame gauge-invariance claim for S is needed.",
      "For general z data, future boundedness of the forced mean ODE is equivalent to z1-s*z0=I. The bounded formula was checked, including forcing slower or faster than exp(s t), and the resonant polynomial-times-exp(s t) case. A free decaying z amplitude remains. The lower-order L0 kernel supplies metric freedoms rather than another growing z obstruction.",
      "A future integral of this deterministic self-source is not by itself acausal: the first-order scalar future is fixed by its admitted initial data. Conversely, no local causal implementation, robustness to independently varied sources, or higher-order/nonzero-mode domain closure has been proved.",
      "The new exact countercontrol prevents replacing zero-z data with zero initial mean Weyl data. Setting z0=I/(r+2H), z1=-H*z0 and chi_prime0=z0/(2H) lies on the bounded graph and gives mean W=Wdot=0 initially. It concerns only the homogeneous polarization, not every spatial Weyl component.",
      "Inspected all eleven finite Lean lemmas and the final probe additions. They establish the finite algebra/sign cores only; the constraint, series and Green arguments are written mathematics. Verified all five final artifact/payload hashes and all nine dependency pins."
    ],
    "corrections_resolved": [
      "Headline, kill condition and section 5 now explicitly identify z as the mean traceless linearized cosmological-Einstein curvature variable, avoiding the false inference from zero initial Weyl data.",
      "Added and inspected the bounded zero-mean-Weyl-data countercontrol, including three exact checks and a finite Lean lemma.",
      "The report retains homogeneous scalar, exact Einstein and balanced-superposition controls and does not generalize the single-mode positive mean forcing to every scalar profile."
    ],
    "primary_method_checks": [
      {
        "url": "https://arxiv.org/html/1002.4928v2",
        "locus": "De Felice-Tsujikawa sections 2.2-2.3, equations 2.18-2.34",
        "finding": "Legendre equivalence, positive-F conformal chart, scalar normalization and potential/stress formula verified with the report normalization restored."
      },
      {
        "url": "https://arxiv.org/html/1101.1971v3",
        "locus": "Lu-Pope equations 4-9",
        "finding": "General constant-curvature linearized metric operator agrees after restoring F0 and choosing beta_E=-alpha/3. No AdS boundary or positivity result is transferred."
      },
      {
        "url": "https://arxiv.org/html/0806.1036v1",
        "locus": "Bar-Ginoux-Pfaffle Theorem 3.2.11",
        "finding": "Normally hyperbolic bundle Cauchy existence/uniqueness applies on the globally hyperbolic torus quotient. Smooth future forcing is handled by finite-slab cutoffs and uniqueness, not by claiming it is compact in time."
      }
    ],
    "validation_scope": {
      "root_reported_exact_controls": 45,
      "root_reported_replay": "PASS",
      "finite_lean_lemmas_inspected": 11,
      "lean_execution_status": "Root-confirmed final targeted single-thread Lean PASS: 11 lemmas, exit 0 at the frozen Lean hash. Reviewer inspected the result record; did not rerun Lean.",
      "reviewer_reran_tests": false,
      "reviewer_ran_heavy_jobs": false,
      "reviewer_edited_owner_files": false,
      "root_lean_result": {
        "path": "/private/tmp/gu-st-lean-result.json",
        "sha256": "5ac71458d5e09efdaa9cc8f1333fc825eea499275ab3457b4ab3f4e0fd87dbb5",
        "exit_code": 0,
        "lemmas": 11,
        "command": "lake env lean -j1 /private/tmp/gu-scalar-tensor-20261128/Lean/GUFormalization/ScalaronTensor.lean",
        "artifact_sha256": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
        "warnings": "unnecessarySeqFocus stylistic only"
      }
    },
    "limits": [
      "Acceptance is this independent mathematical review; final root-confirmed targeted Lean execution is recorded, and other independent T1 reviews remain separate requirements.",
      "Formal second-order extension on finite slabs is not nonlinear global existence, uniform perturbative smallness, or a singularity/disruption-time theorem.",
      "The forced homogeneous mean channel does not settle all nonzero output tensor modes, general scalar profiles, R3 normalizable packets or all-orders closure.",
      "No physical norm, detector response, causal local prescription, source-selected CW law, ghost clearance or physical state quotient is inferred.",
      "The repaired leading K95 coefficient class is not source GU, full14D dynamics, native K77 or all class C. The source adjoint one-form DE is not identified with the scalaron.",
      "The quadratic functional is determined by the admitted scalar state; it is neither an automatically new free parameter nor a proof that a physical selection rule is free of assumptions.",
      "Internal review only; no external certification, source/ledger verdict change, canon promotion or publication approval."
    ],
    "reseal": {
      "reason": "Final Lean proof tactic repair and root-confirmed targeted pass",
      "prior_lean_sha256": "4e37bfaa14e4c5581f409ca526e25a34fc2568a62be3b0c1e702fa47c1cc84f7",
      "new_lean_sha256": "3439dd58a23340c7ba52ae66caec9cbbb69edbfbe3b1316f17755c7fa36ace6d",
      "verification": "Reconstructed the prior file by replacing only the final zero_mean_weyl_graph proof body; its SHA256 exactly matches the previously accepted file. Theorem statements and all other files/science payload are unchanged. New proof uses explicit nonzero denominators and mul_div_cancel_right\u2080.",
      "result": "Accepted scope and no-blocker decision unchanged."
    }
  }
]
```
