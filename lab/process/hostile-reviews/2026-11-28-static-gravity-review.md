# Static gravity internal T1 review

Two independent noncontributing specialists and a hostile reviewer accepted the final five hashes and nine dependency pins. Root executed50exactcontrols and deterministicreplay;12finiteLeanlemmas passed a targeted single-threadcheck. Local gauge/elliptic/parametrix and distributional arguments remain independently reviewed prose, not full proof-assistant certification. No external expert acceptance or publication claim.

The accepted result is conditional on the nondegenerate reduced metric class, ordinary conserved source and declared metric/readout. Punctured Einstein vacuum exteriors and finite-source1/r terms remain explicit countercontrols. Local symbol slip is not measuredPPN; no global static existence, finite-radius empirical exclusion, nonlinear screening verdict or sourceGU falsification is established.

```json
[
  {
    "reviewer": "static_gravity_review_math",
    "role": "Independent noncontributing Tier-1 mathematical specialist",
    "independent": true,
    "accepted": true,
    "blockers": [],
    "basis_revision": "44301c23dee1536b63d6a99cddc18a5664ae93f7",
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-static-gravity-2026-11-28.md": "777c588c3be2f4bc09df8721bd95333b216b56d938188f6e94cd346f0dbcb276",
      "tests/program-focus/static_gravity_probe.py": "f07be202f12c56c9fb75aa808fdf01ce4cc34ff83fbd15ca94792e97e2f67f4c",
      "Lean/GUFormalization/StaticGravity.lean": "ff7249718f625c7da6c343c3de1cf1828a8829f8677b6d4b3399562efa44fc6f",
      "lab/process/static-gravity-certificates.json": "24bd93f5f4e30d8dc90a487d3f65e57c242933563ddca84c47462e4394bf9b01",
      "lab/process/wedge-static-gravity.json#scientific_payload": "795f6c66c89ad195364ec31a5528566af7c47af15ed161d96dc59a7fcf346a53"
    },
    "dependencies_checked": [
      {
        "ref": "lab/sources/source-claim-register.yaml",
        "sha256": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
        "hash_matches": true
      },
      {
        "ref": "GEOMETER-VS-PHYSICS-OBJECTS.md",
        "sha256": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
        "hash_matches": true
      },
      {
        "ref": "lab/methods/source-native-comparator-routing.md",
        "sha256": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md",
        "sha256": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/localized-gravity-response-2026-11-28.md",
        "sha256": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/wedge-eft-control-2026-11-28.md",
        "sha256": "b975c7d8a7d09df08140619b92ebf41e713fb71018c96460f0da4cc864c0735c",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/wedge-observable-bridge-2026-11-28.md",
        "sha256": "23526fafeec50c4652d6c189797ba2364173ef1e4949770d734688d0d0b2ad97",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/wedge-future-branch-2026-11-28.md",
        "sha256": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
        "hash_matches": true
      },
      {
        "ref": "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md",
        "sha256": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d",
        "hash_matches": true
      }
    ],
    "findings": [
      {
        "topic": "Curved full operator and source decomposition",
        "result": "accepted",
        "detail": "Independently restored A in Lu-Pope equation (6): B=A+2 Lambda(alpha+4 beta)=A+66 alpha K. For h=phi g, R_L=-3(box+4K)phi and S=D phi. The constant-curvature Hessian commutator gives (box-2K)D phi=D(box+6K)phi-6K g(box+4K)phi; substituting into the full operator yields D(A-17 alpha box)phi. div D=0 and tr D=3(box+4K), so subtracting D zeta yields a conserved traceless source. The TT coefficient and minus-two inverse normalization agree with S=-(box-2K)h_TT/2. The scalar partial fraction denominator F0=A+68 alpha K and tensor denominator B are correct. Compatible inverse domains remain expressly required; the box+4K decomposition factor is not asserted as an independent physical pole.",
        "source": "https://arxiv.org/html/1101.1971v3"
      },
      {
        "topic": "Complete static principal rows",
        "result": "accepted",
        "detail": "Independently checked the flat local scalar curvature, 00 Einstein row and spatial Hessian-minus-Laplacian row with signature (-+++). Their fourth-order scalar matrix has determinant -4 alpha(alpha+3 beta). Solving gives (3 alpha+8 beta)/(4 alpha(alpha+3 beta)) and (alpha+4 beta)/(4 alpha(alpha+3 beta)); at beta=5 alpha/2 these are 23/(34 alpha),11/(34 alpha). Their sum is 1/alpha. The directional finite probe is legitimate by local rotation invariance, includes transverse spatial and vanishing longitudinal/off-diagonal rows, and does not claim a global de Sitter Fourier multiplier."
      },
      {
        "topic": "Point source, contact terms and signs",
        "result": "accepted",
        "detail": "Delta(1/r)=-4 pi delta and Delta squared r=-8 pi delta give the stated negative cusp coefficients for positive alpha,kappa,M. In a spherical smooth completion the derivative of the smooth part is O(r), leaving a positive outward acceleration limit. The nonzero principal determinant forces both Newton coefficients to vanish if second-derivative delta contacts are forbidden. The trace of the GR-like pair is -8 pi A g M delta+16 pi(alpha+3 beta)g M Delta delta. An Einstein vacuum exterior on the punctured domain is thus a valid countercontrol and cannot be promoted to an ordinary distributional point-source completion."
      },
      {
        "topic": "Local elliptic theorem",
        "result": "accepted within stated hypotheses",
        "detail": "The stationary de Donder principal operator in (8a) has trace -(alpha+3 beta)Delta squared tr h; zero output at nonzero spatial covector first forces trace zero and then h zero. It is elliptic locally where the static lapse is nonzero. Standard local elliptic regularity for an assumed distributional solution gives H^(5/2-epsilon) from a three-dimensional delta source, hence bounded Holder representatives of every exponent less than one. The local parametrix has degree-one leading kernel and higher conormal terms whose first radial derivative is o(1); homogeneous distributional differences are smooth in the fixed regular gauge. This supports the local cusp and invariant tidal discriminator, not global static existence, horizon regularity or a retarded late-time limit. This PDE reasoning was reviewed as prose and is not certified by the finite tests or Lean."
      },
      {
        "topic": "Finite sources and conserved support",
        "result": "accepted",
        "detail": "The angular mean of |x-y| for r>|y| is exactly r+|y| squared/(3r), so the exterior principal convolution retains a finite-size 1/r term. With I2<=M R squared and r>R its derivative M-I2/(3r squared) is positive. Differentiating N p=integral from s to R of N prime rho gives the stated hydrostatic conservation equation; the negative supporting pressure is order H squared R squared for a scaled bounded profile and vanishes in the monopole limit. The report correctly excludes arbitrary boundary completions and nonlinear stellar matching from this formula."
      },
      {
        "topic": "Flat calibration and coefficient scales",
        "result": "accepted",
        "detail": "The displayed flat residues have canceling 1/q leading coefficients and reproduce the principal 1/q squared inverse with the stated source sign. GR alpha=beta=0 instead has Phi=Psi=-kappa M/(8 pi A r). The healthy-mass comparator, opposite-source-sign mutation, and removed tensor residue expose the intended convention/tensor mistakes. From A/alpha=-99 m1/(2m0) and H squared=235 m2/(264 m1), the ratio |A/alpha|/H squared is 13068 u/235. Consequently B and F0 are positive throughout 0<u<=1, and no parametrically wide Einstein-led subhorizon window follows by moment tuning. This is no numerical physical cutoff.",
        "source": "https://arxiv.org/html/2012.06254v2"
      },
      {
        "topic": "Controls and formalization ceiling",
        "result": "accepted with explicit limits",
        "detail": "Read all 50 finite checks and all 12 Lean theorem statements. Several named checks, including decomposition trace and GR-like trace contact, verify final algebraic identities rather than reconstructing covariant geometry or distribution theory. Independent reasoning above checks those missing mathematical links. The finite Lean file proves arithmetic, inequalities, row inversions and contact coefficient nondegeneracy only. No local tests or heavy jobs were run by this reviewer. Inspected the lead-produced /private/tmp/gu-sg-lean-result.json: exit code 0, 12 lemmas, and the exact final ff7249718f625c7da6c343c3de1cf1828a8829f8677b6d4b3399562efa44fc6f hash. Remaining required reviewers and native checks belong to lead integration."
      },
      {
        "topic": "Source and physical inference boundaries",
        "result": "accepted",
        "detail": "The frozen report retains the positive finite-reference K95 coefficient owner, divergent unregulated native integral, and unproved K77/source transfer. SC-ACT-01/02/05 and SC-GEO-07 supply printed action/observation grammar, not the selected reduced matter and clock coupling. SC-COS-50/51/52 retain the ad-valued one-form dark-energy object, which is not the curvature scalaron. The report does not turn principal slip 11/23 into measured PPN gamma, raw real-space potential ratios, finite-distance exclusion, or a source-GU verdict. Critical/degenerate coefficients, nonlinear screening, finite cores, changed source/domain and higher-order reduction remain distinct survivors."
      }
    ],
    "scope": {
      "reviewed": "Frozen report, scientific JSON payload excluding status/verification, finite certificate, probe source and final Lean source; nine dependency pins and relevant dependency mathematics/source boundaries.",
      "acceptance": "Scoped mathematical acceptance of the conditional reduced-class result. No contribution to owner implementation and no owner edits.",
      "not_certified": [
        "Global de Sitter static existence or a selected Green prescription",
        "Full formal proof of elliptic regularity or source distributions",
        "Physical matter admission, minimal coupling, measured Newton normalization, or high-momentum validity of the leading reduction",
        "K77/native unregulated integral or source-GU conclusions",
        "Root test/Lean execution or complete Tier-1 integration"
      ]
    }
  },
  {
    "reviewer": "static_gravity_review_pde: independent noncontributing native/PDE specialist",
    "independent": true,
    "accepted": true,
    "blockers": [],
    "basis_revision": "44301c23dee1536b63d6a99cddc18a5664ae93f7",
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-static-gravity-2026-11-28.md": "777c588c3be2f4bc09df8721bd95333b216b56d938188f6e94cd346f0dbcb276",
      "tests/program-focus/static_gravity_probe.py": "f07be202f12c56c9fb75aa808fdf01ce4cc34ff83fbd15ca94792e97e2f67f4c",
      "Lean/GUFormalization/StaticGravity.lean": "ff7249718f625c7da6c343c3de1cf1828a8829f8677b6d4b3399562efa44fc6f",
      "lab/process/static-gravity-certificates.json": "24bd93f5f4e30d8dc90a487d3f65e57c242933563ddca84c47462e4394bf9b01",
      "lab/process/wedge-static-gravity.json#scientific_payload": "795f6c66c89ad195364ec31a5528566af7c47af15ed161d96dc59a7fcf346a53"
    },
    "dependencies_checked": {
      "lab/sources/source-claim-register.yaml": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
      "GEOMETER-VS-PHYSICS-OBJECTS.md": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
      "lab/methods/source-native-comparator-routing.md": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
      "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
      "explorations/conditional-build/localized-gravity-response-2026-11-28.md": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
      "explorations/conditional-build/wedge-eft-control-2026-11-28.md": "b975c7d8a7d09df08140619b92ebf41e713fb71018c96460f0da4cc864c0735c",
      "explorations/conditional-build/wedge-observable-bridge-2026-11-28.md": "23526fafeec50c4652d6c189797ba2364173ef1e4949770d734688d0d0b2ad97",
      "explorations/conditional-build/wedge-future-branch-2026-11-28.md": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
      "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d"
    },
    "scope": "Acceptance of the written local a priori stationary distributional theorem, full-row principal source response, source matching obstruction, principal finite-body convolution, and stated conditional interpretation. This is internal specialist review, not external expert certification or a formalization of the PDE argument.",
    "findings": [
      {
        "topic": "Curved operator and all metric rows",
        "assessment": "Accepted. Restoring A in the constant-curvature linearized identity gives B=A+2Lambda(alpha+4beta)=A+66alpha K. The trace and conformal/TT actions in equations (1)-(3) agree. D has zero divergence and trace 3(box+4K), so the TT/conformal source split is compatible only with the jointly chosen inverse/domain already required by the report. The decomposition is not asserted as a globally selected static Green function."
      },
      {
        "topic": "Stationary ellipticity",
        "assessment": "Accepted by direct symbol reasoning, independently of the certificate. In de Donder gauge Ric_L has principal part -Delta h/2 and R_L=-Delta tr(h)/2. Substitution gives (8a); tracing yields -(alpha+3beta)|xi|^4 tr(h). A null output at xi nonzero therefore forces tr(h)=0 and then h=0 because alpha is nonzero. This is ellipticity of the gauge-reduced system, not positivity or Lorentzian hyperbolicity. Local stationary gauge fixing is elliptic while the static lapse is nonzero. The conclusion is local near the central geodesic and does not extend through the static horizon."
      },
      {
        "topic": "Distributional regularity and parametrix",
        "assessment": "Accepted. A spatial delta belongs locally to H^(-3/2-epsilon), and an elliptic order-four parametrix gives H^(5/2-epsilon) regularity in the fixed gauge, hence a bounded Holder representative with each exponent below one. The leading inverse symbol is order -4 in dimension three. For the scalar potentials its isotropic kernel is -r/(8pi) times the inverse-row coefficients. Lower classical symbol terms yield at worst r^2 log(r) after smooth terms are separated; their first and second derivative orders are respectively o(1) and o(1/r). Differences of full distributional solutions with the same ordinary source are smooth after gauge fixing by elliptic regularity. This proves the written asymptotic rather than merely inferring it from finite algebra."
      },
      {
        "topic": "Force and invariant tide",
        "assessment": "Accepted within the declared matter dictionary and regular stationary scalar representation. The two full scalar principal rows give coefficients 23/(34alpha) and 11/(34alpha); Delta^2 r=-8pi delta gives the stated negative cusp coefficients. In a spherical smooth completion the smooth radial derivative is O(r), so the source-determined acceleration tends to the stated positive outward constant. The leading Hessian is C_Phi(delta_ij-n_i n_j)/r. Linearization of Riem-K(g wedge g) is gauge invariant because its background vanishes, preventing a singular-coordinate Newton pole from changing the physical tidal statement. Bounded potential is not bounded curvature."
      },
      {
        "topic": "Ordinary monopole versus punctured vacuum",
        "assessment": "Accepted. A Newton 1/r pair contributes order-two derivatives of delta to the fourth-order rows. Their coefficient matrix has determinant -4alpha(alpha+3beta), so no nonzero pair can match an ordinary mass delta alone. The lower-order terms cannot cancel the highest contact order. An Einstein Schwarzschild-de Sitter exterior only solves the punctured problem; its minimal distributional extension has the additional contacts in (10). The report preserves material interiors, excision, changed contact sources and nonlinear completion as different problems."
      },
      {
        "topic": "Finite-body source and conservation",
        "assessment": "Accepted at its stated principal-kernel level. The angular average for r greater than source radius is exactly r+s^2/(3r), giving Mr+I2/(3r) and derivative M-I2/(3r^2)>0 for positive density and I2<=MR^2. Thus a finite-size 1/r term survives and is not wrongly excluded. For the curved static source, (Np)prime=-Nprime rho gives pprime=-(rho+p)Nprime/N and p(R)=0. A smooth radial density gives smooth supporting tension, with stress support inside the radius-R ball. Under fixed-mass scaled profiles the integrated pressure is O(M H^2 R^2), so it vanishes in the monopole distributional limit. This does not prove uniform control of the solution family or of boundary data, as the report explicitly states."
      },
      {
        "topic": "Uniformity and scale limits",
        "assessment": "Accepted with the report limitations. The moment cone bounds M_quad^2/H^2 by 13068/235 and leaves B,F0 strictly positive. It prevents a parametrically broad intermediate Einstein window within this linked coefficient class. It supplies neither a finite-k experimental error threshold nor validity of the leading reduction at high k. The fourth-order point theorem is for fixed nondegenerate coefficients; it cannot be continued through alpha=0, alpha+3beta=0, or through arbitrary shrinking-body boundary data. Static and late-time causal limits are distinct."
      },
      {
        "topic": "Native/source inference",
        "assessment": "Accepted as conditional K95 finite-positive-reference evidence. The register supplies action/observation grammar and the adjoint one-form dark-energy proposal; it does not choose this reduced four-metric action, minimal matter/clock coupling or short-scale domain. No K77 native-volume transfer, quantum positivity, all-class-C/source-GU falsification or empirical PPN inference is made. The ratios 11/23 and 17/23 are principal susceptibility ratios, not raw potential ratios or measured gamma. Prior future-bounded FLRW and quadratic tensor graphs remain scoped survivors and do not supply arbitrary static matter response."
      },
      {
        "topic": "Reproducibility seam",
        "assessment": "Read the probe and all 12 Lean theorem statements/proofs. They certify finite rows, signs, ratios, contacts and moment algebra; they do not formalize the elliptic/distributional argument. I did not rerun tests or Lean or perform heavy verification jobs. The lead reported a serial successful final Lean check; this review independently confirms all five frozen content digests and all nine dependency digests. No candidate files were edited."
      }
    ],
    "external_primary_sources_checked": [
      {
        "url": "https://arxiv.org/html/1101.1971v3",
        "use": "Equation (6) and definitions (7)-(9) confirm the constant-curvature linearized identity; no AdS stability or gauge specialization transferred."
      },
      {
        "url": "https://arxiv.org/html/2012.06254v2",
        "use": "Flat weak-field higher-derivative source/propagator convention and finite-potential versus singular-curvature distinction only; no quantum completion imported."
      }
    ],
    "required_revisions": [],
    "nonblocking_limits": [
      "No local or global static existence theorem is claimed; the monopole result is a priori for an admitted distributional solution.",
      "No uniform finite-body, horizon, finite-distance error, nonlinear-screening or empirical correspondence theorem is supplied.",
      "The physical source/reduction/domain bridge is unproved and remains the decisive inference ceiling."
    ]
  },
  {
    "reviewer": "static_gravity_review_hostile",
    "role": "Independent noncontributing hostile T1 review",
    "independent": true,
    "contributing": false,
    "accepted": true,
    "blockers": [],
    "basis_revision": "44301c23dee1536b63d6a99cddc18a5664ae93f7",
    "reviewed_hashes": {
      "explorations/conditional-build/wedge-static-gravity-2026-11-28.md": "777c588c3be2f4bc09df8721bd95333b216b56d938188f6e94cd346f0dbcb276",
      "tests/program-focus/static_gravity_probe.py": "f07be202f12c56c9fb75aa808fdf01ce4cc34ff83fbd15ca94792e97e2f67f4c",
      "Lean/GUFormalization/StaticGravity.lean": "ff7249718f625c7da6c343c3de1cf1828a8829f8677b6d4b3399562efa44fc6f",
      "lab/process/static-gravity-certificates.json": "24bd93f5f4e30d8dc90a487d3f65e57c242933563ddca84c47462e4394bf9b01",
      "lab/process/wedge-static-gravity.json#scientific_payload": "795f6c66c89ad195364ec31a5528566af7c47af15ed161d96dc59a7fcf346a53"
    },
    "dependencies_checked": [
      {
        "ref": "lab/sources/source-claim-register.yaml",
        "sha256": "dc3ae173b4cc0eb2a0e343e3d92d5f110b8e4f6eef3e2852a1e897ab4371ade6",
        "hash_verified": true,
        "content_checked": "Checked SC-GEO-07, SC-ACT-01/02/05 and SC-COS-50/51/52. These supply observation/action grammar and a distinct ad-valued one-form DE object; they do not select this reduced metric action or minimal physical current."
      },
      {
        "ref": "GEOMETER-VS-PHYSICS-OBJECTS.md",
        "sha256": "eb085d6f89b7f5b49f4f330ea73e4969b6688349ee5046f85c2c754864851bd4",
        "hash_verified": true,
        "content_checked": "Checked T02/T03/T07/T09/T10/T11/T12/T15/T16 boundaries: K95 versus K77, three traces, action ownership, gauge/domain, positivity and calibration."
      },
      {
        "ref": "lab/methods/source-native-comparator-routing.md",
        "sha256": "8f2c47bc7d6d576da45895cb435f2124e47de30949890337a183e7ca66ec2c3a",
        "hash_verified": true,
        "content_checked": "Checked the six-item bridge burden and the withdrawal of a scalar interpretation of an observed ad-valued one-form. Candidate preserves conditional source status."
      },
      {
        "ref": "explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md",
        "sha256": "53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a",
        "hash_verified": true,
        "content_checked": "Checked inherited constant-moment coefficient family, moving covariant reference, conformal support, moment cone and distinct fixed-regulator variation. Native unregulated fibre integral is not silently replaced by a finite source-selected integral."
      },
      {
        "ref": "explorations/conditional-build/localized-gravity-response-2026-11-28.md",
        "sha256": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
        "hash_verified": true,
        "content_checked": "Checked full constant-curvature metric operator and its conserved-source conventions; prior causal instability is reused, not counted as a new result."
      },
      {
        "ref": "explorations/conditional-build/wedge-eft-control-2026-11-28.md",
        "sha256": "b975c7d8a7d09df08140619b92ebf41e713fb71018c96460f0da4cc864c0735c",
        "hash_verified": true,
        "content_checked": "Checked M_quad/H and scalar-scale identities. Temporal derivative-expansion failure is not a UV cutoff; independent-Lambda and slow particular-branch qualifications remain."
      },
      {
        "ref": "explorations/conditional-build/wedge-observable-bridge-2026-11-28.md",
        "sha256": "23526fafeec50c4652d6c189797ba2364173ef1e4949770d734688d0d0b2ad97",
        "hash_verified": true,
        "content_checked": "Checked declared Jordan matter/light metric, kappa, P and F distinctions. Existing reconstructed observed K77 stress is not asserted absent, but its identification with this K95 current remains unproved."
      },
      {
        "ref": "explorations/conditional-build/wedge-future-branch-2026-11-28.md",
        "sha256": "dd866973e7f1097544552848d15a7c4cfcb46b2cc0851e37e27a786cc2851fd6",
        "hash_verified": true,
        "content_checked": "Checked future-local state selection and source/current ceilings. A future-bounded homogeneous state rule is not a stationary response prescription for arbitrary matter."
      },
      {
        "ref": "explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md",
        "sha256": "08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d",
        "hash_verified": true,
        "content_checked": "Checked Einstein metric control and retained quadratic mean-tensor graph. Neither supplies a distributional ordinary point-source completion; neither is excluded by this local theorem."
      }
    ],
    "question_framing": {
      "accepted": true,
      "reason": "The candidate asks a concrete new correspondence question about an already-owned structural coefficient family: the full linear metric response to a conserved ordinary minimal source. It does not redescribe the old scalar/tensor instability as new credit. The negative result binds uniform arbitrarily-short-distance inverse-square correspondence within the full fourth-order reduced problem. It does not convert that mathematical benchmark into a source-required GU obligation, an all-C exclusion, or an observational bound.",
      "weakest_unproved_physical_link": "The same-owner physical matter/current/clock identification and the domain on which the leading finite-reference reduction remains valid."
    },
    "findings": [
      {
        "topic": "Full equation and static symbol",
        "severity": "pass",
        "finding": "The manuscript restores the general constant-curvature equation before specialization. In the local static normal frame its two source/scalar rows have determinant -4*alpha*(alpha+3*beta). With beta=5*alpha/2 they give Phi_hat=23*kappa*rho/(34*alpha*k^4) and Psi_hat=11*kappa*rho/(34*alpha*k^4). Source-sign and pure-Einstein controls have the stated normalization. The flat expression is expressly a comparator on its own flat background."
      },
      {
        "topic": "Gauge, ellipticity and parametrix",
        "severity": "pass",
        "finding": "The de Donder principal trace forces tr(h)=0 in the homogeneous symbol kernel when alpha+3*beta is nonzero; the remaining rows then force h=0 when alpha is nonzero. Stationary local gauge fixing has elliptic spatial principal part where lapse is positive. Thus the asserted local elliptic regularity and parametrix argument is applicable to the gauge-fixed distributional problem. A delta source gives H^(5/2-epsilon)_loc and bounded representatives. The degree-one leading kernel and subleading differentiated remainder fix the cusp; smooth homogeneous additions cannot change it. This is an a priori local statement and supplies no horizon/global existence theorem."
      },
      {
        "topic": "Source contacts and punctured Einstein counterexample",
        "severity": "pass",
        "finding": "I attempted the Schwarzschild-de Sitter counterexample. Its 1/r field solves the punctured vacuum problem, but extending an ordinary Newton pair through the origin generates second derivatives of delta in the fourth-order rows. The same invertible coefficient matrix forces both Newton coefficients to zero if such contacts are forbidden. Curvature and Einstein lower-order terms cannot cancel that highest distributional order. Excised boundaries and separately matched material/nonminimal interiors remain distinct surviving problems."
      },
      {
        "topic": "Cusp, force sign and invariant curvature",
        "severity": "pass",
        "finding": "Delta^2 r=-8*pi*delta_3 yields C_Phi=-23*kappa*M/(272*pi*alpha). Rotation invariance makes the smooth completion derivative O(r), leaving the outward positive limiting acceleration for alpha,kappa,M>0. Without spherical completion a smooth external acceleration may be present, so the spherical qualification is essential and present. The linearized Riemann-minus-background tensor prevents a singular-coordinate Newton-pole counterexample. Curvature still diverges as 1/r: bounded metric potentials are not a nonsingular center."
      },
      {
        "topic": "Finite material body",
        "severity": "pass",
        "finding": "The angular average of the principal kernel is r+y^2/(3r), giving M*r+I2/(3r). The finite-size 1/r term is explicitly retained, with I2<=M*R^2. The derivative remains positive for r>R. The supporting pressure formula differentiates to p_prime=-(rho+p)*N_prime/N and has the stated small-body scaling. These are principal-kernel and conserving-source controls, not an exterior matching theorem or uniform bound on arbitrary smooth boundary data."
      },
      {
        "topic": "Boundary/state prescriptions",
        "severity": "pass",
        "finding": "A different global inverse can add a local smooth homogeneous response, but cannot change the local fundamental singularity while preserving the same elliptic equation and source. The decomposition inverses are required to share a compatible prescription; box+4K is not promoted to an independent physical pole. Static response is correctly distinguished from the late-time limit of a switched source in a tachyonic system. Prior future-bounded and coupled scalar-tensor graph survivors remain within their original scope."
      },
      {
        "topic": "Scale, nonlinear and cutoff limits",
        "severity": "pass",
        "finding": "The moment identities bound M_quad^2/H^2 by 13068/235 and keep B,F0 positive for the positive-reference family. They prevent parametric H<<k<<M_quad separation, but provide neither a quantitative experimental high-k error nor physical UV validity. The manuscript preserves nonlinear screening, finite-core matching, higher-order terms, changed domains and changed source coupling. The point-source r->0 argument must not be promoted to uniform validity of the nonlinear parent system."
      },
      {
        "topic": "Light response and source ontology",
        "severity": "pass",
        "finding": "11/23 and 17/23 are principal response ratios under the declared minimal metric/readout, not measured PPN gamma, a raw real-space potential ratio or a deflection angle. Kappa is stress normalization rather than kappa1; P, B and F0 are not equated to measured G. Source ad-valued one-form DE remains distinct from the curvature scalaron. K95 finite-reference coefficients are not transferred to K77 or to the divergent native unregulated integral."
      },
      {
        "topic": "Certificate strength",
        "severity": "scope_note",
        "finding": "Inspected the complete 50-check probe and the 12 finite Lean statements. Some named controls are simple finite consistency assertions; their count is not 50 independent physical/PDE proofs. In particular the GR-cusp test is a sign check, while the separate GR row controls and written order-of-limits argument carry its physical distinction. The manuscript states the finite/PDE boundary accurately. I did not rerun heavy checks; the lead supplied successful exact replay and a hash-bound exit-zero Lean receipt."
      }
    ],
    "scope": [
      "Accepted only for the stated nondegenerate constant-moment leading K95 reduced metric family, de Sitter background, ordinary conserved minimal central monopole, and local full linear distributional equation without derivative contact stresses.",
      "No all-GU, all-GU*, all-C, source-level, measured PPN, solar-system or DESI exclusion.",
      "No global static Green function, causal late-time static limit, nonlinear completion, physical source selection, quantum positivity or physical UV cutoff is certified.",
      "Pure Einstein, degenerate quadratic coefficients, finite interiors/excised domains, changed current/readout and higher-order or nonlinear repairs retain their stated burdens."
    ],
    "external_sources_checked": [
      {
        "url": "https://arxiv.org/html/1101.1971v3",
        "use": "Checked equation 6 directly: the constant-curvature differential identity matches after restoring A. No AdS specialization or boundary conclusion imported."
      },
      {
        "url": "https://arxiv.org/html/2012.06254v2",
        "use": "Checked equations 6-17 and the classical small-r discussion as flat projector/potential controls; author conventions are different and are not silently substituted."
      },
      {
        "url": "https://arxiv.org/abs/2212.08052",
        "use": "Checked that the de Sitter potential uses nonminimally coupled scalar scattering and an adiabatic prescription, confirming it is a distinct source/domain problem."
      }
    ],
    "validation": {
      "file_hashes": "All four frozen file-byte hashes verified, including final tactic-only Lean repair.",
      "scientific_payload": "Recomputed SHA256 of sorted compact JSON excluding status and verification; matches the fifth frozen hash.",
      "dependency_hashes": "All nine dependency hashes match.",
      "certificate_binding": "Certificate JSON equals evidence verification.controls; inspected all 50 assertion bodies.",
      "lean": "Inspected all 12 theorem statements and final receipt /private/tmp/gu-sg-lean-result.json; exit 0 at the final frozen Lean hash. No local heavy job executed by reviewer.",
      "owner_edits": false
    }
  }
]
```
