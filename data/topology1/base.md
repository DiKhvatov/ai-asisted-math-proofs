# Topology · 15 problems

## T03 · Closure of a union inside closed supersets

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

## T05 · Removing a closed preimage from an open set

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

## T06 · Closed difference for a composite preimage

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

## T08 · Idempotence of closure after interior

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

## T10 · Boundary of a union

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

## T14 · Interior of an intermediate set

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

## T15 · Boundary of an open subset of a closed set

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

## T18 · Empty boundary and equality of closure and interior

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

## T21 · Density from containment in a closure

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

## T22 · A dense set meets intersecting open sets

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

## T37 · Open disagreement set for continuous maps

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

## T38 · Agreement on a dense set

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

## T43 · Connected preimage under a homeomorphism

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

## T47 · Continuous image of a compact product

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

## T48 · Product of closures of connected sets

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
