# Topology · five formulations per problem

## T03-canonical · Closure of a union inside closed supersets

Let X be a topological space. If A ⊆ F and B ⊆ G, where F and G are closed, prove that the closure of A ∪ B is contained in F ∪ G.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B F G : Set X) (ha : A ⊆ F) (hb : B ⊆ G) (hf : IsClosed F) (hg : IsClosed G) : closure (A ∪ B) ⊆ F ∪ G :=
```

## T03-paraphrased · Closure of a union inside closed supersets

Let X be a topological space. Suppose F and G are closed supersets of A and B, respectively. Show that F ∪ G contains the closure of the union of A and B.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B F G : Set X) (ha : A ⊆ F) (hb : B ⊆ G) (hf : IsClosed F) (hg : IsClosed G) : closure (A ∪ B) ⊆ F ∪ G :=
```

## T03-shuffled · Closure of a union inside closed supersets

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B F G : Set X) (ha : A ⊆ F) (hb : B ⊆ G) (hf : IsClosed F) (hg : IsClosed G) : closure (A ∪ B) ⊆ F ∪ G :=
```

Let X be a topological space. If A ⊆ F and B ⊆ G, where F and G are closed, prove that the closure of A ∪ B is contained in F ∪ G.

## T03-renamed · Closure of a union inside closed supersets

Let X be a topological space. If A ⊆ F and B ⊆ G, where F and G are closed, prove that the closure of A ∪ B is contained in F ∪ G.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (A B F G₀ : Set X₀) (ha : A ⊆ F) (hb : B ⊆ G₀) (hf : IsClosed F) (hg : IsClosed G₀) : closure (A ∪ B) ⊆ F ∪ G₀ :=
```

## T03-distractors · Closure of a union inside closed supersets

Let X be a topological space. If A ⊆ F and B ⊆ G, where F and G are closed, prove that the closure of A ∪ B is contained in F ∪ G.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B F G : Set X) (ha : A ⊆ F) (hb : B ⊆ G) (hf : IsClosed F) (hg : IsClosed G) : closure (A ∪ B) ⊆ F ∪ G :=
```

## T05-canonical · Removing a closed preimage from an open set

Let X and Y be topological spaces. Let f : X → Y be continuous, U open in X and F closed in Y. Prove that U ∖ f⁻¹(F) is open.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (f : X → Y) (U : Set X) (F : Set Y) (hf : Continuous f) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \ f ⁻¹' F) :=
```

## T05-paraphrased · Removing a closed preimage from an open set

Let X and Y be topological spaces. Given a continuous map f : X → Y, an open subset U of X and a closed subset F of Y, show that removing the preimage of F from U leaves an open set.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (f : X → Y) (U : Set X) (F : Set Y) (hf : Continuous f) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \ f ⁻¹' F) :=
```

## T05-shuffled · Removing a closed preimage from an open set

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (f : X → Y) (U : Set X) (F : Set Y) (hf : Continuous f) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \ f ⁻¹' F) :=
```

Let X and Y be topological spaces. Let f : X → Y be continuous, U open in X and F closed in Y. Prove that U ∖ f⁻¹(F) is open.

## T05-renamed · Removing a closed preimage from an open set

Let X and Y be topological spaces. Let f : X → Y be continuous, U open in X and F closed in Y. Prove that U ∖ f⁻¹(F) is open.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] (f₀ : X₀ → Y) (U : Set X₀) (F : Set Y) (hf : Continuous f₀) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \ f₀ ⁻¹' F) :=
```

## T05-distractors · Removing a closed preimage from an open set

Let X and Y be topological spaces. Let f : X → Y be continuous, U open in X and F closed in Y. Prove that U ∖ f⁻¹(F) is open.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (f : X → Y) (U : Set X) (F : Set Y) (hf : Continuous f) (hu : IsOpen U) (hc : IsClosed F) : IsOpen (U \ f ⁻¹' F) :=
```

## T06-canonical · Closed difference for a composite preimage

Let X, Y and Z be topological spaces. Let f : X → Y and g : Y → Z be continuous, F closed in Z and U open in X. Prove that (g ∘ f)⁻¹(F) ∖ U is closed.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (f : X → Y) (g : Y → Z) (F : Set Z) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f) ⁻¹' F \ U) :=
```

## T06-paraphrased · Closed difference for a composite preimage

Let X, Y and Z be topological spaces. Suppose f : X → Y and g : Y → Z are continuous. For F closed in Z and U open in X, show that the points outside U mapped into F by g ∘ f form a closed subset of X.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (f : X → Y) (g : Y → Z) (F : Set Z) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f) ⁻¹' F \ U) :=
```

## T06-shuffled · Closed difference for a composite preimage

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (f : X → Y) (g : Y → Z) (F : Set Z) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f) ⁻¹' F \ U) :=
```

Let X, Y and Z be topological spaces. Let f : X → Y and g : Y → Z be continuous, F closed in Z and U open in X. Prove that (g ∘ f)⁻¹(F) ∖ U is closed.

## T06-renamed · Closed difference for a composite preimage

Let X, Y and Z be topological spaces. Let f : X → Y and g : Y → Z be continuous, F closed in Z and U open in X. Prove that (g ∘ f)⁻¹(F) ∖ U is closed.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (f₀ : X₀ → Y) (g : Y → Z) (F : Set Z) (U : Set X₀) (hf : Continuous f₀) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f₀) ⁻¹' F \ U) :=
```

## T06-distractors · Closed difference for a composite preimage

Let X, Y and Z be topological spaces. Let f : X → Y and g : Y → Z be continuous, F closed in Z and U open in X. Prove that (g ∘ f)⁻¹(F) ∖ U is closed.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (f : X → Y) (g : Y → Z) (F : Set Z) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hc : IsClosed F) (hu : IsOpen U) : IsClosed ((g ∘ f) ⁻¹' F \ U) :=
```

## T08-canonical · Idempotence of closure after interior

Let X be a topological space. For every A ⊆ X, prove that cl(int(cl(int(A)))) = cl(int(A)), where int and cl denote interior and closure.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) : closure (interior (closure (interior A))) = closure (interior A) :=
```

## T08-paraphrased · Idempotence of closure after interior

Let X be a topological space. Start with any subset A of X. Show that applying the operation ‘take the closure of the interior’ twice gives the same set as applying it once.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) : closure (interior (closure (interior A))) = closure (interior A) :=
```

## T08-shuffled · Idempotence of closure after interior

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) : closure (interior (closure (interior A))) = closure (interior A) :=
```

Let X be a topological space. For every A ⊆ X, prove that cl(int(cl(int(A)))) = cl(int(A)), where int and cl denote interior and closure.

## T08-renamed · Idempotence of closure after interior

Let X be a topological space. For every A ⊆ X, prove that cl(int(cl(int(A)))) = cl(int(A)), where int and cl denote interior and closure.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (A : Set X₀) : closure (interior (closure (interior A))) = closure (interior A) :=
```

## T08-distractors · Idempotence of closure after interior

Let X be a topological space. For every A ⊆ X, prove that cl(int(cl(int(A)))) = cl(int(A)), where int and cl denote interior and closure.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) : closure (interior (closure (interior A))) = closure (interior A) :=
```

## T10-canonical · Boundary of a union

Let X be a topological space. For any A, B ⊆ X, prove that ∂(A ∪ B) ⊆ ∂A ∪ ∂B, where ∂ denotes the topological boundary.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B :=
```

## T10-paraphrased · Boundary of a union

Let X be a topological space. Show that every boundary point of the union of two subsets A and B of X lies on the boundary of A or on the boundary of B.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B :=
```

## T10-shuffled · Boundary of a union

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B :=
```

Let X be a topological space. For any A, B ⊆ X, prove that ∂(A ∪ B) ⊆ ∂A ∪ ∂B, where ∂ denotes the topological boundary.

## T10-renamed · Boundary of a union

Let X be a topological space. For any A, B ⊆ X, prove that ∂(A ∪ B) ⊆ ∂A ∪ ∂B, where ∂ denotes the topological boundary.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (A B : Set X₀) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B :=
```

## T10-distractors · Boundary of a union

Let X be a topological space. For any A, B ⊆ X, prove that ∂(A ∪ B) ⊆ ∂A ∪ ∂B, where ∂ denotes the topological boundary.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) : frontier (A ∪ B) ⊆ frontier A ∪ frontier B :=
```

## T14-canonical · Interior of an intermediate set

Let X be a topological space. If int A ⊆ B ⊆ A, prove that int B = int A.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) (h : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A :=
```

## T14-paraphrased · Interior of an intermediate set

Let X be a topological space. Suppose B contains the interior of A and is itself contained in A. Show that B and A have the same interior.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) (h : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A :=
```

## T14-shuffled · Interior of an intermediate set

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) (h : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A :=
```

Let X be a topological space. If int A ⊆ B ⊆ A, prove that int B = int A.

## T14-renamed · Interior of an intermediate set

Let X be a topological space. If int A ⊆ B ⊆ A, prove that int B = int A.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (A B : Set X₀) (h₀ : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A :=
```

## T14-distractors · Interior of an intermediate set

Let X be a topological space. If int A ⊆ B ⊆ A, prove that int B = int A.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A B : Set X) (h : interior A ⊆ B) (k : B ⊆ A) : interior B = interior A :=
```

## T15-canonical · Boundary of an open subset of a closed set

Let X be a topological space. If U is open and F is closed and contains U, prove that ∂U ⊆ F ∖ U.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (U F : Set X) (hu : IsOpen U) (hf : IsClosed F) (h : U ⊆ F) : frontier U ⊆ F \ U :=
```

## T15-paraphrased · Boundary of an open subset of a closed set

Let X be a topological space. An open set U is contained in a closed set F. Show that every boundary point of U belongs to F but not to U.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (U F : Set X) (hu : IsOpen U) (hf : IsClosed F) (h : U ⊆ F) : frontier U ⊆ F \ U :=
```

## T15-shuffled · Boundary of an open subset of a closed set

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (U F : Set X) (hu : IsOpen U) (hf : IsClosed F) (h : U ⊆ F) : frontier U ⊆ F \ U :=
```

Let X be a topological space. If U is open and F is closed and contains U, prove that ∂U ⊆ F ∖ U.

## T15-renamed · Boundary of an open subset of a closed set

Let X be a topological space. If U is open and F is closed and contains U, prove that ∂U ⊆ F ∖ U.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (U F : Set X₀) (hu : IsOpen U) (hf : IsClosed F) (h₀ : U ⊆ F) : frontier U ⊆ F \ U :=
```

## T15-distractors · Boundary of an open subset of a closed set

Let X be a topological space. If U is open and F is closed and contains U, prove that ∂U ⊆ F ∖ U.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (U F : Set X) (hu : IsOpen U) (hf : IsClosed F) (h : U ⊆ F) : frontier U ⊆ F \ U :=
```

## T18-canonical · Empty boundary and equality of closure and interior

Let X be a topological space. If ∂A is empty, prove that cl A = int A.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) (h : frontier A = ∅) : closure A = interior A :=
```

## T18-paraphrased · Empty boundary and equality of closure and interior

Let X be a topological space. Show that the closure and the interior of a subset A coincide whenever A has no boundary points.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) (h : frontier A = ∅) : closure A = interior A :=
```

## T18-shuffled · Empty boundary and equality of closure and interior

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) (h : frontier A = ∅) : closure A = interior A :=
```

Let X be a topological space. If ∂A is empty, prove that cl A = int A.

## T18-renamed · Empty boundary and equality of closure and interior

Let X be a topological space. If ∂A is empty, prove that cl A = int A.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (A : Set X₀) (h₀ : frontier A = ∅) : closure A = interior A :=
```

## T18-distractors · Empty boundary and equality of closure and interior

Let X be a topological space. If ∂A is empty, prove that cl A = int A.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (A : Set X) (h : frontier A = ∅) : closure A = interior A :=
```

## T21-canonical · Density from containment in a closure

Let X be a topological space. Let D be dense in X and D ⊆ cl A. Prove that A is dense in X.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D A : Set X) (hd : Dense D) (h : D ⊆ closure A) : Dense A :=
```

## T21-paraphrased · Density from containment in a closure

Let X be a topological space. The closure of A contains a subset D that is dense in X. Show that A itself is dense in X.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D A : Set X) (hd : Dense D) (h : D ⊆ closure A) : Dense A :=
```

## T21-shuffled · Density from containment in a closure

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D A : Set X) (hd : Dense D) (h : D ⊆ closure A) : Dense A :=
```

Let X be a topological space. Let D be dense in X and D ⊆ cl A. Prove that A is dense in X.

## T21-renamed · Density from containment in a closure

Let X be a topological space. Let D be dense in X and D ⊆ cl A. Prove that A is dense in X.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (D A : Set X₀) (hd : Dense D) (h₀ : D ⊆ closure A) : Dense A :=
```

## T21-distractors · Density from containment in a closure

Let X be a topological space. Let D be dense in X and D ⊆ cl A. Prove that A is dense in X.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D A : Set X) (hd : Dense D) (h : D ⊆ closure A) : Dense A :=
```

## T22-canonical · A dense set meets intersecting open sets

Let X be a topological space. Let D be dense in X, and let U and V be open with nonempty intersection. Prove that some point of D belongs to both U and V.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D U V : Set X) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h : (U ∩ V).Nonempty) : ∃ x ∈ D, x ∈ U ∧ x ∈ V :=
```

## T22-paraphrased · A dense set meets intersecting open sets

Let X be a topological space. Suppose D is dense in X and the open sets U and V meet. Show that U and V have a common point belonging to D.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D U V : Set X) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h : (U ∩ V).Nonempty) : ∃ x ∈ D, x ∈ U ∧ x ∈ V :=
```

## T22-shuffled · A dense set meets intersecting open sets

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D U V : Set X) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h : (U ∩ V).Nonempty) : ∃ x ∈ D, x ∈ U ∧ x ∈ V :=
```

Let X be a topological space. Let D be dense in X, and let U and V be open with nonempty intersection. Prove that some point of D belongs to both U and V.

## T22-renamed · A dense set meets intersecting open sets

Let X be a topological space. Let D be dense in X, and let U and V be open with nonempty intersection. Prove that some point of D belongs to both U and V.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] (D U V : Set X₀) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h₀ : (U ∩ V).Nonempty) : ∃ x₀ ∈ D, x₀ ∈ U ∧ x₀ ∈ V :=
```

## T22-distractors · A dense set meets intersecting open sets

Let X be a topological space. Let D be dense in X, and let U and V be open with nonempty intersection. Prove that some point of D belongs to both U and V.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] (D U V : Set X) (hd : Dense D) (hu : IsOpen U) (hv : IsOpen V) (h : (U ∩ V).Nonempty) : ∃ x ∈ D, x ∈ U ∧ x ∈ V :=
```

## T37-canonical · Open disagreement set for continuous maps

Let X and Y be topological spaces. Let Y be Hausdorff, f and g continuous maps from X to Y, and U open in X. Prove that the set of all x ∈ U such that f(x) ≠ g(x) is open.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x ∈ U | f x ≠ g x} :=
```

## T37-paraphrased · Open disagreement set for continuous maps

Let X and Y be topological spaces. Assume Y is Hausdorff and f, g : X → Y are continuous. For any open U in X, show that the points of U at which f and g differ form an open subset of X.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x ∈ U | f x ≠ g x} :=
```

## T37-shuffled · Open disagreement set for continuous maps

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x ∈ U | f x ≠ g x} :=
```

Let X and Y be topological spaces. Let Y be Hausdorff, f and g continuous maps from X to Y, and U open in X. Prove that the set of all x ∈ U such that f(x) ≠ g(x) is open.

## T37-renamed · Open disagreement set for continuous maps

Let X and Y be topological spaces. Let Y be Hausdorff, f and g continuous maps from X to Y, and U open in X. Prove that the set of all x ∈ U such that f(x) ≠ g(x) is open.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f₀ g : X₀ → Y) (U : Set X₀) (hf : Continuous f₀) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x₀ ∈ U | f₀ x₀ ≠ g x₀} :=
```

## T37-distractors · Open disagreement set for continuous maps

Let X and Y be topological spaces. Let Y be Hausdorff, f and g continuous maps from X to Y, and U open in X. Prove that the set of all x ∈ U such that f(x) ≠ g(x) is open.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (U : Set X) (hf : Continuous f) (hg : Continuous g) (hu : IsOpen U) : IsOpen {x ∈ U | f x ≠ g x} :=
```

## T38-canonical · Agreement on a dense set

Let X and Y be topological spaces. Let Y be Hausdorff. Continuous maps f and g from X to Y agree on a dense set D. Prove that f = g.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (D : Set X) (hf : Continuous f) (hg : Continuous g) (hd : Dense D) (h : EqOn f g D) : f = g :=
```

## T38-paraphrased · Agreement on a dense set

Let X and Y be topological spaces. Assume Y is Hausdorff. Show that two continuous maps f, g : X → Y must be equal if their restrictions to a dense subset D of X coincide.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (D : Set X) (hf : Continuous f) (hg : Continuous g) (hd : Dense D) (h : EqOn f g D) : f = g :=
```

## T38-shuffled · Agreement on a dense set

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (D : Set X) (hf : Continuous f) (hg : Continuous g) (hd : Dense D) (h : EqOn f g D) : f = g :=
```

Let X and Y be topological spaces. Let Y be Hausdorff. Continuous maps f and g from X to Y agree on a dense set D. Prove that f = g.

## T38-renamed · Agreement on a dense set

Let X and Y be topological spaces. Let Y be Hausdorff. Continuous maps f and g from X to Y agree on a dense set D. Prove that f = g.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f₀ g : X₀ → Y) (D : Set X₀) (hf : Continuous f₀) (hg : Continuous g) (hd : Dense D) (h₀ : EqOn f₀ g D) : f₀ = g :=
```

## T38-distractors · Agreement on a dense set

Let X and Y be topological spaces. Let Y be Hausdorff. Continuous maps f and g from X to Y agree on a dense set D. Prove that f = g.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] [T2Space Y] (f g : X → Y) (D : Set X) (hf : Continuous f) (hg : Continuous g) (hd : Dense D) (h : EqOn f g D) : f = g :=
```

## T43-canonical · Connected preimage under a homeomorphism

Let X and Y be topological spaces. Let e be a homeomorphism from X onto Y and B ⊆ Y nonempty and connected. Prove that e⁻¹(cl B) is nonempty and connected.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (e : X ≃ₜ Y) (B : Set Y) (h : IsConnected B) : IsConnected (e ⁻¹' closure B) :=
```

## T43-paraphrased · Connected preimage under a homeomorphism

Let X and Y be topological spaces. Given a homeomorphism e : X → Y and a nonempty connected subset B of Y, show that the preimage under e of the closure of B is connected and nonempty.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (e : X ≃ₜ Y) (B : Set Y) (h : IsConnected B) : IsConnected (e ⁻¹' closure B) :=
```

## T43-shuffled · Connected preimage under a homeomorphism

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (e : X ≃ₜ Y) (B : Set Y) (h : IsConnected B) : IsConnected (e ⁻¹' closure B) :=
```

Let X and Y be topological spaces. Let e be a homeomorphism from X onto Y and B ⊆ Y nonempty and connected. Prove that e⁻¹(cl B) is nonempty and connected.

## T43-renamed · Connected preimage under a homeomorphism

Let X and Y be topological spaces. Let e be a homeomorphism from X onto Y and B ⊆ Y nonempty and connected. Prove that e⁻¹(cl B) is nonempty and connected.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] (e : X₀ ≃ₜ Y) (B : Set Y) (h₀ : IsConnected B) : IsConnected (e ⁻¹' closure B) :=
```

## T43-distractors · Connected preimage under a homeomorphism

Let X and Y be topological spaces. Let e be a homeomorphism from X onto Y and B ⊆ Y nonempty and connected. Prove that e⁻¹(cl B) is nonempty and connected.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (e : X ≃ₜ Y) (B : Set Y) (h : IsConnected B) : IsConnected (e ⁻¹' closure B) :=
```

## T47-canonical · Continuous image of a compact product

Let X, Y and Z be topological spaces. Let K ⊆ X and L ⊆ Y be compact and f : X × Y → Z continuous. Prove that f(K × L) is compact.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (K : Set X) (L : Set Y) (f : X × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f) : IsCompact (f '' (K ×ˢ L)) :=
```

## T47-paraphrased · Continuous image of a compact product

Let X, Y and Z be topological spaces. Suppose f is a continuous map from X × Y to Z. Show that the image under f of the product of compact subsets K of X and L of Y is compact.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (K : Set X) (L : Set Y) (f : X × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f) : IsCompact (f '' (K ×ˢ L)) :=
```

## T47-shuffled · Continuous image of a compact product

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (K : Set X) (L : Set Y) (f : X × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f) : IsCompact (f '' (K ×ˢ L)) :=
```

Let X, Y and Z be topological spaces. Let K ⊆ X and L ⊆ Y be compact and f : X × Y → Z continuous. Prove that f(K × L) is compact.

## T47-renamed · Continuous image of a compact product

Let X, Y and Z be topological spaces. Let K ⊆ X and L ⊆ Y be compact and f : X × Y → Z continuous. Prove that f(K × L) is compact.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (K : Set X₀) (L : Set Y) (f₀ : X₀ × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f₀) : IsCompact (f₀ '' (K ×ˢ L)) :=
```

## T47-distractors · Continuous image of a compact product

Let X, Y and Z be topological spaces. Let K ⊆ X and L ⊆ Y be compact and f : X × Y → Z continuous. Prove that f(K × L) is compact.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] {Z : Type*} [TopologicalSpace Z] (K : Set X) (L : Set Y) (f : X × Y → Z) (hk : IsCompact K) (hl : IsCompact L) (hf : Continuous f) : IsCompact (f '' (K ×ˢ L)) :=
```

## T48-canonical · Product of closures of connected sets

Let X and Y be topological spaces. Let A ⊆ X and B ⊆ Y be nonempty and connected. Prove that cl A × cl B is nonempty and connected.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (A : Set X) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B) :=
```

## T48-paraphrased · Product of closures of connected sets

Let X and Y be topological spaces. For nonempty connected subsets A of X and B of Y, show that the product of their closures is connected and nonempty.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (A : Set X) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B) :=
```

## T48-shuffled · Product of closures of connected sets

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (A : Set X) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B) :=
```

Let X and Y be topological spaces. Let A ⊆ X and B ⊆ Y be nonempty and connected. Prove that cl A × cl B is nonempty and connected.

## T48-renamed · Product of closures of connected sets

Let X and Y be topological spaces. Let A ⊆ X and B ⊆ Y be nonempty and connected. Prove that cl A × cl B is nonempty and connected.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem claimAlt {X₀ : Type*} [TopologicalSpace X₀] {Y : Type*} [TopologicalSpace Y] (A : Set X₀) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B) :=
```

## T48-distractors · Product of closures of connected sets

Let X and Y be topological spaces. Let A ⊆ X and B ⊆ Y be nonempty and connected. Prove that cl A × cl B is nonempty and connected.
The integer 17 is prime.

```lean
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Connected.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Homeomorph.Defs
open Set
open scoped Topology
theorem goal {X : Type*} [TopologicalSpace X] {Y : Type*} [TopologicalSpace Y] (A : Set X) (B : Set Y) (ha : IsConnected A) (hb : IsConnected B) : IsConnected (closure A ×ˢ closure B) :=
```
