# analysis1 · 40

## t11. Cesàro means of a convergent sequence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Prove that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)
```

## t12. Successive differences with geometric decay · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence. Suppose that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Prove that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.

```lean
theorem goal (a : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)
```

## t13. Dirichlet’s test for series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Prove that $\sum_{n=0}^{\infty}a_n b_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)
```

## t14. Consecutive ratios and summability · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Suppose that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Prove that $\sum_{n=0}^{\infty}a_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a
```

## t15. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Prove that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)
```

## t16. A subsequential criterion for convergence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 0}$ be a bounded real sequence. Suppose that every convergent subsequence of $(a_n)$ has limit $L$. Prove that $a_n\to L$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)
```

## t17. Uniform continuity from a dense subset · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Suppose that the restriction of $f$ to $D$ is uniformly continuous. Prove that $f$ is uniformly continuous on $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f
```

## t18. Uniform continuity on a half-line · Real Analysis · — · holdout

Let $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Prove that $f$ is uniformly continuous on $[0,\infty)$.

```lean
theorem goal (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)
```

## t19. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

Let $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Suppose that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Prove that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) (hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)
```

## t20. A quadratic bound for the linear approximation · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Prove that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2
```

## t21. A critical point of a periodic function · Real Analysis · — · pilot

Let $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Suppose that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Prove that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0
```

## t22. Tangent lines of a convex function · Real Analysis · — · holdout

Let $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Prove that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.

```lean
theorem goal (I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y
```

## t23. Derivative of an even function · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Prove that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x
```

## t24. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Suppose that $f_n(x)\to f(x)$ for every $x\in X$. Prove that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K
```

## t25. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

Let $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Suppose that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Prove that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)
```

## t26. An average value of a continuous function · Real Analysis · — · pilot

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)
```

## t27. Equality in the integral triangle inequality · Real Analysis · — · holdout

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)
```

## t28. Convergence of integrals over varying sets · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Suppose that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Prove that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))
```

## t29. A superlevel-set estimate · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Prove that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l
```

## t30. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Suppose that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Prove that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)
```

## t31. Continuity of a linear map at one point · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Suppose that $T$ is continuous at some $x_0\in E$. Prove that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖
```

## t32. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Prove that $\ell$ is continuous if and only if its kernel is closed in $E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)
```

## t33. A map bounded below has closed range · Functional Analysis · — · holdout

Let $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Prove that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)
```

## t34. Closure of a linear subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Prove that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))
```

## t35. The distance function to a subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Prove that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)
```

## t36. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Suppose that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Prove that $\|T\|\le C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C
```

## t37. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Prove that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖
```

## t38. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

Let $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Prove that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖
```

## t39. Completeness from absolute convergence of series · Functional Analysis · — · holdout

Let $E$ be a real normed vector space. Suppose that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Prove that $E$ is complete.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E
```

## t40. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Suppose that $T_nd$ converges in $F$ for every $d\in D$. Prove that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))
```

## t41. A Neumann-series inverse · Functional Analysis · — · pilot

Let $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Prove that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)
```

## t42. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Suppose that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Prove that $\|P\|=1$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1
```

## t43. The nearest point in a closed subspace · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Prove that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0
```

## t44. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Prove that $(M^\perp)^\perp=\overline M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure
```

## t45. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

Let $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Prove that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Prove that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] (n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))
```

## t46. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

Let $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Prove that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0
```

## t47. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Prove that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2
```

## t48. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Prove that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)
```

## t49. Weak convergence with convergence of norms · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Suppose that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Prove that $\|x_n-x\|\to0$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)
```

## t50. Kernel of the adjoint and the range · Functional Analysis · — · holdout

Let $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Prove that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)
```

