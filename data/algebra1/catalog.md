# algebra1 · All formulations

English summaries with the exact Lean goals. For the original prompts, including wording and block order, see [index.jsonl](index.jsonl) and the generator.

## G1_01-canonical. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_01_unique_one {G : Type*} [Group G] (e₁ e₂ : G) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_01-paraphrased. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_01_unique_one {G : Type*} [Group G] (e₁ e₂ : G) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_01-shuffled. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_01_unique_one {G : Type*} [Group G] (e₁ e₂ : G) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_01-renamed. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (e₁ e₂ : G₀) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_01-distractors. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_01_unique_one {G : Type*} [Group G] (e₁ e₂ : G) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_02-canonical. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_02_unique_inv {G : Type*} [Group G] (g x y : G) (h1 : g * x = 1) (h2 : g * y = 1) : x = y
```

## G1_02-paraphrased. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_02_unique_inv {G : Type*} [Group G] (g x y : G) (h1 : g * x = 1) (h2 : g * y = 1) : x = y
```

## G1_02-shuffled. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_02_unique_inv {G : Type*} [Group G] (g x y : G) (h1 : g * x = 1) (h2 : g * y = 1) : x = y
```

## G1_02-renamed. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g x₀ y : G₀) (h1 : g * x₀ = 1) (h2 : g * y = 1) : x₀ = y
```

## G1_02-distractors. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_02_unique_inv {G : Type*} [Group G] (g x y : G) (h1 : g * x = 1) (h2 : g * y = 1) : x = y
```

## G1_03-canonical. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_03_inv_inv {G : Type*} [Group G] (g : G) : (g⁻¹)⁻¹ = g
```

## G1_03-paraphrased. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_03_inv_inv {G : Type*} [Group G] (g : G) : (g⁻¹)⁻¹ = g
```

## G1_03-shuffled. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_03_inv_inv {G : Type*} [Group G] (g : G) : (g⁻¹)⁻¹ = g
```

## G1_03-renamed. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g : G₀) : (g⁻¹)⁻¹ = g
```

## G1_03-distractors. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_03_inv_inv {G : Type*} [Group G] (g : G) : (g⁻¹)⁻¹ = g
```

## G1_04-canonical. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_04_inv_mul {G : Type*} [Group G] (g h : G) : (g * h)⁻¹ = h⁻¹ * g⁻¹
```

## G1_04-paraphrased. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_04_inv_mul {G : Type*} [Group G] (g h : G) : (g * h)⁻¹ = h⁻¹ * g⁻¹
```

## G1_04-shuffled. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_04_inv_mul {G : Type*} [Group G] (g h : G) : (g * h)⁻¹ = h⁻¹ * g⁻¹
```

## G1_04-renamed. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g h₀ : G₀) : (g * h₀)⁻¹ = h₀⁻¹ * g⁻¹
```

## G1_04-distractors. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_04_inv_mul {G : Type*} [Group G] (g h : G) : (g * h)⁻¹ = h⁻¹ * g⁻¹
```

## G1_05-canonical. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_05_exp_two_abelian {G : Type*} [Group G] (h : ∀ g : G, g * g = 1) : ∀ a b : G, a * b = b * a
```

## G1_05-paraphrased. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_05_exp_two_abelian {G : Type*} [Group G] (h : ∀ g : G, g * g = 1) : ∀ a b : G, a * b = b * a
```

## G1_05-shuffled. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_05_exp_two_abelian {G : Type*} [Group G] (h : ∀ g : G, g * g = 1) : ∀ a b : G, a * b = b * a
```

## G1_05-renamed. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (h₀ : ∀ g : G₀, g * g = 1) : ∀ a₀ b : G₀, a₀ * b = b * a₀
```

## G1_05-distractors. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_05_exp_two_abelian {G : Type*} [Group G] (h : ∀ g : G, g * g = 1) : ∀ a b : G, a * b = b * a
```

## G1_06-canonical. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_06_cancel_left {G : Type*} [Group G] (a b c : G) (h : a * b = a * c) : b = c
```

## G1_06-paraphrased. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_06_cancel_left {G : Type*} [Group G] (a b c : G) (h : a * b = a * c) : b = c
```

## G1_06-shuffled. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_06_cancel_left {G : Type*} [Group G] (a b c : G) (h : a * b = a * c) : b = c
```

## G1_06-renamed. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b c : G₀) (h₀ : a₀ * b = a₀ * c) : b = c
```

## G1_06-distractors. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_06_cancel_left {G : Type*} [Group G] (a b c : G) (h : a * b = a * c) : b = c
```

## G1_07-canonical. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_07_equations_unique {G : Type*} [Group G] (a b : G) : (∃! x : G, a * x = b) ∧ (∃! y : G, y * a = b)
```

## G1_07-paraphrased. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_07_equations_unique {G : Type*} [Group G] (a b : G) : (∃! x : G, a * x = b) ∧ (∃! y : G, y * a = b)
```

## G1_07-shuffled. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_07_equations_unique {G : Type*} [Group G] (a b : G) : (∃! x : G, a * x = b) ∧ (∃! y : G, y * a = b)
```

## G1_07-renamed. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) : (∃! x₀ : G₀, a₀ * x₀ = b) ∧ (∃! y : G₀, y * a₀ = b)
```

## G1_07-distractors. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_07_equations_unique {G : Type*} [Group G] (a b : G) : (∃! x : G, a * x = b) ∧ (∃! y : G, y * a = b)
```

## G1_08-canonical. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_08_order_inv {G : Type*} [Group G] (g : G) : orderOf g⁻¹ = orderOf g
```

## G1_08-paraphrased. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_08_order_inv {G : Type*} [Group G] (g : G) : orderOf g⁻¹ = orderOf g
```

## G1_08-shuffled. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_08_order_inv {G : Type*} [Group G] (g : G) : orderOf g⁻¹ = orderOf g
```

## G1_08-renamed. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g : G₀) : orderOf g⁻¹ = orderOf g
```

## G1_08-distractors. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_08_order_inv {G : Type*} [Group G] (g : G) : orderOf g⁻¹ = orderOf g
```

## G1_09-canonical. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_09_order_mul_comm {G : Type*} [Group G] (g h : G) : orderOf (g * h) = orderOf (h * g)
```

## G1_09-paraphrased. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_09_order_mul_comm {G : Type*} [Group G] (g h : G) : orderOf (g * h) = orderOf (h * g)
```

## G1_09-shuffled. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_09_order_mul_comm {G : Type*} [Group G] (g h : G) : orderOf (g * h) = orderOf (h * g)
```

## G1_09-renamed. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g h₀ : G₀) : orderOf (g * h₀) = orderOf (h₀ * g)
```

## G1_09-distractors. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_09_order_mul_comm {G : Type*} [Group G] (g h : G) : orderOf (g * h) = orderOf (h * g)
```

## G1_10-canonical. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_10_order_mul_coprime {G : Type*} [Group G] (g h : G)
    (h1 : g * h = h * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h)) : orderOf (g * h) = orderOf g * orderOf h
```

## G1_10-paraphrased. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_10_order_mul_coprime {G : Type*} [Group G] (g h : G)
    (h1 : g * h = h * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h)) : orderOf (g * h) = orderOf g * orderOf h
```

## G1_10-shuffled. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_10_order_mul_coprime {G : Type*} [Group G] (g h : G)
    (h1 : g * h = h * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h)) : orderOf (g * h) = orderOf g * orderOf h
```

## G1_10-renamed. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g h₀ : G₀)
    (h1 : g * h₀ = h₀ * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h₀)) : orderOf (g * h₀) = orderOf g * orderOf h₀
```

## G1_10-distractors. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_10_order_mul_coprime {G : Type*} [Group G] (g h : G)
    (h1 : g * h = h * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h)) : orderOf (g * h) = orderOf g * orderOf h
```

## G2_01-canonical. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_01_abelian_sq_iff {G : Type*} [Group G] : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^2 = a^2 * b^2)
```

## G2_01-paraphrased. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_01_abelian_sq_iff {G : Type*} [Group G] : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^2 = a^2 * b^2)
```

## G2_01-shuffled. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_01_abelian_sq_iff {G : Type*} [Group G] : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^2 = a^2 * b^2)
```

## G2_01-renamed. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] : (∀ a₀ b : G₀, a₀ * b = b * a₀) ↔ (∀ a₀ b : G₀, (a₀ * b)^2 = a₀^2 * b^2)
```

## G2_01-distractors. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_01_abelian_sq_iff {G : Type*} [Group G] : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^2 = a^2 * b^2)
```

## G2_02-canonical. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_02_abelian_pow_iff {G : Type*} [Group G] (n : ℤ) : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^n = a^n * b^n ∧ (a * b)^(n+1) = a^(n+1) * b^(n+1) ∧ (a * b)^(n+2) = a^(n+2) * b^(n+2))
```

## G2_02-paraphrased. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_02_abelian_pow_iff {G : Type*} [Group G] (n : ℤ) : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^n = a^n * b^n ∧ (a * b)^(n+1) = a^(n+1) * b^(n+1) ∧ (a * b)^(n+2) = a^(n+2) * b^(n+2))
```

## G2_02-shuffled. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_02_abelian_pow_iff {G : Type*} [Group G] (n : ℤ) : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^n = a^n * b^n ∧ (a * b)^(n+1) = a^(n+1) * b^(n+1) ∧ (a * b)^(n+2) = a^(n+2) * b^(n+2))
```

## G2_02-renamed. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (n₀ : ℤ) : (∀ a₀ b : G₀, a₀ * b = b * a₀) ↔ (∀ a₀ b : G₀, (a₀ * b)^n₀ = a₀^n₀ * b^n₀ ∧ (a₀ * b)^(n₀+1) = a₀^(n₀+1) * b^(n₀+1) ∧ (a₀ * b)^(n₀+2) = a₀^(n₀+2) * b^(n₀+2))
```

## G2_02-distractors. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_02_abelian_pow_iff {G : Type*} [Group G] (n : ℤ) : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^n = a^n * b^n ∧ (a * b)^(n+1) = a^(n+1) * b^(n+1) ∧ (a * b)^(n+2) = a^(n+2) * b^(n+2))
```

## G2_03-canonical. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_03_conj_pow {G : Type*} [Group G] (a b : G) (n : ℤ) : (a * b * a⁻¹)^n = a * b^n * a⁻¹
```

## G2_03-paraphrased. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_03_conj_pow {G : Type*} [Group G] (a b : G) (n : ℤ) : (a * b * a⁻¹)^n = a * b^n * a⁻¹
```

## G2_03-shuffled. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_03_conj_pow {G : Type*} [Group G] (a b : G) (n : ℤ) : (a * b * a⁻¹)^n = a * b^n * a⁻¹
```

## G2_03-renamed. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) (n₀ : ℤ) : (a₀ * b * a₀⁻¹)^n₀ = a₀ * b^n₀ * a₀⁻¹
```

## G2_03-distractors. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_03_conj_pow {G : Type*} [Group G] (a b : G) (n : ℤ) : (a * b * a⁻¹)^n = a * b^n * a⁻¹
```

## G2_04-canonical. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_04_conj_order_divides_48 {G : Type*} [Group G] (a b : G) (h1 : a^2 = 1) (h2 : a * b * a⁻¹ = b^7) : b^48 = 1
```

## G2_04-paraphrased. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_04_conj_order_divides_48 {G : Type*} [Group G] (a b : G) (h1 : a^2 = 1) (h2 : a * b * a⁻¹ = b^7) : b^48 = 1
```

## G2_04-shuffled. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_04_conj_order_divides_48 {G : Type*} [Group G] (a b : G) (h1 : a^2 = 1) (h2 : a * b * a⁻¹ = b^7) : b^48 = 1
```

## G2_04-renamed. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) (h1 : a₀^2 = 1) (h2 : a₀ * b * a₀⁻¹ = b^7) : b^48 = 1
```

## G2_04-distractors. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_04_conj_order_divides_48 {G : Type*} [Group G] (a b : G) (h1 : a^2 = 1) (h2 : a * b * a⁻¹ = b^7) : b^48 = 1
```

## G2_05-canonical. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_05_triangle_group {G : Type*} [Group G] (x y : G) (h1 : x^2 = 1) (h2 : y^2 = 1) (h3 : (x * y)^3 = 1) : Finite (Subgroup.closure ({x, y} : Set G)) ∧ Nat.card (Subgroup.closure ({x, y} : Set G)) ∣ 6
```

## G2_05-paraphrased. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_05_triangle_group {G : Type*} [Group G] (x y : G) (h1 : x^2 = 1) (h2 : y^2 = 1) (h3 : (x * y)^3 = 1) : Finite (Subgroup.closure ({x, y} : Set G)) ∧ Nat.card (Subgroup.closure ({x, y} : Set G)) ∣ 6
```

## G2_05-shuffled. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_05_triangle_group {G : Type*} [Group G] (x y : G) (h1 : x^2 = 1) (h2 : y^2 = 1) (h3 : (x * y)^3 = 1) : Finite (Subgroup.closure ({x, y} : Set G)) ∧ Nat.card (Subgroup.closure ({x, y} : Set G)) ∣ 6
```

## G2_05-renamed. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (x₀ y : G₀) (h1 : x₀^2 = 1) (h2 : y^2 = 1) (h3 : (x₀ * y)^3 = 1) : Finite (Subgroup.closure ({x₀, y} : Set G₀)) ∧ Nat.card (Subgroup.closure ({x₀, y} : Set G₀)) ∣ 6
```

## G2_05-distractors. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_05_triangle_group {G : Type*} [Group G] (x y : G) (h1 : x^2 = 1) (h2 : y^2 = 1) (h3 : (x * y)^3 = 1) : Finite (Subgroup.closure ({x, y} : Set G)) ∧ Nat.card (Subgroup.closure ({x, y} : Set G)) ∣ 6
```

## G2_06-canonical. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_06_pow_card {G : Type*} [Group G] (g : G) [Fintype G] : g ^ (Fintype.card G) = 1
```

## G2_06-paraphrased. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_06_pow_card {G : Type*} [Group G] (g : G) [Fintype G] : g ^ (Fintype.card G) = 1
```

## G2_06-shuffled. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_06_pow_card {G : Type*} [Group G] (g : G) [Fintype G] : g ^ (Fintype.card G) = 1
```

## G2_06-renamed. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g : G₀) [Fintype G₀] : g ^ (Fintype.card G₀) = 1
```

## G2_06-distractors. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_06_pow_card {G : Type*} [Group G] (g : G) [Fintype G] : g ^ (Fintype.card G) = 1
```

## G2_07-canonical. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_07_exists_order_two {G : Type*} [Group G] [Fintype G] (h : Even (Fintype.card G)) : ∃ g : G, g ≠ 1 ∧ g^2 = 1
```

## G2_07-paraphrased. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_07_exists_order_two {G : Type*} [Group G] [Fintype G] (h : Even (Fintype.card G)) : ∃ g : G, g ≠ 1 ∧ g^2 = 1
```

## G2_07-shuffled. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_07_exists_order_two {G : Type*} [Group G] [Fintype G] (h : Even (Fintype.card G)) : ∃ g : G, g ≠ 1 ∧ g^2 = 1
```

## G2_07-renamed. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] [Fintype G₀] (h₀ : Even (Fintype.card G₀)) : ∃ g : G₀, g ≠ 1 ∧ g^2 = 1
```

## G2_07-distractors. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_07_exists_order_two {G : Type*} [Group G] [Fintype G] (h : Even (Fintype.card G)) : ∃ g : G, g ≠ 1 ∧ g^2 = 1
```

## G2_08-canonical. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_08_prod_all {G : Type*} [CommGroup G] [Fintype G] (f : G) (h1 : f ≠ 1 ∧ f^2 = 1) (h2 : ∀ g : G, g ≠ 1 ∧ g^2 = 1 → g = f) : (Finset.univ.prod (fun g : G => g)) = f
```

## G2_08-paraphrased. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_08_prod_all {G : Type*} [CommGroup G] [Fintype G] (f : G) (h1 : f ≠ 1 ∧ f^2 = 1) (h2 : ∀ g : G, g ≠ 1 ∧ g^2 = 1 → g = f) : (Finset.univ.prod (fun g : G => g)) = f
```

## G2_08-shuffled. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_08_prod_all {G : Type*} [CommGroup G] [Fintype G] (f : G) (h1 : f ≠ 1 ∧ f^2 = 1) (h2 : ∀ g : G, g ≠ 1 ∧ g^2 = 1 → g = f) : (Finset.univ.prod (fun g : G => g)) = f
```

## G2_08-renamed. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [CommGroup G₀] [Fintype G₀] (f₀ : G₀) (h1 : f₀ ≠ 1 ∧ f₀^2 = 1) (h2 : ∀ g : G₀, g ≠ 1 ∧ g^2 = 1 → g = f₀) : (Finset.univ.prod (fun g : G₀ => g)) = f₀
```

## G2_08-distractors. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_08_prod_all {G : Type*} [CommGroup G] [Fintype G] (f : G) (h1 : f ≠ 1 ∧ f^2 = 1) (h2 : ∀ g : G, g ≠ 1 ∧ g^2 = 1 → g = f) : (Finset.univ.prod (fun g : G => g)) = f
```

## G2_09-canonical. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_09_commutator_eq_one {G : Type*} [Group G] (a b : G) : a * b * a⁻¹ * b⁻¹ = 1 ↔ a * b = b * a
```

## G2_09-paraphrased. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_09_commutator_eq_one {G : Type*} [Group G] (a b : G) : a * b * a⁻¹ * b⁻¹ = 1 ↔ a * b = b * a
```

## G2_09-shuffled. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_09_commutator_eq_one {G : Type*} [Group G] (a b : G) : a * b * a⁻¹ * b⁻¹ = 1 ↔ a * b = b * a
```

## G2_09-renamed. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) : a₀ * b * a₀⁻¹ * b⁻¹ = 1 ↔ a₀ * b = b * a₀
```

## G2_09-distractors. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_09_commutator_eq_one {G : Type*} [Group G] (a b : G) : a * b * a⁻¹ * b⁻¹ = 1 ↔ a * b = b * a
```

## G2_10-canonical. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_10_commutator_inv {G : Type*} [Group G] (a b : G) : (a * b * a⁻¹ * b⁻¹)⁻¹ = b * a * b⁻¹ * a⁻¹
```

## G2_10-paraphrased. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_10_commutator_inv {G : Type*} [Group G] (a b : G) : (a * b * a⁻¹ * b⁻¹)⁻¹ = b * a * b⁻¹ * a⁻¹
```

## G2_10-shuffled. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_10_commutator_inv {G : Type*} [Group G] (a b : G) : (a * b * a⁻¹ * b⁻¹)⁻¹ = b * a * b⁻¹ * a⁻¹
```

## G2_10-renamed. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) : (a₀ * b * a₀⁻¹ * b⁻¹)⁻¹ = b * a₀ * b⁻¹ * a₀⁻¹
```

## G2_10-distractors. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_10_commutator_inv {G : Type*} [Group G] (a b : G) : (a * b * a⁻¹ * b⁻¹)⁻¹ = b * a * b⁻¹ * a⁻¹
```

## G3_01-canonical. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_01_conj_aut {G : Type*} [Group G] (g : G) : ∃ φ : G ≃* G, ∀ x : G, φ x = g * x * g⁻¹
```

## G3_01-paraphrased. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_01_conj_aut {G : Type*} [Group G] (g : G) : ∃ φ : G ≃* G, ∀ x : G, φ x = g * x * g⁻¹
```

## G3_01-shuffled. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_01_conj_aut {G : Type*} [Group G] (g : G) : ∃ φ : G ≃* G, ∀ x : G, φ x = g * x * g⁻¹
```

## G3_01-renamed. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g : G₀) : ∃ φ₀ : G₀ ≃* G₀, ∀ x₀ : G₀, φ₀ x₀ = g * x₀ * g⁻¹
```

## G3_01-distractors. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_01_conj_aut {G : Type*} [Group G] (g : G) : ∃ φ : G ≃* G, ∀ x : G, φ x = g * x * g⁻¹
```

## G3_02-canonical. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_02_order_conj {G : Type*} [Group G] (g h : G) : orderOf (g * h * g⁻¹) = orderOf h
```

## G3_02-paraphrased. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_02_order_conj {G : Type*} [Group G] (g h : G) : orderOf (g * h * g⁻¹) = orderOf h
```

## G3_02-shuffled. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_02_order_conj {G : Type*} [Group G] (g h : G) : orderOf (g * h * g⁻¹) = orderOf h
```

## G3_02-renamed. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (g h₀ : G₀) : orderOf (g * h₀ * g⁻¹) = orderOf h₀
```

## G3_02-distractors. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_02_order_conj {G : Type*} [Group G] (g h : G) : orderOf (g * h * g⁻¹) = orderOf h
```

## G3_03-canonical. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_03_commutator_normal {G : Type*} [Group G] : (commutator G).Normal
```

## G3_03-paraphrased. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_03_commutator_normal {G : Type*} [Group G] : (commutator G).Normal
```

## G3_03-shuffled. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_03_commutator_normal {G : Type*} [Group G] : (commutator G).Normal
```

## G3_03-renamed. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] : (commutator G₀).Normal
```

## G3_03-distractors. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_03_commutator_normal {G : Type*} [Group G] : (commutator G).Normal
```

## G3_04-canonical. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_04_quotient_abelian {G : Type*} [Group G] : ∀ a b : G ⧸ commutator G, a * b = b * a
```

## G3_04-paraphrased. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_04_quotient_abelian {G : Type*} [Group G] : ∀ a b : G ⧸ commutator G, a * b = b * a
```

## G3_04-shuffled. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_04_quotient_abelian {G : Type*} [Group G] : ∀ a b : G ⧸ commutator G, a * b = b * a
```

## G3_04-renamed. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] : ∀ a₀ b : G₀ ⧸ commutator G₀, a₀ * b = b * a₀
```

## G3_04-distractors. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_04_quotient_abelian {G : Type*} [Group G] : ∀ a b : G ⧸ commutator G, a * b = b * a
```

## G3_05-canonical. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_05_commutator_le_normal {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (h : ∀ a b : G ⧸ N, a * b = b * a) : commutator G ≤ N
```

## G3_05-paraphrased. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_05_commutator_le_normal {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (h : ∀ a b : G ⧸ N, a * b = b * a) : commutator G ≤ N
```

## G3_05-shuffled. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_05_commutator_le_normal {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (h : ∀ a b : G ⧸ N, a * b = b * a) : commutator G ≤ N
```

## G3_05-renamed. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (N : Subgroup G₀) [N.Normal] (h₀ : ∀ a₀ b : G₀ ⧸ N, a₀ * b = b * a₀) : commutator G₀ ≤ N
```

## G3_05-distractors. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_05_commutator_le_normal {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (h : ∀ a b : G ⧸ N, a * b = b * a) : commutator G ≤ N
```

## G3_06-canonical. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_06_commutator_mul_right {G : Type*} [Group G] (a b c : G) : (a * (b * c) * a⁻¹ * (b * c)⁻¹) =
      (a * b * a⁻¹ * b⁻¹) * (b * (a * c * a⁻¹ * c⁻¹) * b⁻¹)
```

## G3_06-paraphrased. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_06_commutator_mul_right {G : Type*} [Group G] (a b c : G) : (a * (b * c) * a⁻¹ * (b * c)⁻¹) =
      (a * b * a⁻¹ * b⁻¹) * (b * (a * c * a⁻¹ * c⁻¹) * b⁻¹)
```

## G3_06-shuffled. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_06_commutator_mul_right {G : Type*} [Group G] (a b c : G) : (a * (b * c) * a⁻¹ * (b * c)⁻¹) =
      (a * b * a⁻¹ * b⁻¹) * (b * (a * c * a⁻¹ * c⁻¹) * b⁻¹)
```

## G3_06-renamed. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b c : G₀) : (a₀ * (b * c) * a₀⁻¹ * (b * c)⁻¹) =
      (a₀ * b * a₀⁻¹ * b⁻¹) * (b * (a₀ * c * a₀⁻¹ * c⁻¹) * b⁻¹)
```

## G3_06-distractors. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_06_commutator_mul_right {G : Type*} [Group G] (a b c : G) : (a * (b * c) * a⁻¹ * (b * c)⁻¹) =
      (a * b * a⁻¹ * b⁻¹) * (b * (a * c * a⁻¹ * c⁻¹) * b⁻¹)
```

## G3_07-canonical. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_07_commutator_mul {G : Type*} [Group G] (a b c : G) : ((a * b) * c * (a * b)⁻¹ * c⁻¹) =
      (a * (b * c * b⁻¹ * c⁻¹) * a⁻¹) * (a * c * a⁻¹ * c⁻¹)
```

## G3_07-paraphrased. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_07_commutator_mul {G : Type*} [Group G] (a b c : G) : ((a * b) * c * (a * b)⁻¹ * c⁻¹) =
      (a * (b * c * b⁻¹ * c⁻¹) * a⁻¹) * (a * c * a⁻¹ * c⁻¹)
```

## G3_07-shuffled. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_07_commutator_mul {G : Type*} [Group G] (a b c : G) : ((a * b) * c * (a * b)⁻¹ * c⁻¹) =
      (a * (b * c * b⁻¹ * c⁻¹) * a⁻¹) * (a * c * a⁻¹ * c⁻¹)
```

## G3_07-renamed. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b c : G₀) : ((a₀ * b) * c * (a₀ * b)⁻¹ * c⁻¹) =
      (a₀ * (b * c * b⁻¹ * c⁻¹) * a₀⁻¹) * (a₀ * c * a₀⁻¹ * c⁻¹)
```

## G3_07-distractors. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_07_commutator_mul {G : Type*} [Group G] (a b c : G) : ((a * b) * c * (a * b)⁻¹ * c⁻¹) =
      (a * (b * c * b⁻¹ * c⁻¹) * a⁻¹) * (a * c * a⁻¹ * c⁻¹)
```

## G3_08-canonical. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_08_commutator_pow {G : Type*} [Group G] (a b : G) (n m : ℤ)
    (h1 : (a * b * a⁻¹ * b⁻¹) * a = a * (a * b * a⁻¹ * b⁻¹))
    (h2 : (a * b * a⁻¹ * b⁻¹) * b = b * (a * b * a⁻¹ * b⁻¹)) : (a^n * b^m * (a^n)⁻¹ * (b^m)⁻¹) = (a * b * a⁻¹ * b⁻¹)^(n * m)
```

## G3_08-paraphrased. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_08_commutator_pow {G : Type*} [Group G] (a b : G) (n m : ℤ)
    (h1 : (a * b * a⁻¹ * b⁻¹) * a = a * (a * b * a⁻¹ * b⁻¹))
    (h2 : (a * b * a⁻¹ * b⁻¹) * b = b * (a * b * a⁻¹ * b⁻¹)) : (a^n * b^m * (a^n)⁻¹ * (b^m)⁻¹) = (a * b * a⁻¹ * b⁻¹)^(n * m)
```

## G3_08-shuffled. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_08_commutator_pow {G : Type*} [Group G] (a b : G) (n m : ℤ)
    (h1 : (a * b * a⁻¹ * b⁻¹) * a = a * (a * b * a⁻¹ * b⁻¹))
    (h2 : (a * b * a⁻¹ * b⁻¹) * b = b * (a * b * a⁻¹ * b⁻¹)) : (a^n * b^m * (a^n)⁻¹ * (b^m)⁻¹) = (a * b * a⁻¹ * b⁻¹)^(n * m)
```

## G3_08-renamed. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (a₀ b : G₀) (n₀ m : ℤ)
    (h1 : (a₀ * b * a₀⁻¹ * b⁻¹) * a₀ = a₀ * (a₀ * b * a₀⁻¹ * b⁻¹))
    (h2 : (a₀ * b * a₀⁻¹ * b⁻¹) * b = b * (a₀ * b * a₀⁻¹ * b⁻¹)) : (a₀^n₀ * b^m * (a₀^n₀)⁻¹ * (b^m)⁻¹) = (a₀ * b * a₀⁻¹ * b⁻¹)^(n₀ * m)
```

## G3_08-distractors. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_08_commutator_pow {G : Type*} [Group G] (a b : G) (n m : ℤ)
    (h1 : (a * b * a⁻¹ * b⁻¹) * a = a * (a * b * a⁻¹ * b⁻¹))
    (h2 : (a * b * a⁻¹ * b⁻¹) * b = b * (a * b * a⁻¹ * b⁻¹)) : (a^n * b^m * (a^n)⁻¹ * (b^m)⁻¹) = (a * b * a⁻¹ * b⁻¹)^(n * m)
```

## G3_09-canonical. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_09_S3_commutator : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_09-paraphrased. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_09_S3_commutator : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_09-shuffled. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_09_S3_commutator : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_09-renamed. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_09-distractors. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_09_S3_commutator : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_10-canonical. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_10_dihedral_commutator (n : ℕ) (h : 0 < n) : commutator (DihedralGroup n) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n)) ^ 2} : Set (DihedralGroup n))
```

## G3_10-paraphrased. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_10_dihedral_commutator (n : ℕ) (h : 0 < n) : commutator (DihedralGroup n) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n)) ^ 2} : Set (DihedralGroup n))
```

## G3_10-shuffled. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_10_dihedral_commutator (n : ℕ) (h : 0 < n) : commutator (DihedralGroup n) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n)) ^ 2} : Set (DihedralGroup n))
```

## G3_10-renamed. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt (n₀ : ℕ) (h₀ : 0 < n₀) : commutator (DihedralGroup n₀) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n₀)) ^ 2} : Set (DihedralGroup n₀))
```

## G3_10-distractors. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_10_dihedral_commutator (n : ℕ) (h : 0 < n) : commutator (DihedralGroup n) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n)) ^ 2} : Set (DihedralGroup n))
```

## G4_01-canonical. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_01_center_normal {G : Type*} [Group G] : (Subgroup.center G).Normal
```

## G4_01-paraphrased. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_01_center_normal {G : Type*} [Group G] : (Subgroup.center G).Normal
```

## G4_01-shuffled. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_01_center_normal {G : Type*} [Group G] : (Subgroup.center G).Normal
```

## G4_01-renamed. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] : (Subgroup.center G₀).Normal
```

## G4_01-distractors. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_01_center_normal {G : Type*} [Group G] : (Subgroup.center G).Normal
```

## G4_02-canonical. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_02_quotient_center_cyclic {G : Type*} [Group G] (h : IsCyclic (G ⧸ Subgroup.center G)) : ∀ a b : G, a * b = b * a
```

## G4_02-paraphrased. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_02_quotient_center_cyclic {G : Type*} [Group G] (h : IsCyclic (G ⧸ Subgroup.center G)) : ∀ a b : G, a * b = b * a
```

## G4_02-shuffled. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_02_quotient_center_cyclic {G : Type*} [Group G] (h : IsCyclic (G ⧸ Subgroup.center G)) : ∀ a b : G, a * b = b * a
```

## G4_02-renamed. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (h₀ : IsCyclic (G₀ ⧸ Subgroup.center G₀)) : ∀ a₀ b : G₀, a₀ * b = b * a₀
```

## G4_02-distractors. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_02_quotient_center_cyclic {G : Type*} [Group G] (h : IsCyclic (G ⧸ Subgroup.center G)) : ∀ a b : G, a * b = b * a
```

## G4_03-canonical. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_03_pgroup_center_nontrivial {G : Type*} [Group G] [Fintype G] [Nontrivial G] (p : ℕ) [Fact (Nat.Prime p)] (h : IsPGroup p G) : ∃ g : G, g ≠ 1 ∧ g ∈ Subgroup.center G
```

## G4_03-paraphrased. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_03_pgroup_center_nontrivial {G : Type*} [Group G] [Fintype G] [Nontrivial G] (p : ℕ) [Fact (Nat.Prime p)] (h : IsPGroup p G) : ∃ g : G, g ≠ 1 ∧ g ∈ Subgroup.center G
```

## G4_03-shuffled. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_03_pgroup_center_nontrivial {G : Type*} [Group G] [Fintype G] [Nontrivial G] (p : ℕ) [Fact (Nat.Prime p)] (h : IsPGroup p G) : ∃ g : G, g ≠ 1 ∧ g ∈ Subgroup.center G
```

## G4_03-renamed. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] [Fintype G₀] [Nontrivial G₀] (p : ℕ) [Fact (Nat.Prime p)] (h₀ : IsPGroup p G₀) : ∃ g : G₀, g ≠ 1 ∧ g ∈ Subgroup.center G₀
```

## G4_03-distractors. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_03_pgroup_center_nontrivial {G : Type*} [Group G] [Fintype G] [Nontrivial G] (p : ℕ) [Fact (Nat.Prime p)] (h : IsPGroup p G) : ∃ g : G, g ≠ 1 ∧ g ∈ Subgroup.center G
```

## G4_04-canonical. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_04_pgroup_normal_center {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G) (N : Subgroup G) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G
```

## G4_04-paraphrased. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_04_pgroup_normal_center {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G) (N : Subgroup G) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G
```

## G4_04-shuffled. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_04_pgroup_normal_center {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G) (N : Subgroup G) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G
```

## G4_04-renamed. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] [Fintype G₀] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G₀) (N : Subgroup G₀) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G₀, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G₀
```

## G4_04-distractors. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_04_pgroup_normal_center {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G) (N : Subgroup G) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G
```

## G4_05-canonical. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_05_index_two_normal {G : Type*} [Group G] (H : Subgroup G) (h : H.index = 2) : H.Normal
```

## G4_05-paraphrased. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_05_index_two_normal {G : Type*} [Group G] (H : Subgroup G) (h : H.index = 2) : H.Normal
```

## G4_05-shuffled. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_05_index_two_normal {G : Type*} [Group G] (H : Subgroup G) (h : H.index = 2) : H.Normal
```

## G4_05-renamed. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (H₀ : Subgroup G₀) (h₀ : H₀.index = 2) : H₀.Normal
```

## G4_05-distractors. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_05_index_two_normal {G : Type*} [Group G] (H : Subgroup G) (h : H.index = 2) : H.Normal
```

## G4_06-canonical. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_06_normal_conj_eq {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (g : G) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_06-paraphrased. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_06_normal_conj_eq {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (g : G) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_06-shuffled. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_06_normal_conj_eq {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (g : G) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_06-renamed. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (N : Subgroup G₀) [N.Normal] (g : G₀) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_06-distractors. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_06_normal_conj_eq {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (g : G) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_07-canonical. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_07_inf_normal {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_07-paraphrased. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_07_inf_normal {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_07-shuffled. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_07_inf_normal {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_07-renamed. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (N₁ N₂ : Subgroup G₀) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_07-distractors. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_07_inf_normal {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_08-canonical. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_08_normal_disjoint_commute {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal]
    (h : N₁ ⊓ N₂ = ⊥) : ∀ a ∈ N₁, ∀ b ∈ N₂, a * b = b * a
```

## G4_08-paraphrased. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_08_normal_disjoint_commute {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal]
    (h : N₁ ⊓ N₂ = ⊥) : ∀ a ∈ N₁, ∀ b ∈ N₂, a * b = b * a
```

## G4_08-shuffled. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_08_normal_disjoint_commute {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal]
    (h : N₁ ⊓ N₂ = ⊥) : ∀ a ∈ N₁, ∀ b ∈ N₂, a * b = b * a
```

## G4_08-renamed. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] (N₁ N₂ : Subgroup G₀) [N₁.Normal] [N₂.Normal]
    (h₀ : N₁ ⊓ N₂ = ⊥) : ∀ a₀ ∈ N₁, ∀ b ∈ N₂, a₀ * b = b * a₀
```

## G4_08-distractors. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_08_normal_disjoint_commute {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal]
    (h : N₁ ⊓ N₂ = ⊥) : ∀ a ∈ N₁, ∀ b ∈ N₂, a * b = b * a
```

## G4_09-canonical. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_09_order_p_sq_abelian {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact p.Prime]
    (h : Fintype.card G = p^2) : ∀ a b : G, a * b = b * a
```

## G4_09-paraphrased. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_09_order_p_sq_abelian {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact p.Prime]
    (h : Fintype.card G = p^2) : ∀ a b : G, a * b = b * a
```

## G4_09-shuffled. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_09_order_p_sq_abelian {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact p.Prime]
    (h : Fintype.card G = p^2) : ∀ a b : G, a * b = b * a
```

## G4_09-renamed. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] [Fintype G₀] (p : ℕ) [Fact p.Prime]
    (h₀ : Fintype.card G₀ = p^2) : ∀ a₀ b : G₀, a₀ * b = b * a₀
```

## G4_09-distractors. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_09_order_p_sq_abelian {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact p.Prime]
    (h : Fintype.card G = p^2) : ∀ a b : G, a * b = b * a
```

## G4_10-canonical. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_10_order_two_p {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G = 2 * p) : IsCyclic G ∨ Nonempty (G ≃* DihedralGroup p)
```

## G4_10-paraphrased. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_10_order_two_p {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G = 2 * p) : IsCyclic G ∨ Nonempty (G ≃* DihedralGroup p)
```

## G4_10-shuffled. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_10_order_two_p {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G = 2 * p) : IsCyclic G ∨ Nonempty (G ≃* DihedralGroup p)
```

## G4_10-renamed. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] [Fintype G₀] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G₀ = 2 * p) : IsCyclic G₀ ∨ Nonempty (G₀ ≃* DihedralGroup p)
```

## G4_10-distractors. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_10_order_two_p {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G = 2 * p) : IsCyclic G ∨ Nonempty (G ≃* DihedralGroup p)
```

## G5_01-canonical. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_01_ker_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : (MonoidHom.ker φ).Normal
```

## G5_01-paraphrased. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_01_ker_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : (MonoidHom.ker φ).Normal
```

## G5_01-shuffled. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_01_ker_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : (MonoidHom.ker φ).Normal
```

## G5_01-renamed. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) : (MonoidHom.ker φ₀).Normal
```

## G5_01-distractors. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_01_ker_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : (MonoidHom.ker φ).Normal
```

## G5_02-canonical. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_02_range_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : ∃ K : Subgroup H, ∀ h : H, h ∈ K ↔ ∃ g : G, φ g = h
```

## G5_02-paraphrased. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_02_range_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : ∃ K : Subgroup H, ∀ h : H, h ∈ K ↔ ∃ g : G, φ g = h
```

## G5_02-shuffled. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_02_range_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : ∃ K : Subgroup H, ∀ h : H, h ∈ K ↔ ∃ g : G, φ g = h
```

## G5_02-renamed. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) : ∃ K : Subgroup H₀, ∀ h₀ : H₀, h₀ ∈ K ↔ ∃ g : G₀, φ₀ g = h₀
```

## G5_02-distractors. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_02_range_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : ∃ K : Subgroup H, ∀ h : H, h ∈ K ↔ ∃ g : G, φ g = h
```

## G5_03-canonical. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_03_first_iso {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : Nonempty (G ⧸ MonoidHom.ker φ ≃* MonoidHom.range φ)
```

## G5_03-paraphrased. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_03_first_iso {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : Nonempty (G ⧸ MonoidHom.ker φ ≃* MonoidHom.range φ)
```

## G5_03-shuffled. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_03_first_iso {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : Nonempty (G ⧸ MonoidHom.ker φ ≃* MonoidHom.range φ)
```

## G5_03-renamed. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) : Nonempty (G₀ ⧸ MonoidHom.ker φ₀ ≃* MonoidHom.range φ₀)
```

## G5_03-distractors. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_03_first_iso {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : Nonempty (G ⧸ MonoidHom.ker φ ≃* MonoidHom.range φ)
```

## G5_04-canonical. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_04_map_pow {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (g : G) (n : ℤ) : φ (g^n) = (φ g)^n
```

## G5_04-paraphrased. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_04_map_pow {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (g : G) (n : ℤ) : φ (g^n) = (φ g)^n
```

## G5_04-shuffled. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_04_map_pow {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (g : G) (n : ℤ) : φ (g^n) = (φ g)^n
```

## G5_04-renamed. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) (g : G₀) (n₀ : ℤ) : φ₀ (g^n₀) = (φ₀ g)^n₀
```

## G5_04-distractors. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_04_map_pow {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (g : G) (n : ℤ) : φ (g^n) = (φ g)^n
```

## G5_05-canonical. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_05_injective_ker {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Injective φ) : MonoidHom.ker φ = ⊥
```

## G5_05-paraphrased. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_05_injective_ker {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Injective φ) : MonoidHom.ker φ = ⊥
```

## G5_05-shuffled. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_05_injective_ker {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Injective φ) : MonoidHom.ker φ = ⊥
```

## G5_05-renamed. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀)
    (h₀ : Function.Injective φ₀) : MonoidHom.ker φ₀ = ⊥
```

## G5_05-distractors. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_05_injective_ker {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Injective φ) : MonoidHom.ker φ = ⊥
```

## G5_06-canonical. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_06_image_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (K : Subgroup G) : ∃ L : Subgroup H, ∀ h : H, h ∈ L ↔ ∃ g : G, g ∈ K ∧ φ g = h
```

## G5_06-paraphrased. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_06_image_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (K : Subgroup G) : ∃ L : Subgroup H, ∀ h : H, h ∈ L ↔ ∃ g : G, g ∈ K ∧ φ g = h
```

## G5_06-shuffled. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_06_image_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (K : Subgroup G) : ∃ L : Subgroup H, ∀ h : H, h ∈ L ↔ ∃ g : G, g ∈ K ∧ φ g = h
```

## G5_06-renamed. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) (K : Subgroup G₀) : ∃ L : Subgroup H₀, ∀ h₀ : H₀, h₀ ∈ L ↔ ∃ g : G₀, g ∈ K ∧ φ₀ g = h₀
```

## G5_06-distractors. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_06_image_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (K : Subgroup G) : ∃ L : Subgroup H, ∀ h : H, h ∈ L ↔ ∃ g : G, g ∈ K ∧ φ g = h
```

## G5_07-canonical. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_07_preimage_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (L : Subgroup H) : ∃ K : Subgroup G, ∀ g : G, g ∈ K ↔ φ g ∈ L
```

## G5_07-paraphrased. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_07_preimage_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (L : Subgroup H) : ∃ K : Subgroup G, ∀ g : G, g ∈ K ↔ φ g ∈ L
```

## G5_07-shuffled. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_07_preimage_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (L : Subgroup H) : ∃ K : Subgroup G, ∀ g : G, g ∈ K ↔ φ g ∈ L
```

## G5_07-renamed. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀) (L : Subgroup H₀) : ∃ K : Subgroup G₀, ∀ g : G₀, g ∈ K ↔ φ₀ g ∈ L
```

## G5_07-distractors. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_07_preimage_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (L : Subgroup H) : ∃ K : Subgroup G, ∀ g : G, g ∈ K ↔ φ g ∈ L
```

## G5_08-canonical. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_08_image_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Surjective φ)
    (K : Subgroup G) [K.Normal] : (K.map φ).Normal
```

## G5_08-paraphrased. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_08_image_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Surjective φ)
    (K : Subgroup G) [K.Normal] : (K.map φ).Normal
```

## G5_08-shuffled. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_08_image_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Surjective φ)
    (K : Subgroup G) [K.Normal] : (K.map φ).Normal
```

## G5_08-renamed. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀)
    (h₀ : Function.Surjective φ₀)
    (K : Subgroup G₀) [K.Normal] : (K.map φ₀).Normal
```

## G5_08-distractors. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_08_image_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Surjective φ)
    (K : Subgroup G) [K.Normal] : (K.map φ).Normal
```

## G5_09-canonical. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_09_preimage_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (L : Subgroup H) [L.Normal] : (L.comap φ).Normal
```

## G5_09-paraphrased. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_09_preimage_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (L : Subgroup H) [L.Normal] : (L.comap φ).Normal
```

## G5_09-shuffled. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_09_preimage_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (L : Subgroup H) [L.Normal] : (L.comap φ).Normal
```

## G5_09-renamed. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt {G₀ : Type*} [Group G₀] {H₀ : Type*} [Group H₀] (φ₀ : G₀ →* H₀)
    (L : Subgroup H₀) [L.Normal] : (L.comap φ₀).Normal
```

## G5_09-distractors. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_09_preimage_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (L : Subgroup H) [L.Normal] : (L.comap φ).Normal
```

## G5_10-canonical. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_10_S4_to_S3_kernel : ∃ φ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```

## G5_10-paraphrased. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_10_S4_to_S3_kernel : ∃ φ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```

## G5_10-shuffled. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_10_S4_to_S3_kernel : ∃ φ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```

## G5_10-renamed. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem claimAlt : ∃ φ₀ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ₀ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ₀.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```

## G5_10-distractors. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_10_S4_to_S3_kernel : ∃ φ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```
