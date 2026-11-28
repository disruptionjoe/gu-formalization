# Comparative kinematic/residual acceptance

Independent internal T2 acceptance, no blockers. Primary-source scope checks and code inspection support this bounded comparison. No new mathematics, physical prediction or universal absence theorem is certified. Full reviewed record:

```json
{
  "reviewer": "/root/fermion_response_hostile_review",
  "review_type": "independent T2 comparator and inference-scope review",
  "independent": true,
  "accepted": true,
  "blockers": [],
  "basis_revision": "671716e4913a59485315b7800ac538487d6b7c36",
  "artifact_hashes": {
    "explorations/conditional-build/kinematic-comparison-and-residual-2026-11-28.md": "a119b6f656970e96be03221ae1662e635de2904a34992f2bddc3012461736cdd",
    "tests/program-focus/kinematic_comparison_audit.py": "490b8998aa59e29e6e8633c6001291f83cb4a7de2e07cce503a76ac0ddff0c5d"
  },
  "data_binding": {
    "path": "lab/process/kinematic-comparison-residual.json",
    "reviewed_file_sha256": "959327c74ea00a81df8594ce4a62421923f36c9d491939ea89bd451fd0100d11",
    "scientific_payload_sha256": "7007b419d1e151fdfa74ed2e6ea4282d420e7238b41547d36dd39f356633b20e",
    "canonicalization": "UTF-8 json.dumps of top-level object excluding only status and verification; sort_keys=True, separators=(comma,colon), ensure_ascii default True",
    "permitted_unreviewed_metadata_changes": [
      "status",
      "verification"
    ],
    "condition": "Scientific payload and frozen report/audit must remain unchanged. Acceptance does not extend to new scientific claims or changed dependencies."
  },
  "reasoning": [
    "Comparator construction, supplied results and chosen inputs are stated separately. The report acknowledges Nesti-Percacci fermionic dynamics and spectral-action dynamics rather than reducing all comparators to a charge checklist.",
    "Independent primary-source checks confirm Nesti-Percacci eqs. 11-12 and the summary: a fermionic action with assumed soldering/tensor VEVs, one chiral family per Majorana-Weyl multiplet, and a three-copy extension. Bosonic and further symmetry-breaking dynamics remain open in that paper.",
    "The 2025 SO(1,9,C) article is correctly attributed to Alexander et al., not presented as a Nesti-Percacci revision. Its declared coset ansatz, Higgs fields, VEVs and gamma=i choice before eq. 23 support the bounded input statement. Its phenomenological claims are attributed rather than certified.",
    "Distler-Garibaldi Theorem 10.1 retains a stronger no-go under the specified gravitino relaxation. The report correctly refuses to infer that merely including spin-3/2 escapes it, while declining to transfer its E8 hypotheses to GU.",
    "Spectral-model claims are conditional on spectral data and inputs. The 2007 classification explicitly retains a quaternion-linearity hypothesis and generation number input; the 2012 scalar correction invalidates the old Higgs estimate, and the 2013 relaxed-first-order construction gives a distinct Pati-Salam variant. These qualifications are preserved.",
    "The numerical baseline has nineteen independent conventional massless-neutrino SM inputs; the seven Dirac or nine Majorana additions are correct for the declared generic minimal three-light-neutrino extension. More general sterile, threshold and nonunitary effective cases are outside that baseline.",
    "UNDETERMINED numerical values are not equated to independently free parameters. Functional choices, domain/quotient choices, structural alternatives and scalar parameters are not added together. NOT COMPARABLE is therefore appropriate for the unresolved effective input-output maps; the historical 10/4/net6 budget is not misused as a parameter dimension.",
    "Source custody retains K95/K77, total/observed/physical chirality, full complex carrier versus missing physical current, partner144 versus imposter128, and connection-Higgs versus conventional scalar-sector distinctions. The exact 2+1 physical response remains a live discriminator.",
    "The bounded absence of an authenticated unique source-selected observable is explicitly not a universal no-prediction theorem. No exclusion, novelty credit, physical viability proof or ledger-verdict change follows from this reporting audit.",
    "Code inspection shows that the audit checks bookkeeping coverage, arithmetic, dependency hashes and wording ceilings. It does not claim to verify comparator physics or establish mathematical exhaustiveness.",
    "Final cosmetic delta independently inspected: sterile singlet became SM singlet, and process metadata was repeated in the body for the existing audit reader. Neither changes scientific scope or acceptance."
  ],
  "primary_checks": [
    {
      "url": "https://arxiv.org/pdf/0909.4537v2",
      "location": "eqs. 11-12, sections Dynamics and Summary and Outlook"
    },
    {
      "url": "https://arxiv.org/html/2510.11674v1",
      "location": "eqs. 7-8, 14-15, discussion immediately preceding eq. 23; submission authorship metadata"
    },
    {
      "url": "https://arxiv.org/html/0905.2658v3",
      "location": "Theorem 10.1 and following discussion"
    },
    {
      "url": "https://arxiv.org/abs/hep-th/0610241",
      "location": "abstract and declared spectral-action construction"
    },
    {
      "url": "https://arxiv.org/abs/0706.3688",
      "location": "classification assumptions and generation-number input"
    },
    {
      "url": "https://arxiv.org/abs/1208.1030",
      "location": "neutral-singlet correction and withdrawal of prior Higgs estimate"
    },
    {
      "url": "https://arxiv.org/abs/1304.8050",
      "location": "first-order-condition relaxation and Pati-Salam variant"
    },
    {
      "url": "https://arxiv.org/abs/1706.09531",
      "location": "Pati primary-author SU(4)-color review metadata and scope"
    },
    {
      "url": "https://pdgweb.lbl.gov/2025/reviews/rpp2025-rev-guts.pdf",
      "location": "SO(10) single-16 discussion and model-specific inputs"
    },
    {
      "url": "https://pdg.lbl.gov/2025/reviews/rpp2025-rev-neutrino-mixing.pdf",
      "location": "section 14.3, minimal three-neutrino phase counts"
    }
  ],
  "nonblocking_notes": [
    "Earlier SM-singlet wording suggestion adopted in the final report; no outstanding issue. Body copies of target/tier and concise expected/actual delta were inspected and preserve the frontmatter scope."
  ],
  "limits": [
    "Internal independent agent review, not external expert certification or experimental validation.",
    "Read-only review of owner artifacts; no contribution to their scientific content or code.",
    "No heavy jobs, Lean builds or repeat audit execution performed by this reviewer. Runtime validation is the parent agent responsibility.",
    "Bounded literature checks verify cited claims and scope; no exhaustive search for all comparator variants or all possible GU predictions.",
    "Existing exact GU certificates were reused at their documented scope, not independently recomputed.",
    "No endorsement of the empirical viability of GU, GU* or any comparator."
  ]
}
```
