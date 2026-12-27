# algebra1 · Base problems

English summaries with the exact Lean goals. For the original prompts, including wording and block order, see [index.jsonl](index.jsonl) and the generator.

## G1_01. Uniqueness of the identity · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_01_unique_one {G : Type*} [Group G] (e₁ e₂ : G) (h1 : ∀ g, e₁ * g = g) (h2 : ∀ g, e₂ * g = g) : e₁ = e₂
```

## G1_02. Uniqueness of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_02_unique_inv {G : Type*} [Group G] (g x y : G) (h1 : g * x = 1) (h2 : g * y = 1) : x = y
```

## G1_03. Inverse of the inverse · Foundations · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_03_inv_inv {G : Type*} [Group G] (g : G) : (g⁻¹)⁻¹ = g
```

## G1_04. Inverse of a product · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_04_inv_mul {G : Type*} [Group G] (g h : G) : (g * h)⁻¹ = h⁻¹ * g⁻¹
```

## G1_05. Groups of exponent at most two are abelian · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_05_exp_two_abelian {G : Type*} [Group G] (h : ∀ g : G, g * g = 1) : ∀ a b : G, a * b = b * a
```

## G1_06. Left cancellation · Foundations · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level1_06_cancel_left {G : Type*} [Group G] (a b c : G) (h : a * b = a * c) : b = c
```

## G1_07. Unique solutions to left and right multiplication equations · Foundations · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_07_equations_unique {G : Type*} [Group G] (a b : G) : (∃! x : G, a * x = b) ∧ (∃! y : G, y * a = b)
```

## G1_08. Order of an inverse · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_08_order_inv {G : Type*} [Group G] (g : G) : orderOf g⁻¹ = orderOf g
```

## G1_09. Order of a product under cyclic permutation · Foundations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_09_order_mul_comm {G : Type*} [Group G] (g h : G) : orderOf (g * h) = orderOf (h * g)
```

## G1_10. Product of commuting elements of coprime orders · Foundations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level1_10_order_mul_coprime {G : Type*} [Group G] (g h : G)
    (h1 : g * h = h * g)
    (h2 : Nat.Coprime (orderOf g) (orderOf h)) : orderOf (g * h) = orderOf g * orderOf h
```

## G2_01. Commutativity and squares of products · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_01_abelian_sq_iff {G : Type*} [Group G] : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^2 = a^2 * b^2)
```

## G2_02. Commutativity and three consecutive powers · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_02_abelian_pow_iff {G : Type*} [Group G] (n : ℤ) : (∀ a b : G, a * b = b * a) ↔ (∀ a b : G, (a * b)^n = a^n * b^n ∧ (a * b)^(n+1) = a^(n+1) * b^(n+1) ∧ (a * b)^(n+2) = a^(n+2) * b^(n+2))
```

## G2_03. Powers of a conjugate · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_03_conj_pow {G : Type*} [Group G] (a b : G) (n : ℤ) : (a * b * a⁻¹)^n = a * b^n * a⁻¹
```

## G2_04. A conjugation relation forcing the 48th power to be trivial · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_04_conj_order_divides_48 {G : Type*} [Group G] (a b : G) (h1 : a^2 = 1) (h2 : a * b * a⁻¹ = b^7) : b^48 = 1
```

## G2_05. Two involutive generators whose product has cube one · Equations · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_05_triangle_group {G : Type*} [Group G] (x y : G) (h1 : x^2 = 1) (h2 : y^2 = 1) (h3 : (x * y)^3 = 1) : Finite (Subgroup.closure ({x, y} : Set G)) ∧ Nat.card (Subgroup.closure ({x, y} : Set G)) ∣ 6
```

## G2_06. Powers and group cardinality · Equations · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level2_06_pow_card {G : Type*} [Group G] (g : G) [Fintype G] : g ^ (Fintype.card G) = 1
```

## G2_07. An involution in a group of even order · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_07_exists_order_two {G : Type*} [Group G] [Fintype G] (h : Even (Fintype.card G)) : ∃ g : G, g ≠ 1 ∧ g^2 = 1
```

## G2_08. Product of all elements with a unique involution · Equations · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_08_prod_all {G : Type*} [CommGroup G] [Fintype G] (f : G) (h1 : f ≠ 1 ∧ f^2 = 1) (h2 : ∀ g : G, g ≠ 1 ∧ g^2 = 1 → g = f) : (Finset.univ.prod (fun g : G => g)) = f
```

## G2_09. Trivial commutator and commutativity · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_09_commutator_eq_one {G : Type*} [Group G] (a b : G) : a * b * a⁻¹ * b⁻¹ = 1 ↔ a * b = b * a
```

## G2_10. Inverse of a commutator · Equations · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level2_10_commutator_inv {G : Type*} [Group G] (a b : G) : (a * b * a⁻¹ * b⁻¹)⁻¹ = b * a * b⁻¹ * a⁻¹
```

## G3_01. Conjugation is an automorphism · Commutators · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_01_conj_aut {G : Type*} [Group G] (g : G) : ∃ φ : G ≃* G, ∀ x : G, φ x = g * x * g⁻¹
```

## G3_02. Order of a conjugate · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_02_order_conj {G : Type*} [Group G] (g h : G) : orderOf (g * h * g⁻¹) = orderOf h
```

## G3_03. Normality of the derived subgroup · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_03_commutator_normal {G : Type*} [Group G] : (commutator G).Normal
```

## G3_04. The quotient by the derived subgroup is abelian · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_04_quotient_abelian {G : Type*} [Group G] : ∀ a b : G ⧸ commutator G, a * b = b * a
```

## G3_05. Minimality of the derived subgroup · Commutators · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_05_commutator_le_normal {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (h : ∀ a b : G ⧸ N, a * b = b * a) : commutator G ≤ N
```

## G3_06. Commutator with a product on the right · Commutators · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level3_06_commutator_mul_right {G : Type*} [Group G] (a b c : G) : (a * (b * c) * a⁻¹ * (b * c)⁻¹) =
      (a * b * a⁻¹ * b⁻¹) * (b * (a * c * a⁻¹ * c⁻¹) * b⁻¹)
```

## G3_07. Commutator with a product on the left · Commutators · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_07_commutator_mul {G : Type*} [Group G] (a b c : G) : ((a * b) * c * (a * b)⁻¹ * c⁻¹) =
      (a * (b * c * b⁻¹ * c⁻¹) * a⁻¹) * (a * c * a⁻¹ * c⁻¹)
```

## G3_08. Commutator of integer powers · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_08_commutator_pow {G : Type*} [Group G] (a b : G) (n m : ℤ)
    (h1 : (a * b * a⁻¹ * b⁻¹) * a = a * (a * b * a⁻¹ * b⁻¹))
    (h2 : (a * b * a⁻¹ * b⁻¹) * b = b * (a * b * a⁻¹ * b⁻¹)) : (a^n * b^m * (a^n)⁻¹ * (b^m)⁻¹) = (a * b * a⁻¹ * b⁻¹)^(n * m)
```

## G3_09. Derived subgroup of S₃ · Commutators · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_09_S3_commutator : commutator (Equiv.Perm (Fin 3)) = alternatingGroup (Fin 3)
```

## G3_10. Derived subgroup of a dihedral group · Commutators · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level3_10_dihedral_commutator (n : ℕ) (h : 0 < n) : commutator (DihedralGroup n) = Subgroup.closure ({(DihedralGroup.r (1 : ZMod n)) ^ 2} : Set (DihedralGroup n))
```

## G4_01. Normality of the center · Subgroups · level 1 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_01_center_normal {G : Type*} [Group G] : (Subgroup.center G).Normal
```

## G4_02. A cyclic central quotient implies commutativity · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_02_quotient_center_cyclic {G : Type*} [Group G] (h : IsCyclic (G ⧸ Subgroup.center G)) : ∀ a b : G, a * b = b * a
```

## G4_03. Nontrivial center of a finite p-group · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_03_pgroup_center_nontrivial {G : Type*} [Group G] [Fintype G] [Nontrivial G] (p : ℕ) [Fact (Nat.Prime p)] (h : IsPGroup p G) : ∃ g : G, g ≠ 1 ∧ g ∈ Subgroup.center G
```

## G4_04. Normal subgroups meeting the center in a p-group · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_04_pgroup_normal_center {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : IsPGroup p G) (N : Subgroup G) [N.Normal] (h2 : N ≠ ⊥) : ∃ g : G, g ≠ 1 ∧ g ∈ N ∧ g ∈ Subgroup.center G
```

## G4_05. Normality of subgroups of index two · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_05_index_two_normal {G : Type*} [Group G] (H : Subgroup G) (h : H.index = 2) : H.Normal
```

## G4_06. Conjugation of a normal subgroup · Subgroups · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level4_06_normal_conj_eq {G : Type*} [Group G] (N : Subgroup G) [N.Normal] (g : G) : N.map (MulAut.conj g).toMonoidHom = N
```

## G4_07. Intersection of normal subgroups · Subgroups · level 1 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_07_inf_normal {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal] : (N₁ ⊓ N₂).Normal
```

## G4_08. Normal subgroups with trivial intersection commute · Subgroups · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_08_normal_disjoint_commute {G : Type*} [Group G] (N₁ N₂ : Subgroup G) [N₁.Normal] [N₂.Normal]
    (h : N₁ ⊓ N₂ = ⊥) : ∀ a ∈ N₁, ∀ b ∈ N₂, a * b = b * a
```

## G4_09. Groups of order p² are abelian · Subgroups · level 4 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_09_order_p_sq_abelian {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact p.Prime]
    (h : Fintype.card G = p^2) : ∀ a b : G, a * b = b * a
```

## G4_10. Classification of groups of order twice an odd prime · Subgroups · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level4_10_order_two_p {G : Type*} [Group G] [Fintype G] (p : ℕ) [Fact (Nat.Prime p)] (h1 : p ≠ 2) (h2 : Fintype.card G = 2 * p) : IsCyclic G ∨ Nonempty (G ≃* DihedralGroup p)
```

## G5_01. Normality of the kernel · Homomorphisms · level 2 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_01_ker_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : (MonoidHom.ker φ).Normal
```

## G5_02. Image of a homomorphism · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_02_range_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : ∃ K : Subgroup H, ∀ h : H, h ∈ K ↔ ∃ g : G, φ g = h
```

## G5_03. First isomorphism theorem · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_03_first_iso {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) : Nonempty (G ⧸ MonoidHom.ker φ ≃* MonoidHom.range φ)
```

## G5_04. Homomorphisms preserve integer powers · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_04_map_pow {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (g : G) (n : ℤ) : φ (g^n) = (φ g)^n
```

## G5_05. Injectivity implies trivial kernel · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_05_injective_ker {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Injective φ) : MonoidHom.ker φ = ⊥
```

## G5_06. Image of a subgroup · Homomorphisms · level 3 · pilot

Prove the following group-theoretic statement.

```lean
theorem level5_06_image_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (K : Subgroup G) : ∃ L : Subgroup H, ∀ h : H, h ∈ L ↔ ∃ g : G, g ∈ K ∧ φ g = h
```

## G5_07. Preimage of a subgroup · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_07_preimage_subgroup {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H) (L : Subgroup H) : ∃ K : Subgroup G, ∀ g : G, g ∈ K ↔ φ g ∈ L
```

## G5_08. Normal images under surjections · Homomorphisms · level 3 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_08_image_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (h : Function.Surjective φ)
    (K : Subgroup G) [K.Normal] : (K.map φ).Normal
```

## G5_09. Normal preimages · Homomorphisms · level 2 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_09_preimage_normal {G : Type*} [Group G] {H : Type*} [Group H] (φ : G →* H)
    (L : Subgroup H) [L.Normal] : (L.comap φ).Normal
```

## G5_10. Surjection from S₄ to S₃ with Klein four kernel · Homomorphisms · level 5 · holdout

Prove the following group-theoretic statement.

```lean
theorem level5_10_S4_to_S3_kernel : ∃ φ : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3), Function.Surjective φ ∧ ∀ σ : Equiv.Perm (Fin 4), σ ∈ φ.ker ↔ σ = 1 ∨ ((∀ i : Fin 4, σ i ≠ i) ∧ σ^2 = 1)
```
