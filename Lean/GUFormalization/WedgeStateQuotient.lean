import Mathlib

/- Finite cores only. Native local PDE, spectral-cluster continuity and
   multiplier-domain/packet arguments remain reviewed prose. -/
namespace GUFormalization.WedgeStateQuotient

theorem dressed_gauge_zero {R : Type*} [Ring R] (a c d : R) :
    (d+a*c-c*a)-d-a*c+c*a=0 := by noncomm_ring

theorem active_shift_not_dressing (a c d : ℝ) (h : d+a*c-c*a ≠ 0) :
    d ≠ 0 := by simpa [mul_comm a c] using h

theorem native_observed_normalization : (18:ℝ)/18=1 := by norm_num

theorem normalized_positive_growth : (4:ℝ)/18=2/9 ∧ 0<(2:ℝ)/9 := by norm_num

theorem conserved_positive_mode_zero (a q : ℝ) (ha : 0<a)
    (hq : 0≤q) (hpass : 2*a*q≤0) : q=0 := by nlinarith

theorem vanishing_energy_limit (q : ℝ) (hq : 0≤q)
    (h : ∀ e : ℝ, 0<e → q≤e) : q=0 := by
  by_contra hn
  have hp : 0<q := lt_of_le_of_ne hq (Ne.symm hn)
  have hh := h (q/2) (by linarith)
  linarith

theorem positive_radical_core (b c : ℝ) (h : b^2≤0*c) : b=0 := by nlinarith [sq_nonneg b]

theorem passive_visible_conflict {V W : Type*} [Zero V] [Zero W]
    (g : V → V) (q : V → W) (v : V)
    (desc : ∀ x, g x=0 → q x=0) (rad : g v=0) (vis : q v≠0) : False := by
  exact vis (desc v rad)

theorem schur_scaling (k r e : ℝ) (hk : k≠0) (he : 1+e≠0) :
    ((k*r)^2/(k*(1+e))-k)/k=r^2/(1+e)-1 := by field_simp <;> ring

theorem passive_coarse_readout : (1:ℝ)*4-4*1=0 ∧ (1:ℝ)*(-4)-4*1≠0 := by norm_num

theorem central_mass_change (t c k : ℝ) :
    k/2*((t^2+c^2)-t^2)=k*c^2/2 := by ring

end GUFormalization.WedgeStateQuotient
