# Localized gravity internal T1 review

Two independent noncontributing specialists and one hostile reviewer accepted the final report, exact probe, finite Lean module, certificate and scientific payload. Three material scouts were not acceptance reviewers. Root ran74exact controls and8finite Lean kernels. General geometric/PDE proof remains written and reviewed, not wholly formalized.

Corrections before acceptance: class frontmatter explicitly says linearized; scientific payload says future-source-independent response (equal past sources give equal past rho,S), correcting ambiguous past-independent wording. No mathematical change or new physical claim. The source stress/quotient and full14D bridge remain conditional.

## Frozen artifacts

- explorations/conditional-build/localized-gravity-response-2026-11-28.md: `aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe`
- tests/program-focus/localized_gravity_response_probe.py: `17e00c54ae9dd99fce7a1b293091dc162b39ddabbb77470a01bfaa98a48a8246`
- Lean/GUFormalization/LocalizedGravityResponse.lean: `1b502ebb98aa0864339816d34702cbde12a7f7c4d9ce6d4537d92fdb801f0cba`
- lab/process/localized-gravity-response-certificates.json: `5c9b7453ec9de0a77ce294858fd16ce1f87840f15cd2ce578d3957d3bccc6bf2`
- lab/process/localized-gravity-response.json#scientific_payload: `1e53f15e39af0a4bdf8f2c2eb462102ace06cd53ddf02ebcdca0d81f1b8af2b8`

## grading_review_b: independent mathematical/PDE specialist

```json
{
  "reviewer": "grading_review_b: independent mathematical/PDE specialist",
  "independent": true,
  "accepted": true,
  "blockers": [],
  "artifact_hashes": {
    "explorations/conditional-build/localized-gravity-response-2026-11-28.md": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
    "tests/program-focus/localized_gravity_response_probe.py": "17e00c54ae9dd99fce7a1b293091dc162b39ddabbb77470a01bfaa98a48a8246",
    "Lean/GUFormalization/LocalizedGravityResponse.lean": "1b502ebb98aa0864339816d34702cbde12a7f7c4d9ce6d4537d92fdb801f0cba",
    "lab/process/localized-gravity-response-certificates.json": "5c9b7453ec9de0a77ce294858fd16ce1f87840f15cd2ce578d3957d3bccc6bf2",
    "lab/process/localized-gravity-response.json#scientific_payload": "1e53f15e39af0a4bdf8f2c2eb462102ace06cd53ddf02ebcdca0d81f1b8af2b8"
  },
  "scope": "Internal T1 acceptance of the localized causal-response exclusion for fixed linearized real quadratic metric equations with alpha nonzero, beta=5alpha/2, an expanding flat de Sitter stationary background, smooth full-equation responses, all declared compact conserved diagnostic sources, past equality of full curvature pair rho,S, and future uniform bounds on rho and orthonormal S. This does not establish source-GU applicability, physical source preparation, nonlinear fate, quantum positivity or a physical state quotient.",
  "checks": [
    "Reviewed final report, full exact probe, eight finite Lean kernels, certificate results and canonical scientific evidence payload. All five manifest entries match independently recomputed SHA256 values.",
    "Checked the full constant-curvature metric row against Lu-Pope equation 6 before its scalar-removing specialization. Restoring A gives the stated B and trace equation; no AdS boundary or stability conclusion transfers.",
    "The scalar-to-S construction closes all compatibility conditions: tracing gives a homogeneous wave equation for tr(S)+rho; the constant-curvature divergence commutator gives [alpha(box+3K)+B]div(S)=0 after trace propagation. Zero past data therefore enforce both constraints.",
    "The trace-reversed reconstruction operator has divergence (box+3K)div(bar h). Its zero-past solution is in de Donder gauge, where its minus half is the cosmological Einstein variation. Thus G_L[h]=S and delta R[h]=rho, establishing full metric recovery without a critical-mass or residue denominator.",
    "The normally hyperbolic Cauchy theorem applies on the globally hyperbolic flat de Sitter patch. Subsequent smooth forcing can be cut off beyond each finite slab and glued by uniqueness. Supports compose inside the original causal future and remain inside the stated fixed finite comoving ball.",
    "Independently recomputed the lapse seed variation: rho_k=3H(f_dot+4Hf)chi+a^-2 f Delta chi. The Einstein-seed source is compact and conserved; its weighted source integral has factor 3H(r+4H), which is nonzero for every positive scalar exponent. At the critical locus the growing coefficient remains nonzero while the decaying coefficient vanishes.",
    "The old critical improvement-source cancellation remains valid. It does not cover the new Einstein-seed source family; no previously correct calculation is silently withdrawn.",
    "The compact TT differential extractor has derivative order four. Its lower moments vanish, while the z^4 moment of F_11 is 24 integral chi. The retarded tensor equations preserve TT. Lower-moment induction removes the Laplacian term in the fourth-moment ODE, leaving the claimed nonzero growing residue.",
    "For the TT response, orthonormal cosmological Einstein curvature equals X/2. Fixed comoving support turns its fourth-moment growth into scalar-component supremum and coordinate-L2 lower bounds. The diagnostic is gauge invariant because background cosmological Einstein curvature vanishes; it is not an energy norm.",
    "Curvature uniqueness requires the complete past rho,S data as stated. Subtraction of two assigned responses uses linearity of the fixed equations, not linearity of the assignment rule. Separate finite bounds for zero-source and pulse responses contradict the growing retarded difference.",
    "Pure Einstein, compact correlated-response sources, changed equations/ratios/domains and source-restricted or future-dependent prescriptions are correctly outside the exclusion or retained as scoped controls. Their physical viability is not inferred.",
    "The requested frontmatter correction now explicitly says Linearized. Finite coordinate samples and Lean arithmetic are correctly separated from the general geometric/PDE argument and source-admission assumptions.",
    "Final scientific payload replaces ambiguous past-independent shorthand with the exact equal-source-pasts imply equal-past-rho,S condition. Reverified all five manifest entries after this correction; acceptance retained.",
    "Final whitespace-only cleanup resealed: staged originals match previously accepted probe/Lean hashes; trimming trailing line whitespace and final blank lines makes originals and final files identical. Python AST excluding docstrings is also identical. All five updated manifest entries verified; no mathematical or executable change and no tests rerun."
  ],
  "scientific_payload_canonicalization": "Exclude top-level status and verification; UTF-8 json.dumps(payload, sort_keys=True, separators=(',', ':')) with default ensure_ascii=True.",
  "primary_references_checked": [
    "https://arxiv.org/html/1101.1971v3 \u2014 equation 6; checked directly during this review sequence.",
    "https://arxiv.org/html/0806.1036v1 \u2014 Theorem 3.2.11 and Corollary 3.4.3; checked directly during this review sequence."
  ],
  "verification_limits": "No heavy tests or proof jobs rerun. Root reports 74 exact controls and eight finite Lean kernels passing. Independent review challenges the written theorem; it is not external-expert or full proof-assistant certification."
}
```

## fermion_response_native_review — independent native geometry/source specialist

```json
{
  "reviewer": "fermion_response_native_review \u2014 independent native geometry/source specialist",
  "independent": true,
  "accepted": true,
  "blockers": [],
  "artifact_hashes": {
    "explorations/conditional-build/localized-gravity-response-2026-11-28.md": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
    "tests/program-focus/localized_gravity_response_probe.py": "17e00c54ae9dd99fce7a1b293091dc162b39ddabbb77470a01bfaa98a48a8246",
    "Lean/GUFormalization/LocalizedGravityResponse.lean": "1b502ebb98aa0864339816d34702cbde12a7f7c4d9ce6d4537d92fdb801f0cba",
    "lab/process/localized-gravity-response-certificates.json": "5c9b7453ec9de0a77ce294858fd16ce1f87840f15cd2ce578d3957d3bccc6bf2",
    "lab/process/localized-gravity-response.json#scientific_payload": "1e53f15e39af0a4bdf8f2c2eb462102ace06cd53ddf02ebcdca0d81f1b8af2b8"
  },
  "checks": [
    "Read local AGENTS, relevant program-focus/review rules, geometer-versus-physics routing, source-native comparator routing, verification posture, final report, probe, Lean file and evidence record.",
    "Checked the full metric row against the primary Lu\u2013Pope eq6 at https://arxiv.org/html/1101.1971v3. Restoring A and using the constant-curvature identity before its later AdS/scalar-elimination specialization is valid; no AdS boundary or stability conclusion is transferred.",
    "Independently checked scalar trace and divergence cancellations, de Donder constraint propagation and full metric reconstruction. Nonzero alpha and b make the sequential operators normally hyperbolic, without division by F0 or a tensor mass.",
    "Checked the compact lapse-seed stress tau=G_L[k]: linearized Bianchi supplies covariant conservation, the lapse curvature formula yields the stated weighted source amplitude, and the critical F0=0 amplitude remains nonzero. The earlier D-zeta critical cancellation is retained rather than reversed.",
    "Checked the local TT extractor, its derivative order and fourth moment. Pi(e chi) has zero lower moments and integral z^4 F11=24 integral chi. This avoids the false unweighted-average argument for compact divergence-free tensors.",
    "Checked covariant conservation of tau_ij=a^2 f F_ij, including temporal divergence proportional to the spatial trace and the essential a^2 tensor factor. The tensor response gives orthonormal S11=X11/2.",
    "Checked the finite propagation and fixed comoving support argument on the expanding globally hyperbolic de Sitter patch. Moment growth therefore implies unbounded curvature supremum, without claiming growth at every fixed observer.",
    "Checked full past curvature uniqueness and the difference argument excluding a possibly nonlinear causal assignment that remains future bounded for all admitted diagnostic sources.",
    "Verified all four file SHA256 values and the evidence scientific payload against the final manifest. The latter excludes status and verification and uses sorted compact JSON with ensure_ascii=true.",
    "Inspected the retained 74-control PASS record and eight finite Lean kernels/PASS metadata. I did not rerun heavy verification; these checks are supporting algebra, not a formalization of the geometric or PDE theorem.",
    "Inspected the corrected RULED_OUT phrase: future-source independence means identical past rho,S for sources identical in the past, not independence of past data. The final evidence wording now agrees with the already-reviewed theorem. Reverified the updated scientific-payload digest and unchanged four file hashes.",
    "Final probe and Lean cleanup independently compared with their previously reviewed staged versions and exact prior hashes: only trailing line whitespace and trailing blank-line normalization changed. Latest manifest hashes all verified; no mathematical or executable change requiring new review."
  ],
  "scope": {
    "accepted_claim": "The declared ordinary smooth full fourth-order fixed-ratio four-dimensional linear metric class on expanding de Sitter cannot admit both causal past-curvature response and future bounded rho/S for all the stated compact conserved diagnostic stresses.",
    "source_bridge": "Conditional GU* reduced-equation class only. Conservation is not a proof of preparation by physical GU matter, energy conditions, a selected physical current or state quotient.",
    "native_real_form_boundary": "Neither the native indefinite K95 fibre reduction nor K77 reality/domain data are established by the four-dimensional calculation. Changed PT domains, physical quotients, full14D corrections and nonlocal selections retain their declared open status.",
    "nonclaims": [
      "No source-GU or all-GU* falsification",
      "No quantum ghost-norm, nonlinear runaway or empirical lifetime result",
      "No claim that every admitted source or every fixed observer exhibits growth",
      "No new world-novelty or external-expert certification"
    ]
  },
  "review_limits": "Read-only independent review of this localized-gravity wave; no contribution to its mathematical construction, no owner edits and no heavy jobs. Earlier 2+1 source scouting was a separate task and is not evidence for this acceptance."
}
```

## fermion_response_hostile_review

```json
{
  "reviewer": "fermion_response_hostile_review",
  "role": "independent hostile T1 reviewer",
  "independent": true,
  "contributed_to_result": false,
  "accepted": true,
  "blockers": [],
  "basis_revision": "58b1c4a77ccb31e1f99b33ef1c6cac7a6686fc72",
  "scope": "Internal hostile-review acceptance of the localized conserved-source obstruction for the declared linearized real fixed-ratio quadratic metric equations on expanding flat de Sitter, including full retarded metric recovery, critical scalar coefficient and localized TT forcing. This receipt supplies one T1 role only.",
  "artifact_hashes": {
    "explorations/conditional-build/localized-gravity-response-2026-11-28.md": "aa4331a1d7859bc346b277bd6c67c8a91cfcb8cbec2fee8b29719384e59dc9fe",
    "tests/program-focus/localized_gravity_response_probe.py": "17e00c54ae9dd99fce7a1b293091dc162b39ddabbb77470a01bfaa98a48a8246",
    "Lean/GUFormalization/LocalizedGravityResponse.lean": "1b502ebb98aa0864339816d34702cbde12a7f7c4d9ce6d4537d92fdb801f0cba",
    "lab/process/localized-gravity-response-certificates.json": "5c9b7453ec9de0a77ce294858fd16ce1f87840f15cd2ce578d3957d3bccc6bf2",
    "lab/process/localized-gravity-response.json#scientific_payload": "1e53f15e39af0a4bdf8f2c2eb462102ace06cd53ddf02ebcdca0d81f1b8af2b8"
  },
  "scientific_json": {
    "path": "lab/process/localized-gravity-response.json",
    "reviewed_full_sha256": "b6b61b05f42b080099388767ab0e89d86664b11cf5722b0b1a51cbf442243075",
    "scientific_payload_sha256": "1e53f15e39af0a4bdf8f2c2eb462102ace06cd53ddf02ebcdca0d81f1b8af2b8",
    "excluded_top_level_keys": [
      "status",
      "verification"
    ],
    "canonicalization": "UTF-8 json.dumps(payload, sort_keys=True, separators=(comma,colon)), default ensure_ascii=True"
  },
  "checks": [
    {
      "challenge": "The scalar trace equation might not lift to the full metric rows or constraints, especially at F0=0.",
      "assessment": "No blocker. The tensor wave equation propagates tr S=-rho and div S=0 using the stated constant-curvature divergence commutator. The trace-reversed normally hyperbolic metric equation then propagates de Donder gauge and recovers S=delta(G+Lambda g), rho=delta R. No F0 or B division occurs. I independently checked these coefficient cancellations and the reconstruction operator."
    },
    {
      "challenge": "The critical source might suffer the same cancellation as the old D-zeta family.",
      "assessment": "No blocker. For tau=G_L[k] with compact k00=f chi, the integrated trace forcing is proportional to f'+4Hf. Its growing residue is proportional to r+4H, so is nonzero for r>0. At r=H the decaying residue cancels instead. The old improvement-source critical cancellation is expressly retained and not regraded."
    },
    {
      "challenge": "Localized divergence-free tensor sources have zero mean, so a homogeneous tensor instability need not be excitable by compact forcing.",
      "assessment": "No blocker. The local fourth-order TT extractor preserves compact support, has zero moments below degree four, and its z^4 F11 moment is 24 integral chi. Lower-moment induction removes the spatial Laplacian in the fourth-moment equation, producing the stated nonzero retarded growing residue. The a^2 covariant source/metric factors and S_hat=X/2 are consistent."
    },
    {
      "challenge": "Gauge changes or additions of other metric sectors could cancel the diagnosed curvature.",
      "assessment": "No blocker. Both rho and S are linear gauge invariants on this background. Their sequential normally hyperbolic equations give uniqueness for the complete past curvature pair; scalar trace data alone would be insufficient and is not used. A different full metric response with the same past rho,S therefore cannot cancel the retarded curvature."
    },
    {
      "challenge": "Support expansion or non-L2 homogeneous modes could defeat the norm-growth inference.",
      "assessment": "No blocker. The explicit sources are smooth and spacetime compact. Retarded metric reconstruction has finite propagation on the expanding flat de Sitter patch. The finite future conformal travel distance gives a fixed comoving support ball. Scalar mean or tensor fourth moment then bounds component supremum and coordinate L2 norms from below. No homogeneous R3-L2 state or every-worldline growth claim is made."
    },
    {
      "challenge": "A nonlinear assignment could evade a linear response argument, or causality could be confused with a selected zero initial state.",
      "assessment": "No blocker. The assignment need not be linear. Comparing its source and zero-source outputs gives a solution of the linearized difference equation with identical past curvature. If both outputs were future uniformly bounded, their unique retarded curvature difference would be bounded, contradicting the explicit pulse. The corrected payload says future-source-independent response, matching the report's equal-past premise."
    },
    {
      "challenge": "All-coefficient wording might silently include Einstein, critical, physical-quotient, source-GU or nonlinear claims.",
      "assessment": "No blocker. alpha nonzero and beta=5alpha/2 give b nonzero and the mass dichotomy. F0=0 is covered by the new scalar family; alpha=beta=0 remains outside. The source admission, complete fourth-order dynamics and ordinary smooth domain are explicit assumptions. Restricted/correlated sources, altered causal selection, changed physical domains, different ratios and higher-order theories remain outside or undetermined."
    },
    {
      "challenge": "Post-review formatting changes could invalidate the receipt.",
      "assessment": "Compared staged prior artifacts with their previously accepted SHA256 hashes, then verified that current probe and Lean differ only by trailing whitespace/blank EOF normalization. Normalized Python ASTs agree; no scientific or executable logic changed. Report, certificate and scientific JSON payload hashes are unchanged."
    }
  ],
  "corrections_integrated": [
    "class_covered now explicitly says linearized.",
    "Scientific JSON replaces ambiguous past-independent response with future-source-independent response and the exact equal-past-sources premise."
  ],
  "primary_theorem_checks": [
    {
      "url": "https://arxiv.org/html/1101.1971v3",
      "locus": "eq6 before the later special ratio",
      "use": "Reused independent primary-source check from the immediately preceding review: general constant-curvature metric operator only, no AdS boundary or stability transfer."
    },
    {
      "url": "https://arxiv.org/html/0806.1036v1",
      "locus": "Thm3.2.11 and Cor3.4.3",
      "use": "Reused independent primary-source check from the preceding scalar-response review: normally hyperbolic smooth Cauchy/retarded existence, uniqueness and causal support. Negative lower-order mass does not invalidate the theorem; subsequent past-compact forcing is handled on finite slabs."
    }
  ],
  "limits": [
    "No heavy tests, probe replay or Lean build was run by this reviewer. The probe, reported certificate and eight finite Lean kernels were inspected; execution evidence belongs to the lead agent.",
    "Finite coordinate samples and finite Lean algebra are controls, not formal proofs of the general geometric/PDE argument. That argument is written and independently reviewed.",
    "The source bridge remains conditional. No physical matter preparation, energy condition, quantum norm, nonlinear singularity, measured lifetime, full14D theorem or source-GU falsification is accepted.",
    "The proof establishes an existential bad source among the admitted families, not growth for every source or every fixed observer.",
    "Internal review is not external expert certification, publication permission, canon acceptance or a physics-ledger verdict."
  ]
}
```
