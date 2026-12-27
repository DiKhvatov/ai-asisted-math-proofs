# analysis1 · 200

## t11-canonical. Cesàro means of a convergent sequence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Prove that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)
```

## t11-paraphrased. Cesàro means of a convergent sequence · Real Analysis · — · pilot

Consider $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Show that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)
```

## t11-shuffled. Cesàro means of a convergent sequence · Real Analysis · — · pilot

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)
```

Let $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Prove that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.

## t11-renamed. Cesàro means of a convergent sequence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Prove that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (L : ℝ) (ha : Tendsto a₀ atTop (𝓝 L)) : Tendsto (fun n₀ : ℕ => (∑ k ∈ Finset.range n₀, a₀ (k+1)) / (n₀ : ℝ)) atTop (𝓝 L)
```

## t11-distractors. Cesàro means of a convergent sequence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 1}$ be a real sequence converging to $L\in\mathbb R$. Prove that $\frac1n\sum_{k=1}^{n}a_k$ converges to $L$ as $n\to\infty$.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : Tendsto a atTop (𝓝 L)) : Tendsto (fun n : ℕ => (∑ k ∈ Finset.range n, a (k+1)) / (n : ℝ)) atTop (𝓝 L)
```

## t12-canonical. Successive differences with geometric decay · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence. Suppose that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Prove that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.

```lean
theorem goal (a : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)
```

## t12-paraphrased. Successive differences with geometric decay · Real Analysis · — · holdout

Consider $(a_n)_{n\ge 0}$ be a real sequence. Assume that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Show that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.

```lean
theorem goal (a : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)
```

## t12-shuffled. Successive differences with geometric decay · Real Analysis · — · holdout

```lean
theorem goal (a : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)
```

Let $(a_n)_{n\ge 0}$ be a real sequence. Suppose that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Prove that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.

## t12-renamed. Successive differences with geometric decay · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence. Suppose that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Prove that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h₀ : ∀ n₀, |a₀ (n₀+1) - a₀ n₀| ≤ C*q^n₀) : ∃ L, Tendsto a₀ atTop (𝓝 L) ∧ ∀ n₀, |L - a₀ n₀| ≤ C*q^n₀/(1-q)
```

## t12-distractors. Successive differences with geometric decay · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence. Suppose that $C\ge 0$, $0\le q<1$, and $|a_{n+1}-a_n|\le Cq^n$ for every $n\ge 0$. Prove that $(a_n)$ converges to some $L\in\mathbb R$ and that $|L-a_n|\le Cq^n/(1-q)$ for every $n\ge 0$.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (C q : ℝ) (hc : 0 ≤ C) (hq : 0 ≤ q) (hlt : q < 1) (h : ∀ n, |a (n+1) - a n| ≤ C*q^n) : ∃ L, Tendsto a atTop (𝓝 L) ∧ ∀ n, |L - a n| ≤ C*q^n/(1-q)
```

## t13-canonical. Dirichlet’s test for series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Prove that $\sum_{n=0}^{\infty}a_n b_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)
```

## t13-paraphrased. Dirichlet’s test for series · Real Analysis · — · holdout

Consider $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Show that $\sum_{n=0}^{\infty}a_n b_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)
```

## t13-shuffled. Dirichlet’s test for series · Real Analysis · — · holdout

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)
```

Let $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Prove that $\sum_{n=0}^{\infty}a_n b_n$ converges.

## t13-renamed. Dirichlet’s test for series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Prove that $\sum_{n=0}^{\infty}a_n b_n$ converges.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n₀, |∑ k ∈ Finset.range n₀, a₀ k| ≤ C) (hb : Antitone b) (h₀ : Tendsto b atTop (𝓝 0)) : Summable (fun n₀ => a₀ n₀ * b n₀)
```

## t13-distractors. Dirichlet’s test for series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a real sequence whose partial sums are bounded in absolute value. Let $(b_n)_{n\ge 0}$ be a nonincreasing real sequence converging to zero. Prove that $\sum_{n=0}^{\infty}a_n b_n$ converges.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : ∃ C, ∀ n, |∑ k ∈ Finset.range n, a k| ≤ C) (hb : Antitone b) (h : Tendsto b atTop (𝓝 0)) : Summable (fun n => a n * b n)
```

## t14-canonical. Consecutive ratios and summability · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Suppose that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Prove that $\sum_{n=0}^{\infty}a_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a
```

## t14-paraphrased. Consecutive ratios and summability · Real Analysis · — · holdout

Consider $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Assume that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Show that $\sum_{n=0}^{\infty}a_n$ converges.

```lean
theorem goal (a : ℕ → ℝ) (ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a
```

## t14-shuffled. Consecutive ratios and summability · Real Analysis · — · holdout

```lean
theorem goal (a : ℕ → ℝ) (ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a
```

Let $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Suppose that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Prove that $\sum_{n=0}^{\infty}a_n$ converges.

## t14-renamed. Consecutive ratios and summability · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Suppose that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Prove that $\sum_{n=0}^{\infty}a_n$ converges.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (ha : ∀ n₀, 0 < a₀ n₀) (r : ℝ) (hr : r < 1) (h₀ : Tendsto (fun n₀ => a₀ (n₀+1) / a₀ n₀) atTop (𝓝 r)) : Summable a₀
```

## t14-distractors. Consecutive ratios and summability · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ be a sequence of positive real numbers. Suppose that the limit $r=\lim_{n\to\infty}a_{n+1}/a_n$ exists and satisfies $r<1$. Prove that $\sum_{n=0}^{\infty}a_n$ converges.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (ha : ∀ n, 0 < a n) (r : ℝ) (hr : r < 1) (h : Tendsto (fun n => a (n+1) / a n) atTop (𝓝 r)) : Summable a
```

## t15-canonical. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Prove that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)
```

## t15-paraphrased. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

Consider $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Show that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)
```

## t15-shuffled. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)
```

Let $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Prove that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.

## t15-renamed. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Prove that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n₀ => |a₀ n₀|)) (hb : Summable (fun n₀ => |b n₀|)) : let c := fun n₀ => ∑ k ∈ Finset.range (n₀+1), a₀ k * b (n₀-k); Summable (fun n₀ => |c n₀|) ∧ (∑' n₀, c n₀) = (∑' n₀, a₀ n₀) * (∑' n₀, b n₀)
```

## t15-distractors. The Cauchy product of two absolutely convergent series · Real Analysis · — · holdout

Let $(a_n)_{n\ge 0}$ and $(b_n)_{n\ge 0}$ be real sequences with $\sum_{n=0}^{\infty}|a_n|<\infty$ and $\sum_{n=0}^{\infty}|b_n|<\infty$. Define $c_n=\sum_{k=0}^{n}a_k b_{n-k}$. Prove that $\sum_{n=0}^{\infty}|c_n|<\infty$ and that $\sum_{n=0}^{\infty}c_n=(\sum_{n=0}^{\infty}a_n)(\sum_{n=0}^{\infty}b_n)$.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (b : ℕ → ℝ) (ha : Summable (fun n => |a n|)) (hb : Summable (fun n => |b n|)) : let c := fun n => ∑ k ∈ Finset.range (n+1), a k * b (n-k); Summable (fun n => |c n|) ∧ (∑' n, c n) = (∑' n, a n) * (∑' n, b n)
```

## t16-canonical. A subsequential criterion for convergence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 0}$ be a bounded real sequence. Suppose that every convergent subsequence of $(a_n)$ has limit $L$. Prove that $a_n\to L$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)
```

## t16-paraphrased. A subsequential criterion for convergence · Real Analysis · — · pilot

Consider $(a_n)_{n\ge 0}$ be a bounded real sequence. Assume that every convergent subsequence of $(a_n)$ has limit $L$. Show that $a_n\to L$.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)
```

## t16-shuffled. A subsequential criterion for convergence · Real Analysis · — · pilot

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)
```

Let $(a_n)_{n\ge 0}$ be a bounded real sequence. Suppose that every convergent subsequence of $(a_n)$ has limit $L$. Prove that $a_n\to L$.

## t16-renamed. A subsequential criterion for convergence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 0}$ be a bounded real sequence. Suppose that every convergent subsequence of $(a_n)$ has limit $L$. Prove that $a_n\to L$.

```lean
theorem claimAlt (a₀ : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n₀, |a₀ n₀| ≤ C) (h₀ : ∀ (φ₀ : ℕ → ℕ), StrictMono φ₀ → ∀ l, Tendsto (a₀ ∘ φ₀) atTop (𝓝 l) → l = L) : Tendsto a₀ atTop (𝓝 L)
```

## t16-distractors. A subsequential criterion for convergence · Real Analysis · — · pilot

Let $(a_n)_{n\ge 0}$ be a bounded real sequence. Suppose that every convergent subsequence of $(a_n)$ has limit $L$. Prove that $a_n\to L$.
The integer 17 is prime.

```lean
theorem goal (a : ℕ → ℝ) (L : ℝ) (ha : ∃ C, ∀ n, |a n| ≤ C) (h : ∀ (φ : ℕ → ℕ), StrictMono φ → ∀ l, Tendsto (a ∘ φ) atTop (𝓝 l) → l = L) : Tendsto a atTop (𝓝 L)
```

## t17-canonical. Uniform continuity from a dense subset · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Suppose that the restriction of $f$ to $D$ is uniformly continuous. Prove that $f$ is uniformly continuous on $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f
```

## t17-paraphrased. Uniform continuity from a dense subset · Real Analysis · — · holdout

Consider $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Assume that the restriction of $f$ to $D$ is uniformly continuous. Show that $f$ is uniformly continuous on $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f
```

## t17-shuffled. Uniform continuity from a dense subset · Real Analysis · — · holdout

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f
```

Let $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Suppose that the restriction of $f$ to $D$ is uniformly continuous. Prove that $f$ is uniformly continuous on $X$.

## t17-renamed. Uniform continuity from a dense subset · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Suppose that the restriction of $f$ to $D$ is uniformly continuous. Prove that $f$ is uniformly continuous on $X$.

```lean
theorem claimAlt (X₀ Y : Type*) [MetricSpace X₀] [MetricSpace Y] (D : Set X₀) (hd : Dense D) (f₀ : X₀ → Y) (hf : Continuous f₀) (h₀ : UniformContinuousOn f₀ D) : UniformContinuous f₀
```

## t17-distractors. Uniform continuity from a dense subset · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, let $D$ be a dense subset of $X$, and let $f:X\to Y$ be continuous. Suppose that the restriction of $f$ to $D$ is uniformly continuous. Prove that $f$ is uniformly continuous on $X$.
The integer 17 is prime.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (D : Set X) (hd : Dense D) (f : X → Y) (hf : Continuous f) (h : UniformContinuousOn f D) : UniformContinuous f
```

## t18-canonical. Uniform continuity on a half-line · Real Analysis · — · holdout

Let $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Prove that $f$ is uniformly continuous on $[0,\infty)$.

```lean
theorem goal (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)
```

## t18-paraphrased. Uniform continuity on a half-line · Real Analysis · — · holdout

Consider $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Show that $f$ is uniformly continuous on $[0,\infty)$.

```lean
theorem goal (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)
```

## t18-shuffled. Uniform continuity on a half-line · Real Analysis · — · holdout

```lean
theorem goal (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)
```

Let $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Prove that $f$ is uniformly continuous on $[0,\infty)$.

## t18-renamed. Uniform continuity on a half-line · Real Analysis · — · holdout

Let $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Prove that $f$ is uniformly continuous on $[0,\infty)$.

```lean
theorem claimAlt (f₀ : ℝ → ℝ) (hf : ContinuousOn f₀ (Ici 0)) (L : ℝ) (h₀ : Tendsto f₀ atTop (𝓝 L)) : UniformContinuousOn f₀ (Ici 0)
```

## t18-distractors. Uniform continuity on a half-line · Real Analysis · — · holdout

Let $f:[0,\infty)\to\mathbb R$ be continuous, and suppose that $\lim_{x\to+\infty} f(x)$ exists and is finite. Prove that $f$ is uniformly continuous on $[0,\infty)$.
The integer 17 is prime.

```lean
theorem goal (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 0)) (L : ℝ) (h : Tendsto f atTop (𝓝 L)) : UniformContinuousOn f (Ici 0)
```

## t19-canonical. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

Let $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Suppose that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Prove that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) (hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)
```

## t19-paraphrased. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

Consider $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Assume that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Show that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) (hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)
```

## t19-shuffled. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) (hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)
```

Let $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Suppose that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Prove that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.

## t19-renamed. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

Let $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Suppose that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Prove that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.

```lean
theorem claimAlt (a₀ b : ℝ) (hab : a₀ < b) (f₀ : ℝ → ℝ) (hf : ContinuousOn f₀ (Icc a₀ b)) (hd : DifferentiableOn ℝ f₀ (Ioo a₀ b)) (m : ℝ) (hm : 0 < m) (h₀ : ∀ t ∈ Ioo a₀ b, m ≤ deriv f₀ t) : (∀ x₀ ∈ Icc a₀ b, ∀ y ∈ Icc a₀ b, m * |x₀-y| ≤ |f₀ x₀ - f₀ y|) ∧ InjOn f₀ (Icc a₀ b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f₀ (Icc a₀ b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f₀ '' Icc a₀ b)
```

## t19-distractors. A lower Lipschitz bound and injectivity · Real Analysis · — · holdout

Let $a<b$, and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Suppose that there is a constant $m>0$ such that $f'(t)\ge m$ for every $t\in(a,b)$. Prove that $|f(x)-f(y)|\ge m|x-y|$ for all $x,y\in[a,b]$. Deduce that $f$ is injective and that its inverse on $f([a,b])$ is Lipschitz with constant $1/m$.
The integer 17 is prime.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) (hd : DifferentiableOn ℝ f (Ioo a b)) (m : ℝ) (hm : 0 < m) (h : ∀ t ∈ Ioo a b, m ≤ deriv f t) : (∀ x ∈ Icc a b, ∀ y ∈ Icc a b, m * |x-y| ≤ |f x - f y|) ∧ InjOn f (Icc a b) ∧ ∃ g : ℝ → ℝ, LeftInvOn g f (Icc a b) ∧ LipschitzOnWith (Real.toNNReal (1/m)) g (f '' Icc a b)
```

## t20-canonical. A quadratic bound for the linear approximation · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Prove that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2
```

## t20-paraphrased. A quadratic bound for the linear approximation · Real Analysis · — · holdout

Consider $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Show that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2
```

## t20-shuffled. A quadratic bound for the linear approximation · Real Analysis · — · holdout

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2
```

Let $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Prove that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$

## t20-renamed. A quadratic bound for the linear approximation · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Prove that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$

```lean
theorem claimAlt (f₀ : ℝ → ℝ) (hf : Differentiable ℝ f₀) (L : ℝ≥0) (h₀ : LipschitzWith L (deriv f₀)) : ∀ x₀ t : ℝ, |f₀ (x₀+t) - f₀ x₀ - t * deriv f₀ x₀| ≤ (L : ℝ)/2*t^2
```

## t20-distractors. A quadratic bound for the linear approximation · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable, and suppose its derivative is Lipschitz with constant $L\ge 0$. Prove that for all $x,h\in\mathbb R$,
$$
|f(x+h)-f(x)-h f'(x)|\le \frac{L}{2}h^2.
$$
The integer 17 is prime.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (L : ℝ≥0) (h : LipschitzWith L (deriv f)) : ∀ x t : ℝ, |f (x+t) - f x - t * deriv f x| ≤ (L : ℝ)/2*t^2
```

## t21-canonical. A critical point of a periodic function · Real Analysis · — · pilot

Let $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Suppose that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Prove that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0
```

## t21-paraphrased. A critical point of a periodic function · Real Analysis · — · pilot

Consider $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Assume that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Show that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0
```

## t21-shuffled. A critical point of a periodic function · Real Analysis · — · pilot

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0
```

Let $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Suppose that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Prove that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.

## t21-renamed. A critical point of a periodic function · Real Analysis · — · pilot

Let $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Suppose that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Prove that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.

```lean
theorem claimAlt (f₀ : ℝ → ℝ) (hf : Differentiable ℝ f₀) (T₀ : ℝ) (ht : 0 < T₀) (h₀ : Function.Periodic f₀ T₀) : ∀ a₀, ∃ c ∈ Ioo a₀ (a₀+T₀), deriv f₀ c = 0
```

## t21-distractors. A critical point of a periodic function · Real Analysis · — · pilot

Let $f:\mathbb R\to\mathbb R$ be differentiable and let $T>0$. Suppose that $f(x+T)=f(x)$ for every $x\in\mathbb R$. Prove that for every $a\in\mathbb R$ there is some $c\in(a,a+T)$ such that $f'(c)=0$.
The integer 17 is prime.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (T : ℝ) (ht : 0 < T) (h : Function.Periodic f T) : ∀ a, ∃ c ∈ Ioo a (a+T), deriv f c = 0
```

## t22-canonical. Tangent lines of a convex function · Real Analysis · — · holdout

Let $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Prove that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.

```lean
theorem goal (I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y
```

## t22-paraphrased. Tangent lines of a convex function · Real Analysis · — · holdout

Consider $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Show that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.

```lean
theorem goal (I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y
```

## t22-shuffled. Tangent lines of a convex function · Real Analysis · — · holdout

```lean
theorem goal (I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y
```

Let $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Prove that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.

## t22-renamed. Tangent lines of a convex function · Real Analysis · — · holdout

Let $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Prove that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.

```lean
theorem claimAlt (I₀ : Set ℝ) (ho : IsOpen I₀) (hne : I₀.Nonempty) (f₀ : ℝ → ℝ) (hc : ConvexOn ℝ I₀ f₀) (hd : DifferentiableOn ℝ f₀ I₀) : ∀ x₀ ∈ I₀, ∀ y ∈ I₀, f₀ x₀ + deriv f₀ x₀ * (y-x₀) ≤ f₀ y
```

## t22-distractors. Tangent lines of a convex function · Real Analysis · — · holdout

Let $I$ be a nonempty open interval in $\mathbb R$ and let $f:I\to\mathbb R$ be convex and differentiable at every point of $I$. Prove that $f(y)\ge f(x)+f'(x)(y-x)$ for all $x,y\in I$.
The integer 17 is prime.

```lean
theorem goal (I : Set ℝ) (ho : IsOpen I) (hne : I.Nonempty) (f : ℝ → ℝ) (hc : ConvexOn ℝ I f) (hd : DifferentiableOn ℝ f I) : ∀ x ∈ I, ∀ y ∈ I, f x + deriv f x * (y-x) ≤ f y
```

## t23-canonical. Derivative of an even function · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Prove that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x
```

## t23-paraphrased. Derivative of an even function · Real Analysis · — · holdout

Consider $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Show that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x
```

## t23-shuffled. Derivative of an even function · Real Analysis · — · holdout

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x
```

Let $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Prove that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.

## t23-renamed. Derivative of an even function · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Prove that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.

```lean
theorem claimAlt (f₀ : ℝ → ℝ) (hf : Differentiable ℝ f₀) (h₀ : ∀ x₀, f₀ (-x₀) = f₀ x₀) : ∀ x₀, deriv f₀ (-x₀) = -deriv f₀ x₀
```

## t23-distractors. Derivative of an even function · Real Analysis · — · holdout

Let $f:\mathbb R\to\mathbb R$ be differentiable and even, so that $f(-x)=f(x)$ for every $x\in\mathbb R$. Prove that $f'(-x)=-f'(x)$ for every $x\in\mathbb R$.
The integer 17 is prime.

```lean
theorem goal (f : ℝ → ℝ) (hf : Differentiable ℝ f) (h : ∀ x, f (-x) = f x) : ∀ x, deriv f (-x) = -deriv f x
```

## t24-canonical. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Suppose that $f_n(x)\to f(x)$ for every $x\in X$. Prove that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K
```

## t24-paraphrased. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

Consider $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Assume that $f_n(x)\to f(x)$ for every $x\in X$. Show that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K
```

## t24-shuffled. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K
```

Let $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Suppose that $f_n(x)\to f(x)$ for every $x\in X$. Prove that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.

## t24-renamed. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Suppose that $f_n(x)\to f(x)$ for every $x\in X$. Prove that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.

```lean
theorem claimAlt (X₀ Y : Type*) [MetricSpace X₀] [MetricSpace Y] (u₀ : ℕ → X₀ → Y) (f₀ : X₀ → Y) (L : ℝ≥0) (hu : ∀ n₀, LipschitzWith L (u₀ n₀)) (h₀ : ∀ x₀, Tendsto (fun n₀ => u₀ n₀ x₀) atTop (𝓝 (f₀ x₀))) : LipschitzWith L f₀ ∧ ∀ K : Set X₀, IsCompact K → TendstoUniformlyOn u₀ f₀ atTop K
```

## t24-distractors. Pointwise limits with a common Lipschitz bound · Real Analysis · — · holdout

Let $X$ and $Y$ be metric spaces, and let $(f_n)_{n\ge 0}$ be maps from $X$ to $Y$ with a common Lipschitz constant $L\ge 0$. Suppose that $f_n(x)\to f(x)$ for every $x\in X$. Prove that $f$ is Lipschitz with constant $L$ and that $f_n\to f$ uniformly on every compact subset of $X$.
The integer 17 is prime.

```lean
theorem goal (X Y : Type*) [MetricSpace X] [MetricSpace Y] (u : ℕ → X → Y) (f : X → Y) (L : ℝ≥0) (hu : ∀ n, LipschitzWith L (u n)) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : LipschitzWith L f ∧ ∀ K : Set X, IsCompact K → TendstoUniformlyOn u f atTop K
```

## t25-canonical. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

Let $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Suppose that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Prove that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)
```

## t25-paraphrased. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

Consider $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Assume that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Show that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)
```

## t25-shuffled. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

```lean
theorem goal (a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)
```

Let $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Suppose that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Prove that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$

## t25-renamed. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

Let $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Suppose that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Prove that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$

```lean
theorem claimAlt (a₀ b : ℝ) (hab : a₀ < b) (u₀ : ℕ → ℝ → ℝ) (f₀ : ℝ → ℝ) (hu : ∀ n₀, ContinuousOn (u₀ n₀) (Icc a₀ b)) (h₀ : TendstoUniformlyOn (fun n₀ x₀ => ∑ k ∈ Finset.range n₀, u₀ k x₀) f₀ atTop (Icc a₀ b)) : ContinuousOn f₀ (Icc a₀ b) ∧ HasSum (fun n₀ => ∫ x₀ in a₀..b, u₀ n₀ x₀) (∫ x₀ in a₀..b, f₀ x₀)
```

## t25-distractors. Termwise integration of a uniformly convergent series · Real Analysis · — · holdout

Let $a<b$, and let $f_n:[a,b]\to\mathbb R$ be continuous for every $n\ge 0$. Suppose that the partial sums of $\sum_{n=0}^{\infty} f_n$ converge uniformly on $[a,b]$ to $f$. Prove that $f$ is continuous and that
$$
\int_a^b f(x)\,dx=\sum_{n=0}^{\infty}\int_a^b f_n(x)\,dx.
$$
The integer 17 is prime.

```lean
theorem goal (a b : ℝ) (hab : a < b) (u : ℕ → ℝ → ℝ) (f : ℝ → ℝ) (hu : ∀ n, ContinuousOn (u n) (Icc a b)) (h : TendstoUniformlyOn (fun n x => ∑ k ∈ Finset.range n, u k x) f atTop (Icc a b)) : ContinuousOn f (Icc a b) ∧ HasSum (fun n => ∫ x in a..b, u n x) (∫ x in a..b, f x)
```

## t26-canonical. An average value of a continuous function · Real Analysis · — · pilot

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)
```

## t26-paraphrased. An average value of a continuous function · Real Analysis · — · pilot

Consider $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Show that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)
```

## t26-shuffled. An average value of a continuous function · Real Analysis · — · pilot

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)
```

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

## t26-renamed. An average value of a continuous function · Real Analysis · — · pilot

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

```lean
theorem claimAlt (a₀ b : ℝ) (hab : a₀ < b) (f₀ : ℝ → ℝ) (hf : ContinuousOn f₀ (Icc a₀ b)) : ∃ c ∈ Icc a₀ b, f₀ c = (∫ x₀ in a₀..b, f₀ x₀)/(b-a₀)
```

## t26-distractors. An average value of a continuous function · Real Analysis · — · pilot

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that there exists $c\in[a,b]$ such that
$$
f(c)=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$
The integer 17 is prime.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : ∃ c ∈ Icc a b, f c = (∫ x in a..b, f x)/(b-a)
```

## t27-canonical. Equality in the integral triangle inequality · Real Analysis · — · holdout

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)
```

## t27-paraphrased. Equality in the integral triangle inequality · Real Analysis · — · holdout

Consider $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Show that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)
```

## t27-shuffled. Equality in the integral triangle inequality · Real Analysis · — · holdout

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)
```

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.

## t27-renamed. Equality in the integral triangle inequality · Real Analysis · — · holdout

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.

```lean
theorem claimAlt (a₀ b : ℝ) (hab : a₀ < b) (f₀ : ℝ → ℝ) (hf : ContinuousOn f₀ (Icc a₀ b)) : |∫ x₀ in a₀..b, f₀ x₀| = (∫ x₀ in a₀..b, |f₀ x₀|) ↔ (∀ x₀ ∈ Icc a₀ b, 0 ≤ f₀ x₀) ∨ (∀ x₀ ∈ Icc a₀ b, f₀ x₀ ≤ 0)
```

## t27-distractors. Equality in the integral triangle inequality · Real Analysis · — · holdout

Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous. Prove that $\left|\int_a^b f(x)\,dx\right|=\int_a^b |f(x)|\,dx$ if and only if $f$ is nonnegative everywhere on $[a,b]$ or nonpositive everywhere on $[a,b]$.
The integer 17 is prime.

```lean
theorem goal (a b : ℝ) (hab : a < b) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc a b)) : |∫ x in a..b, f x| = (∫ x in a..b, |f x|) ↔ (∀ x ∈ Icc a b, 0 ≤ f x) ∨ (∀ x ∈ Icc a b, f x ≤ 0)
```

## t28-canonical. Convergence of integrals over varying sets · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Suppose that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Prove that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))
```

## t28-paraphrased. Convergence of integrals over varying sets · Real Analysis · — · holdout

Consider $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Assume that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Show that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))
```

## t28-shuffled. Convergence of integrals over varying sets · Real Analysis · — · holdout

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))
```

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Suppose that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Prove that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.

## t28-renamed. Convergence of integrals over varying sets · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Suppose that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Prove that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.

```lean
theorem claimAlt (X₀ : Type*) [MeasurableSpace X₀] (μ : Measure X₀) (f₀ : X₀ → ℝ) (hf : Measurable f₀) (hi : Integrable f₀ μ) (A : Set X₀) (s : ℕ → Set X₀) (ha : MeasurableSet A) (hs : ∀ n₀, MeasurableSet (s n₀)) (h₀ : ∀ᵐ x₀ ∂μ, Tendsto (fun n₀ => (s n₀).indicator (fun _ => (1 : ℝ)) x₀) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x₀))) : Tendsto (fun n₀ => ∫ x₀ in s n₀, f₀ x₀ ∂μ) atTop (𝓝 (∫ x₀ in A, f₀ x₀ ∂μ))
```

## t28-distractors. Convergence of integrals over varying sets · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $A,A_n\in\mathcal A$ for every $n\ge 0$. Suppose that $\mathbf 1_{A_n}(x)\to\mathbf 1_A(x)$ for $\mu$-almost every $x$. Prove that $\int_{A_n}f\,d\mu\to\int_A f\,d\mu$.
The integer 17 is prime.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (A : Set X) (s : ℕ → Set X) (ha : MeasurableSet A) (hs : ∀ n, MeasurableSet (s n)) (h : ∀ᵐ x ∂μ, Tendsto (fun n => (s n).indicator (fun _ => (1 : ℝ)) x) atTop (𝓝 (A.indicator (fun _ => (1 : ℝ)) x))) : Tendsto (fun n => ∫ x in s n, f x ∂μ) atTop (𝓝 (∫ x in A, f x ∂μ))
```

## t29-canonical. A superlevel-set estimate · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Prove that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l
```

## t29-paraphrased. A superlevel-set estimate · Real Analysis · — · holdout

Consider $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Show that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l
```

## t29-shuffled. A superlevel-set estimate · Real Analysis · — · holdout

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l
```

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Prove that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.

## t29-renamed. A superlevel-set estimate · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Prove that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.

```lean
theorem claimAlt (X₀ : Type*) [MeasurableSpace X₀] (μ : Measure X₀) (f₀ : X₀ → ℝ) (hf : Measurable f₀) (hi : Integrable f₀ μ) (l : ℝ) (hl : 0 < l) : μ {x₀ | l ≤ |f₀ x₀|} < ⊤ ∧ (μ {x₀ | l ≤ |f₀ x₀|}).toReal ≤ (∫ x₀, |f₀ x₀| ∂μ)/l
```

## t29-distractors. A superlevel-set estimate · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space, let $f:X\to\mathbb R$ be measurable and integrable, and let $\lambda>0$. Prove that the set $E_\lambda=\{x\in X:|f(x)|\ge\lambda\}$ has finite measure and that
$$
\mu(E_\lambda)\le\frac{1}{\lambda}\int_X |f|\,d\mu.
$$
The inequality is understood in the extended nonnegative reals.
The integer 17 is prime.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (l : ℝ) (hl : 0 < l) : μ {x | l ≤ |f x|} < ⊤ ∧ (μ {x | l ≤ |f x|}).toReal ≤ (∫ x, |f x| ∂μ)/l
```

## t30-canonical. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Suppose that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Prove that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)
```

## t30-paraphrased. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

Consider $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Assume that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Show that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)
```

## t30-shuffled. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)
```

Let $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Suppose that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Prove that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.

## t30-renamed. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Suppose that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Prove that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.

```lean
theorem claimAlt (X₀ : Type*) [MeasurableSpace X₀] (μ : Measure X₀) (f₀ : X₀ → ℝ) (hf : Measurable f₀) (hi : Integrable f₀ μ) (hp : ∀ x₀, 0 ≤ f₀ x₀) (u₀ : ℕ → X₀ → ℝ) (hu : ∀ n₀, Measurable (u₀ n₀)) (hn : ∀ n₀ x₀, 0 ≤ u₀ n₀ x₀) (hm : Monotone u₀) (h₀ : ∀ x₀, Tendsto (fun n₀ => u₀ n₀ x₀) atTop (𝓝 (f₀ x₀))) : (∀ n₀, Integrable (u₀ n₀) μ) ∧ Tendsto (fun n₀ => ∫ x₀, |f₀ x₀ - u₀ n₀ x₀| ∂μ) atTop (𝓝 0)
```

## t30-distractors. Norm convergence of an increasing sequence of functions · Real Analysis · — · holdout

Let $(X,\mathcal A,\mu)$ be a measure space. Let $f:X\to\mathbb R$ be nonnegative, measurable, and integrable, and let $(f_n)_{n\ge0}$ be a sequence of nonnegative measurable real-valued functions on $X$. Suppose that $f_n(x)\le f_{n+1}(x)$ and $f_n(x)\to f(x)$ for every $x\in X$. Prove that each $f_n$ is integrable and that $\int_X |f-f_n|\,d\mu\to0$.
The integer 17 is prime.

```lean
theorem goal (X : Type*) [MeasurableSpace X] (μ : Measure X) (f : X → ℝ) (hf : Measurable f) (hi : Integrable f μ) (hp : ∀ x, 0 ≤ f x) (u : ℕ → X → ℝ) (hu : ∀ n, Measurable (u n)) (hn : ∀ n x, 0 ≤ u n x) (hm : Monotone u) (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (f x))) : (∀ n, Integrable (u n) μ) ∧ Tendsto (fun n => ∫ x, |f x - u n x| ∂μ) atTop (𝓝 0)
```

## t31-canonical. Continuity of a linear map at one point · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Suppose that $T$ is continuous at some $x_0\in E$. Prove that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖
```

## t31-paraphrased. Continuity of a linear map at one point · Functional Analysis · — · pilot

Consider $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Assume that $T$ is continuous at some $x_0\in E$. Show that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖
```

## t31-shuffled. Continuity of a linear map at one point · Functional Analysis · — · pilot

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖
```

Let $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Suppose that $T$ is continuous at some $x_0\in E$. Prove that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.

## t31-renamed. Continuity of a linear map at one point · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Suppose that $T$ is continuous at some $x_0\in E$. Prove that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T₀ : E₀ →ₗ[ℝ] F) (x₀ : E₀) (h₀ : ContinuousAt T₀ x₀) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T₀ y‖ ≤ C * ‖y‖
```

## t31-distractors. Continuity of a linear map at one point · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, and let $T:E\to F$ be linear. Suppose that $T$ is continuous at some $x_0\in E$. Prove that there exists $C\ge 0$ such that $\|Tx\|\le C\|x\|$ for every $x\in E$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →ₗ[ℝ] F) (x : E) (h : ContinuousAt T x) : ∃ C : ℝ, 0 ≤ C ∧ ∀ y, ‖T y‖ ≤ C * ‖y‖
```

## t32-canonical. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Prove that $\ell$ is continuous if and only if its kernel is closed in $E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)
```

## t32-paraphrased. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Show that $\ell$ is continuous if and only if its kernel is closed in $E$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)
```

## t32-shuffled. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)
```

Let $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Prove that $\ell$ is continuous if and only if its kernel is closed in $E$.

## t32-renamed. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Prove that $\ell$ is continuous if and only if its kernel is closed in $E$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (l : E₀ →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E₀)
```

## t32-distractors. Continuity of a functional and closedness of its kernel · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $\ell:E\to\mathbb R$ be linear. Prove that $\ell$ is continuous if and only if its kernel is closed in $E$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (l : E →ₗ[ℝ] ℝ) : Continuous l ↔ IsClosed (LinearMap.ker l : Set E)
```

## t33-canonical. A map bounded below has closed range · Functional Analysis · — · holdout

Let $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Prove that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)
```

## t33-paraphrased. A map bounded below has closed range · Functional Analysis · — · holdout

Consider $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Show that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)
```

## t33-shuffled. A map bounded below has closed range · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)
```

Let $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Prove that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.

## t33-renamed. A map bounded below has closed range · Functional Analysis · — · holdout

Let $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Prove that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] [CompleteSpace E₀] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T₀ : E₀ →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h₀ : ∀ x₀, c * ‖x₀‖ ≤ ‖T₀ x₀‖) : Function.Injective T₀ ∧ IsClosed (Set.range T₀) ∧ ∃ g : F → E₀, Function.LeftInverse g T₀ ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T₀)
```

## t33-distractors. A map bounded below has closed range · Functional Analysis · — · holdout

Let $E$ be a real Banach space, let $F$ be a real normed vector space, and let $T:E\to F$ be a continuous linear map. Suppose there is $c>0$ such that $\|Tx\|\ge c\|x\|$ for every $x\in E$. Prove that $T$ is injective, that $T(E)$ is closed in $F$, and that the inverse $T^{-1}:T(E)\to E$ is Lipschitz with constant $1/c$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (T : E →L[ℝ] F) (c : ℝ) (hc : 0 < c) (h : ∀ x, c * ‖x‖ ≤ ‖T x‖) : Function.Injective T ∧ IsClosed (Set.range T) ∧ ∃ g : F → E, Function.LeftInverse g T ∧ LipschitzOnWith (Real.toNNReal (1/c)) g (Set.range T)
```

## t34-canonical. Closure of a linear subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Prove that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))
```

## t34-paraphrased. Closure of a linear subspace · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Show that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))
```

## t34-shuffled. Closure of a linear subspace · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))
```

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Prove that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.

## t34-renamed. Closure of a linear subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Prove that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (M : Submodule ℝ E₀) : (∃ N : Submodule ℝ E₀, (N : Set E₀) = closure (M : Set E₀)) ∧ (CompleteSpace E₀ → IsComplete (closure (M : Set E₀)))
```

## t34-distractors. Closure of a linear subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. Prove that the closure $\overline M$ is a linear subspace. If $E$ is complete, prove that $\overline M$ is complete in the induced norm.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : (∃ N : Submodule ℝ E, (N : Set E) = closure (M : Set E)) ∧ (CompleteSpace E → IsComplete (closure (M : Set E)))
```

## t35-canonical. The distance function to a subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Prove that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)
```

## t35-paraphrased. The distance function to a subspace · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Show that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)
```

## t35-shuffled. The distance function to a subspace · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)
```

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Prove that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.

## t35-renamed. The distance function to a subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Prove that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (M : Submodule ℝ E₀) : LipschitzWith 1 (fun x₀ => Metric.infDist x₀ (M : Set E₀)) ∧ ∀ x₀, Metric.infDist x₀ (M : Set E₀) = 0 ↔ x₀ ∈ closure (M : Set E₀)
```

## t35-distractors. The distance function to a subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space and let $M$ be a linear subspace of $E$. For $x\in E$, define $d_M(x)=\inf_{m\in M}\|x-m\|$. Prove that $d_M$ is $1$-Lipschitz and that $d_M(x)=0$ if and only if $x\in\overline M$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) : LipschitzWith 1 (fun x => Metric.infDist x (M : Set E)) ∧ ∀ x, Metric.infDist x (M : Set E) = 0 ↔ x ∈ closure (M : Set E)
```

## t36-canonical. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Suppose that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Prove that $\|T\|\le C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C
```

## t36-paraphrased. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

Consider $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Assume that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Show that $\|T\|\le C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C
```

## t36-shuffled. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C
```

Let $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Suppose that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Prove that $\|T\|\le C$.

## t36-renamed. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Suppose that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Prove that $\|T\|\le C$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (M : Submodule ℝ E₀) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E₀)) (T₀ : E₀ →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h₀ : ∀ x₀ ∈ M, ‖T₀ x₀‖ ≤ C * ‖x₀‖) : ‖T₀‖ ≤ C
```

## t36-distractors. Extension of an operator norm bound from a dense subspace · Functional Analysis · — · pilot

Let $E$ and $F$ be real normed vector spaces, let $M$ be a dense linear subspace of $E$, and let $T:E\to F$ be continuous and linear. Suppose that $\|Tm\|\le C\|m\|$ for all $m\in M$, where $C\ge 0$. Prove that $\|T\|\le C$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] (hd : Dense (M : Set E)) (T : E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (h : ∀ x ∈ M, ‖T x‖ ≤ C * ‖x‖) : ‖T‖ ≤ C
```

## t37-canonical. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Prove that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖
```

## t37-paraphrased. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Show that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖
```

## t37-shuffled. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖
```

Let $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Prove that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.

## t37-renamed. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Prove that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (M : Submodule ℝ E₀) (hd : Dense (M : Set E₀)) (l : M →L[ℝ] ℝ) : ∃! L : E₀ →L[ℝ] ℝ, (∀ x₀ : M, L x₀ = l x₀) ∧ ‖L‖ = ‖l‖
```

## t37-distractors. Extension of a bounded functional from a dense subspace · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $M$ be a dense linear subspace of $E$ with the induced norm, and let $\ell:M\to\mathbb R$ be a continuous linear functional. Prove that there exists a unique continuous linear functional $\widetilde\ell:E\to\mathbb R$ extending $\ell$ and that $\|\widetilde\ell\|=\|\ell\|$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (M : Submodule ℝ E) (hd : Dense (M : Set E)) (l : M →L[ℝ] ℝ) : ∃! L : E →L[ℝ] ℝ, (∀ x : M, L x = l x) ∧ ‖L‖ = ‖l‖
```

## t38-canonical. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

Let $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Prove that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖
```

## t38-paraphrased. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

Consider $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Show that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖
```

## t38-shuffled. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖
```

Let $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Prove that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.

## t38-renamed. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

Let $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Prove that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] [CompleteSpace E₀] (x₀ : ℕ → E₀) (h₀ : Summable (fun n₀ => ‖x₀ n₀‖)) : ∃ s, HasSum x₀ s ∧ ∀ n₀, ‖s - ∑ k ∈ Finset.range n₀, x₀ k‖ ≤ ∑' k : ℕ, ‖x₀ (n₀+k)‖
```

## t38-distractors. Absolute convergence of a series in a Banach space · Functional Analysis · — · holdout

Let $E$ be a real Banach space, and let $(x_n)_{n\ge 0}$ be a sequence in $E$ with $\sum_{n=0}^{\infty}\|x_n\|<\infty$. Prove that the partial sums of $\sum_{n=0}^{\infty}x_n$ converge to some $s\in E$ and that
$$
\left\|s-\sum_{k=0}^{n-1}x_k\right\|\le \sum_{k=n}^{\infty}\|x_k\|
\qquad(n\ge 0).
$$
Use the empty sum convention when $n=0$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (x : ℕ → E) (h : Summable (fun n => ‖x n‖)) : ∃ s, HasSum x s ∧ ∀ n, ‖s - ∑ k ∈ Finset.range n, x k‖ ≤ ∑' k : ℕ, ‖x (n+k)‖
```

## t39-canonical. Completeness from absolute convergence of series · Functional Analysis · — · holdout

Let $E$ be a real normed vector space. Suppose that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Prove that $E$ is complete.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E
```

## t39-paraphrased. Completeness from absolute convergence of series · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space. Assume that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Show that $E$ is complete.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E
```

## t39-shuffled. Completeness from absolute convergence of series · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E
```

Let $E$ be a real normed vector space. Suppose that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Prove that $E$ is complete.

## t39-renamed. Completeness from absolute convergence of series · Functional Analysis · — · holdout

Let $E$ be a real normed vector space. Suppose that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Prove that $E$ is complete.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (h₀ : ∀ x₀ : ℕ → E₀, Summable (fun n₀ => ‖x₀ n₀‖) → Summable x₀) : CompleteSpace E₀
```

## t39-distractors. Completeness from absolute convergence of series · Functional Analysis · — · holdout

Let $E$ be a real normed vector space. Suppose that every series $\sum_{n=0}^{\infty} x_n$ in $E$ satisfying $\sum_{n=0}^{\infty}\|x_n\|<\infty$ converges in norm. Prove that $E$ is complete.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (h : ∀ x : ℕ → E, Summable (fun n => ‖x n‖) → Summable x) : CompleteSpace E
```

## t40-canonical. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Suppose that $T_nd$ converges in $F$ for every $d\in D$. Prove that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))
```

## t40-paraphrased. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

Consider $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Assume that $T_nd$ converges in $F$ for every $d\in D$. Show that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))
```

## t40-shuffled. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))
```

Let $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Suppose that $T_nd$ converges in $F$ for every $d\in D$. Prove that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.

## t40-renamed. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Suppose that $T_nd$ converges in $F$ for every $d\in D$. Prove that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E₀) (hd : Dense D) (T₀ : ℕ → E₀ →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n₀, ‖T₀ n₀‖ ≤ C) (h₀ : ∀ d ∈ D, ∃ y, Tendsto (fun n₀ => T₀ n₀ d) atTop (𝓝 y)) : ∃ S : E₀ →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x₀, Tendsto (fun n₀ => T₀ n₀ x₀) atTop (𝓝 (S x₀))
```

## t40-distractors. Convergence of operators under a common norm bound · Functional Analysis · — · holdout

Let $E$ be a real normed vector space, let $F$ be a real Banach space, and let $D$ be a dense subset of $E$. Let $(T_n)_{n\ge 0}$ be continuous linear maps from $E$ to $F$ satisfying $\|T_n\|\le C$ for a constant $C\ge 0$. Suppose that $T_nd$ converges in $F$ for every $d\in D$. Prove that $T_nx$ converges for every $x\in E$ and that the resulting pointwise limit is a continuous linear map of norm at most $C$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] (F : Type*) [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F] (D : Set E) (hd : Dense D) (T : ℕ → E →L[ℝ] F) (C : ℝ) (hc : 0 ≤ C) (hb : ∀ n, ‖T n‖ ≤ C) (h : ∀ d ∈ D, ∃ y, Tendsto (fun n => T n d) atTop (𝓝 y)) : ∃ S : E →L[ℝ] F, ‖S‖ ≤ C ∧ ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (S x))
```

## t41-canonical. A Neumann-series inverse · Functional Analysis · — · pilot

Let $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Prove that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)
```

## t41-paraphrased. A Neumann-series inverse · Functional Analysis · — · pilot

Consider $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Show that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)
```

## t41-shuffled. A Neumann-series inverse · Functional Analysis · — · pilot

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)
```

Let $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Prove that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.

## t41-renamed. A Neumann-series inverse · Functional Analysis · — · pilot

Let $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Prove that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.

```lean
theorem claimAlt (E₀ : Type*) [NormedAddCommGroup E₀] [NormedSpace ℝ E₀] [CompleteSpace E₀] (T₀ : E₀ →L[ℝ] E₀) (h₀ : ‖T₀‖ < 1) : ∃ S : E₀ →L[ℝ] E₀, (1-T₀)*S = 1 ∧ S*(1-T₀) = 1 ∧ HasSum (fun n₀ : ℕ => T₀^n₀) S ∧ ‖S‖ ≤ 1/(1-‖T₀‖)
```

## t41-distractors. A Neumann-series inverse · Functional Analysis · — · pilot

Let $E$ be a real Banach space and let $T:E\to E$ be a continuous linear map with $\|T\|<1$. Prove that $I-T$ is invertible in the algebra of continuous linear operators on $E$, that its inverse is the operator-norm sum $\sum_{n=0}^{\infty}T^n$, and that $\|(I-T)^{-1}\|\le 1/(1-\|T\|)$.
The integer 17 is prime.

```lean
theorem goal (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E] (T : E →L[ℝ] E) (h : ‖T‖ < 1) : ∃ S : E →L[ℝ] E, (1-T)*S = 1 ∧ S*(1-T) = 1 ∧ HasSum (fun n : ℕ => T^n) S ∧ ‖S‖ ≤ 1/(1-‖T‖)
```

## t42-canonical. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Suppose that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Prove that $\|P\|=1$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1
```

## t42-paraphrased. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Assume that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Show that $\|P\|=1$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1
```

## t42-shuffled. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1
```

Let $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Suppose that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Prove that $\|P\|=1$.

## t42-renamed. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Suppose that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Prove that $\|P\|=1$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (P : H₀ →L[ℝ] H₀) (hp : P^2 = P) (hn : P ≠ 0) (h₀ : ∀ x₀, ⟪P x₀, x₀ - P x₀⟫_ℝ = 0) : ‖P‖ = 1
```

## t42-distractors. The norm of a nonzero orthogonal projection · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, and let $P:H\to H$ be a continuous linear map with $P^2=P$. Suppose that $P\ne0$ and that $Px$ is orthogonal to $x-Px$ for every $x\in H$. Prove that $\|P\|=1$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (P : H →L[ℝ] H) (hp : P^2 = P) (hn : P ≠ 0) (h : ∀ x, ⟪P x, x - P x⟫_ℝ = 0) : ‖P‖ = 1
```

## t43-canonical. The nearest point in a closed subspace · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Prove that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0
```

## t43-paraphrased. The nearest point in a closed subspace · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Show that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0
```

## t43-shuffled. The nearest point in a closed subspace · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0
```

Let $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Prove that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.

## t43-renamed. The nearest point in a closed subspace · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Prove that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (M : Submodule ℝ H₀) (hc : IsClosed (M : Set H₀)) (x₀ : H₀) : (∃! p : M, ‖x₀ - (p : H₀)‖ = Metric.infDist x₀ (M : Set H₀)) ∧ ∀ p ∈ M, ‖x₀-p‖ = Metric.infDist x₀ (M : Set H₀) → ∀ y ∈ M, ⟪x₀-p, y⟫_ℝ = 0
```

## t43-distractors. The nearest point in a closed subspace · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $M$ be a closed linear subspace, and let $x\in H$. Prove that there exists a unique $p\in M$ satisfying $\|x-p\|=\inf_{m\in M}\|x-m\|$, and that $x-p$ is orthogonal to every element of $M$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) (hc : IsClosed (M : Set H)) (x : H) : (∃! p : M, ‖x - (p : H)‖ = Metric.infDist x (M : Set H)) ∧ ∀ p ∈ M, ‖x-p‖ = Metric.infDist x (M : Set H) → ∀ y ∈ M, ⟪x-p, y⟫_ℝ = 0
```

## t44-canonical. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Prove that $(M^\perp)^\perp=\overline M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure
```

## t44-paraphrased. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Show that $(M^\perp)^\perp=\overline M$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure
```

## t44-shuffled. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure
```

Let $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Prove that $(M^\perp)^\perp=\overline M$.

## t44-renamed. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Prove that $(M^\perp)^\perp=\overline M$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (M : Submodule ℝ H₀) : Mᗮᗮ = M.topologicalClosure
```

## t44-distractors. Closure of a subspace via orthogonal complements · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $M$ be a linear subspace of $H$. For any subset $S\subseteq H$, define $S^\perp=\{x\in H:\langle x,s\rangle=0\text{ for every }s\in S\}$. Prove that $(M^\perp)^\perp=\overline M$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (M : Submodule ℝ H) : Mᗮᗮ = M.topologicalClosure
```

## t45-canonical. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

Let $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Prove that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Prove that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] (n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))
```

## t45-paraphrased. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

Consider $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Show that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Show that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] (n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))
```

## t45-shuffled. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] (n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))
```

Let $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Prove that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Prove that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.

## t45-renamed. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

Let $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Prove that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Prove that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] (n₀ : ℕ) (e : Fin n₀ → H₀) (h₀ : Orthonormal ℝ e) (x₀ : H₀) : (∑ i, |⟪x₀, e i⟫_ℝ|^2) ≤ ‖x₀‖^2 ∧ ((∑ i, |⟪x₀, e i⟫_ℝ|^2) = ‖x₀‖^2 ↔ x₀ ∈ Submodule.span ℝ (Set.range e))
```

## t45-distractors. Bessel’s inequality for a finite orthonormal family · Functional Analysis · — · holdout

Let $H$ be a real inner product space, let $e_1,\ldots,e_n$ be an orthonormal family in $H$, and let $x\in H$. Prove that $\sum_{k=1}^{n}|\langle x,e_k\rangle|^2\le\|x\|^2$. Prove that equality holds if and only if $x$ belongs to the linear span of $e_1,\ldots,e_n$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] (n : ℕ) (e : Fin n → H) (h : Orthonormal ℝ e) (x : H) : (∑ i, |⟪x, e i⟫_ℝ|^2) ≤ ‖x‖^2 ∧ ((∑ i, |⟪x, e i⟫_ℝ|^2) = ‖x‖^2 ↔ x ∈ Submodule.span ℝ (Set.range e))
```

## t46-canonical. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

Let $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Prove that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0
```

## t46-paraphrased. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

Consider $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Show that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0
```

## t46-shuffled. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0
```

Let $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Prove that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.

## t46-renamed. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

Let $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Prove that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (e : ℕ → H₀) (h₀ : Orthonormal ℝ e) (x₀ : H₀) : ∃ p, HasSum (fun n₀ => ⟪x₀, e n₀⟫_ℝ • e n₀) p ∧ ∀ n₀, ⟪x₀-p, e n₀⟫_ℝ = 0
```

## t46-distractors. Convergence of the series of orthogonal components · Functional Analysis · — · pilot

Let $H$ be a real Hilbert space, let $(e_n)_{n\ge 0}$ be an orthonormal sequence in $H$, and let $x\in H$. Prove that $\sum_{n=0}^{\infty}\langle x,e_n\rangle e_n$ converges in norm to a vector $p$ and that $x-p$ is orthogonal to each $e_n$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) (x : H) : ∃ p, HasSum (fun n => ⟪x, e n⟫_ℝ • e n) p ∧ ∀ n, ⟪x-p, e n⟫_ℝ = 0
```

## t47-canonical. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Prove that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2
```

## t47-paraphrased. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Show that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2
```

## t47-shuffled. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2
```

Let $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Prove that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.

## t47-renamed. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Prove that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (u₀ : ℕ → H₀) (h₀ : Pairwise (fun i j => ⟪u₀ i, u₀ j⟫_ℝ = 0)) : (Summable u₀ ↔ Summable (fun n₀ => ‖u₀ n₀‖^2)) ∧ ∀ s, HasSum u₀ s → ‖s‖^2 = ∑' n₀, ‖u₀ n₀‖^2
```

## t47-distractors. Orthogonal vectors and convergence of their sum · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(u_n)_{n\ge 0}$ be a sequence of pairwise orthogonal vectors. Prove that $\sum_{n=0}^{\infty}u_n$ converges in norm if and only if $\sum_{n=0}^{\infty}\|u_n\|^2<\infty$. When the series converges to $s\in H$, prove that $\|s\|^2=\sum_{n=0}^{\infty}\|u_n\|^2$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (h : Pairwise (fun i j => ⟪u i, u j⟫_ℝ = 0)) : (Summable u ↔ Summable (fun n => ‖u n‖^2)) ∧ ∀ s, HasSum u s → ‖s‖^2 = ∑' n, ‖u n‖^2
```

## t48-canonical. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Prove that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)
```

## t48-paraphrased. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Show that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)
```

## t48-shuffled. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)
```

Let $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Prove that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.

## t48-renamed. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Prove that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (e : ℕ → H₀) (h₀ : Orthonormal ℝ e) : (∀ l : H₀ →L[ℝ] ℝ, Tendsto (fun n₀ => l (e n₀)) atTop (𝓝 0)) ∧ ¬ ∃ (φ₀ : ℕ → ℕ) (x₀ : H₀), StrictMono φ₀ ∧ Tendsto (e ∘ φ₀) atTop (𝓝 x₀)
```

## t48-distractors. Weak convergence of an orthonormal sequence · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space and let $(e_n)_{n\ge 0}$ be an orthonormal sequence. Prove that $\ell(e_n)\to0$ for every continuous linear functional $\ell:H\to\mathbb R$. Prove also that $(e_n)$ has no norm-convergent subsequence.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (e : ℕ → H) (h : Orthonormal ℝ e) : (∀ l : H →L[ℝ] ℝ, Tendsto (fun n => l (e n)) atTop (𝓝 0)) ∧ ¬ ∃ (φ : ℕ → ℕ) (x : H), StrictMono φ ∧ Tendsto (e ∘ φ) atTop (𝓝 x)
```

## t49-canonical. Weak convergence with convergence of norms · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Suppose that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Prove that $\|x_n-x\|\to0$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)
```

## t49-paraphrased. Weak convergence with convergence of norms · Functional Analysis · — · holdout

Consider $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Assume that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Show that $\|x_n-x\|\to0$.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)
```

## t49-shuffled. Weak convergence with convergence of norms · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)
```

Let $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Suppose that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Prove that $\|x_n-x\|\to0$.

## t49-renamed. Weak convergence with convergence of norms · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Suppose that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Prove that $\|x_n-x\|\to0$.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (u₀ : ℕ → H₀) (x₀ : H₀) (h₀ : ∀ y, Tendsto (fun n₀ => ⟪u₀ n₀, y⟫_ℝ) atTop (𝓝 ⟪x₀, y⟫_ℝ)) (hn : Tendsto (fun n₀ => ‖u₀ n₀‖) atTop (𝓝 ‖x₀‖)) : Tendsto u₀ atTop (𝓝 x₀)
```

## t49-distractors. Weak convergence with convergence of norms · Functional Analysis · — · holdout

Let $H$ be a real Hilbert space, let $(x_n)_{n\ge 0}$ be a sequence in $H$, and let $x\in H$. Suppose that $\langle x_n,y\rangle\to\langle x,y\rangle$ for every $y\in H$ and that $\|x_n\|\to\|x\|$. Prove that $\|x_n-x\|\to0$.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (u : ℕ → H) (x : H) (h : ∀ y, Tendsto (fun n => ⟪u n, y⟫_ℝ) atTop (𝓝 ⟪x, y⟫_ℝ)) (hn : Tendsto (fun n => ‖u n‖) atTop (𝓝 ‖x‖)) : Tendsto u atTop (𝓝 x)
```

## t50-canonical. Kernel of the adjoint and the range · Functional Analysis · — · holdout

Let $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Prove that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)
```

## t50-paraphrased. Kernel of the adjoint and the range · Functional Analysis · — · holdout

Consider $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Show that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)
```

## t50-shuffled. Kernel of the adjoint and the range · Functional Analysis · — · holdout

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)
```

Let $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Prove that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.

## t50-renamed. Kernel of the adjoint and the range · Functional Analysis · — · holdout

Let $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Prove that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.

```lean
theorem claimAlt (H₀ : Type*) [NormedAddCommGroup H₀] [InnerProductSpace ℝ H₀] [CompleteSpace H₀] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T₀ : H₀ →L[ℝ] K) : LinearMap.ker (T₀.adjoint.toLinearMap) = (LinearMap.range T₀.toLinearMap)ᗮ ∧ (Dense (Set.range T₀) ↔ Function.Injective T₀.adjoint)
```

## t50-distractors. Kernel of the adjoint and the range · Functional Analysis · — · holdout

Let $H$ and $K$ be real Hilbert spaces, and let $T:H\to K$ be a continuous linear operator with adjoint $T^*:K\to H$, characterized by $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in H$, $y\in K$. Prove that $\ker T^*=(T(H))^\perp$. Deduce that $T(H)$ is dense in $K$ if and only if $T^*$ is injective.
The integer 17 is prime.

```lean
theorem goal (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H] (K : Type*) [NormedAddCommGroup K] [InnerProductSpace ℝ K] [CompleteSpace K] (T : H →L[ℝ] K) : LinearMap.ker (T.adjoint.toLinearMap) = (LinearMap.range T.toLinearMap)ᗮ ∧ (Dense (Set.range T) ↔ Function.Injective T.adjoint)
```

