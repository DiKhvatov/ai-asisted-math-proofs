"""Lean translations of t11–t50. Sequence indices start at zero unless shifted."""
E = "(E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] "
F = E.replace("E", "F")
H = "(H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] "
X = "(X : Type*) [MeasurableSpace X] (μ : Measure X) "
XY = "(X Y : Type*) [MetricSpace X] [MetricSpace Y] "
AB = "(a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) "
B = "[CompleteSpace E] "
J = H + "[CompleteSpace H] "
M = E + "(M : Submodule ℝ E) "
R = "(a : ℕ → ℝ) "
GOALS = [
 R+"(L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)",
 R+"(C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)",
 R+"(b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)",
 R+"(ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a",
 R+"(b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)",
 R+"(L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)",
 XY+"(D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f",
 "(f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)",
 AB+"(hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)",
 "(f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2",
 "(f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0",
 "(I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y",
 "(f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x",
 XY+"(u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K",
 "(a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)",
 AB+": ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)",
 AB+": |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)",
 X+"(f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))",
 X+"(f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l",
 X+"(f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)",
 E+F+"(T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖",
 E+"(l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)",
 E+B+F+"(T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)",
 M+": (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))",
 M+": LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)",
 M+F+"(hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C",
 M+"(hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖",
 E+B+"(x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖",
 E+"(h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E",
 E+F+"[CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))",
 E+B+"(T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)",
 J+"(P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1",
 J+"(M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0",
 J+"(M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure",
 H+"(n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))",
 J+"(e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0",
 J+"(u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2",
 J+"(e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)",
 J+"(u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)",
 J+H.replace("H","K")+"[CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)",
]
