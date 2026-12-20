import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GapTurn

theorem keeps_sign (y f z d : ℤ) (hd : 0<d)
    (hf : -2≤f ∧ f≤2) (he : d*z=3*y+f) :
    (0<y → 0<z) ∧ (y<0 → z<0) := by
  constructor
  · intro hy
    by_contra! h
    have h1 := mul_nonpos_of_nonneg_of_nonpos (le_of_lt hd) h
    omega
  · intro hy
    by_contra! h
    have h1 := mul_nonneg (le_of_lt hd) h
    omega

theorem boundary_left (y f z : ℤ) (hy : y<0) (hz : 0≤z)
    (hf : 1≤f ∧ f≤4) (he : 4*z=3*(2*y)+2*f) :
    y= -1 ∧ z=0 := by omega

theorem boundary_right (y f z : ℤ) (hy : 0<y) (hz : z≤0) (hp : 2 ∣ z)
    (hf : -5≤f ∧ f≤ -2) (he : 4*z=3*(2*y)+2*f) :
    y=1 ∧ z=0 := by omega

theorem cross_sum (f v : ℤ) (hf : -4≤f ∧ f≤4)
    (hv : 2 ∣ v ∨ (-2≤f ∧ f≤2)) (he : 3*v+f=0) : v=0 := by omega

theorem three_equal (x y z : ℤ)
    (hx : x=1 ∨ x=2 ∨ x=4) (hy : y=1 ∨ y=2 ∨ y=4)
    (hz : z=1 ∨ z=2 ∨ z=4) (he : x-2*y+z=0) : x=y ∧ y=z := by omega

theorem rank_step (n t j r : ℕ) (hn : 4≤n)
    (_ht : 0<t ∧ t<n) (hr : 0<r ∧ r<t ∧ r<n-t) (hj : j<n)
    (ha : j=n-2 → r=0) (hb : j=n-1 → r=n-t)
    (hc : j=n-3 → r=t) : j≤n-4 := by omega

-- Times 0 and t are the two boundary ranks. D n = D 0.
theorem paired (D : ℕ → ℤ) (n t : ℕ)
    (_ht : 0<t ∧ t<n)
    (he : D n+D t=0)
    (hs : ∀ r : ℕ, 0<r → r<t → r<n-t →
      D (n-(r-1))+D (t-(r-1))=0 → D (n-r)+D (t-r)=0)
    (r : ℕ) (ha : r<t) (hb : r<n-t) :
    D (n-r)+D (t-r)=0 := by
  induction r with
  | zero => simpa using he
  | succ r ih =>
    apply hs (r+1) (by omega) ha hb
    exact ih (by omega) (by omega)

theorem short_return (D : ℕ → ℤ) (n t L : ℕ)
    (ht : 0<t ∧ t<n) (h1 : D 1=0) (h2 : D (t+1)=0)
    (he : D n+D t=0)
    (hs : ∀ r : ℕ, 0<r → r<t → r<n-t →
      D (n-(r-1))+D (t-(r-1))=0 → D (n-r)+D (t-r)=0)
    (hz : ∀ k : ℕ, 0<k → k≤n → D k=0 →
        (k≤t → k≤L) ∧ (t<k → k≤t+L)) :
    (n≤2*t+L) ∧ (2*t≤n+L) := by
  by_cases small : 2*t≤n
  · have h := paired D n t ht he hs (t-1) (by omega) (by omega)
    rw [show t-(t-1)=1 by omega, h1] at h
    have h3 := hz (n-(t-1)) (by omega) (by omega) (by omega)
    omega
  · have h := paired D n t ht he hs (n-t-1) (by omega) (by omega)
    rw [show n-(n-t-1)=t+1 by omega, h2] at h
    have h3 := hz (t-(n-t-1)) (by omega) (by omega) (by omega)
    omega

theorem gap_count : ((1701/10000*1585/1000+4151/10000*2808/1000+
    106/1000*1281/1000)*(1003/1000) : ℚ)<995/1000*(15849/10000) := by norm_num

theorem start_count : ((1701/10000*1585/1000+
    4151/10000*2585/1000)*(11/10) : ℚ)<932/1000*(15849/10000) := by norm_num

theorem first_gap (c v : ℤ) (he : 4*v=3*c+1-4) (hv : 0<v) :
    c≥5 ∧ 4 ∣ c-1 ∧ 3 ∣ v := by omega

theorem residue_unique (a b x y : ℤ) (ha : a= -2 ∨ a=0 ∨ a=2)
    (hb : b= -2 ∨ b=0 ∨ b=2) (h : 3*x+a=3*y+b) : a=b ∧ x=y := by omega

#print axioms keeps_sign
#print axioms boundary_left
#print axioms boundary_right
#print axioms cross_sum
#print axioms three_equal
#print axioms rank_step
#print axioms paired
#print axioms short_return
#print axioms gap_count
#print axioms start_count
#print axioms first_gap
#print axioms residue_unique

end GapTurn
