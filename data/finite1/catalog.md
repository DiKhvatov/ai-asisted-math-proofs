# finite1 · All formulations

English summaries with the exact Lean goals. For the original prompts, including wording and block order, see [index.jsonl](index.jsonl) and the generator.

## P01-canonical. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=80 → b=57 → a=k
```

## P01-paraphrased. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=80 → b=57 → a=k
```

## P01-shuffled. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b=57 → a+b=80 → a=k
```

## P01-renamed. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ w v : Nat, w+v=80 → v=57 → w=k
```

## P01-distractors. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a+b=80 → b=57 → r=48 → a=k
```

## P02-canonical. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=60 → a=2*b → b=k
```

## P02-paraphrased. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=60 → a=2*b → b=k
```

## P02-shuffled. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=2*b → a+b=60 → b=k
```

## P02-renamed. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y x : Nat, y+x=60 → y=2*x → x=k
```

## P02-distractors. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a+b=60 → a=2*b → r=48 → b=k
```

## P03-canonical. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=49 → b=a+9 → b=k
```

## P03-paraphrased. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=49 → b=a+9 → b=k
```

## P03-shuffled. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b=a+9 → a+b=49 → b=k
```

## P03-renamed. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y z : Nat, y+z=49 → z=y+9 → z=k
```

## P03-distractors. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a+b=49 → b=a+9 → r=48 → b=k
```

## P04-canonical. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=7 → b=5 → a+b=k
```

## P04-paraphrased. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=7 → b=5 → a+b=k
```

## P04-shuffled. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b=5 → a=7 → a+b=k
```

## P04-renamed. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x y : Nat, x=7 → y=5 → x+y=k
```

## P04-distractors. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a=7 → b=5 → r=48 → a+b=k
```

## P05-canonical. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 3*a=120 → 4*b=a → b=k
```

## P05-paraphrased. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 3*a=120 → 4*b=a → b=k
```

## P05-shuffled. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 4*b=a → 3*a=120 → b=k
```

## P05-renamed. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y w : Nat, 3*y=120 → 4*w=y → w=k
```

## P05-distractors. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, 3*a=120 → 4*b=a → r=48 → b=k
```

## D01-canonical. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=46 → 2*b=a → b=k
```

## D01-paraphrased. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=46 → 2*b=a → b=k
```

## D01-shuffled. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 2*b=a → a=46 → b=k
```

## D01-renamed. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z u : Nat, z=46 → 2*u=z → u=k
```

## D01-distractors. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a=46 → 2*b=a → r=48 → b=k
```

## D02-canonical. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 2*a+b=37 → b=5 → a=k
```

## D02-paraphrased. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 2*a+b=37 → b=5 → a=k
```

## D02-shuffled. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b=5 → 2*a+b=37 → a=k
```

## D02-renamed. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v w : Nat, 2*v+w=37 → w=5 → v=k
```

## D02-distractors. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, 2*a+b=37 → b=5 → r=48 → a=k
```

## D03-canonical. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=14 → b=3*a → b=k
```

## D03-paraphrased. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=14 → b=3*a → b=k
```

## D03-shuffled. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b=3*a → a=14 → b=k
```

## D03-renamed. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x u : Nat, x=14 → u=3*x → u=k
```

## D03-distractors. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a=14 → b=3*a → r=48 → b=k
```

## D04-canonical. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=28 → b+1=a → b=k
```

## D04-paraphrased. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=28 → b+1=a → b=k
```

## D04-shuffled. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, b+1=a → a=28 → b=k
```

## D04-renamed. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v u : Nat, v=28 → u+1=v → u=k
```

## D04-distractors. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, a=28 → b+1=a → r=48 → b=k
```

## D05-canonical. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 7*a+b=73 → a=10 → b=k
```

## D05-paraphrased. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 7*a+b=73 → a=10 → b=k
```

## D05-shuffled. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=10 → 7*a+b=73 → b=k
```

## D05-renamed. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v y : Nat, 7*v+y=73 → v=10 → y=k
```

## D05-distractors. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b r : Nat, 7*a+b=73 → a=10 → r=48 → b=k
```

## P06-canonical. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=54 → b=41 → a+b=78+c → c=k
```

## P06-paraphrased. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=54 → b=41 → a+b=78+c → c=k
```

## P06-shuffled. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=54 → a+b=78+c → b=41 → c=k
```

## P06-renamed. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x w y : Nat, x=54 → w=41 → x+w=78+y → y=k
```

## P06-distractors. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=54 → b=41 → a+b=78+c → r=48 → c=k
```

## P07-canonical. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=72 → b=2*a → c=b+7 → a=k
```

## P07-paraphrased. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=72 → b=2*a → c=b+7 → a=k
```

## P07-shuffled. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, b=2*a → a+b+c=72 → c=b+7 → a=k
```

## P07-renamed. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z u w : Nat, z+u+w=72 → u=2*z → w=u+7 → z=k
```

## P07-distractors. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a+b+c=72 → b=2*a → c=b+7 → r=48 → a=k
```

## P08-canonical. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, 3*a=90 → a=b+c → b=6 → 100*c=k*a
```

## P08-paraphrased. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, 3*a=90 → a=b+c → b=6 → 100*c=k*a
```

## P08-shuffled. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=b+c → b=6 → 3*a=90 → 100*c=k*a
```

## P08-renamed. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v y z : Nat, 3*v=90 → v=y+z → y=6 → 100*z=k*v
```

## P08-distractors. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, 3*a=90 → a=b+c → b=6 → r=48 → 100*c=k*a
```

## P09-canonical. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=90 → 15*b=a → 10*c+a=150 → b+c=k
```

## P09-paraphrased. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=90 → 15*b=a → 10*c+a=150 → b+c=k
```

## P09-shuffled. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, 15*b=a → a=90 → 10*c+a=150 → b+c=k
```

## P09-renamed. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y u z : Nat, y=90 → 15*u=y → 10*z+y=150 → u+z=k
```

## P09-distractors. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=90 → 15*b=a → 10*c+a=150 → r=48 → b+c=k
```

## P10-canonical. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=64 → c=28 → a=5*b → b=k
```

## P10-paraphrased. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=64 → c=28 → a=5*b → b=k
```

## P10-shuffled. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=5*b → c=28 → a+b+c=64 → b=k
```

## P10-renamed. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v x u : Nat, v+x+u=64 → u=28 → v=5*x → x=k
```

## P10-distractors. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a+b+c=64 → c=28 → a=5*b → r=48 → b=k
```

## D06-canonical. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=20 → c=3*a → c=4*b → b=k
```

## D06-paraphrased. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=20 → c=3*a → c=4*b → b=k
```

## D06-shuffled. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, c=4*b → c=3*a → a=20 → b=k
```

## D06-renamed. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u x w : Nat, u=20 → w=3*u → w=4*x → x=k
```

## D06-distractors. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=20 → c=3*a → c=4*b → r=48 → b=k
```

## D07-canonical. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=53 → b=41 → b+c=a → c=k
```

## D07-paraphrased. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=53 → b=41 → b+c=a → c=k
```

## D07-shuffled. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=53 → b+c=a → b=41 → c=k
```

## D07-renamed. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x z y : Nat, x=53 → z=41 → z+y=x → y=k
```

## D07-distractors. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=53 → b=41 → b+c=a → r=48 → c=k
```

## D08-canonical. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=8 → b=22 → c=2*a+2*b → c=k
```

## D08-paraphrased. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=8 → b=22 → c=2*a+2*b → c=k
```

## D08-shuffled. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, c=2*a+2*b → b=22 → a=8 → c=k
```

## D08-renamed. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u w v : Nat, u=8 → w=22 → v=2*u+2*w → v=k
```

## D08-distractors. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=8 → b=22 → c=2*a+2*b → r=48 → c=k
```

## D09-canonical. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=16 → b+c=12*a → b=157 → c=k
```

## D09-paraphrased. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=16 → b+c=12*a → b=157 → c=k
```

## D09-shuffled. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, b=157 → b+c=12*a → a=16 → c=k
```

## D09-renamed. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v x u : Nat, v=16 → x+u=12*v → x=157 → u=k
```

## D09-distractors. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=16 → b+c=12*a → b=157 → r=48 → c=k
```

## D10-canonical. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=45 → b=11 → c+b=3*a → c=k
```

## D10-paraphrased. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=45 → b=11 → c+b=3*a → c=k
```

## D10-shuffled. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, b=11 → a=45 → c+b=3*a → c=k
```

## D10-renamed. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y u x : Nat, y=45 → u=11 → x+u=3*y → x=k
```

## D10-distractors. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c r : Nat, a=45 → b=11 → c+b=3*a → r=48 → c=k
```

## P11-canonical. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=95 → b=83 → a+b=130+c → d+2*c=a+b → d=k
```

## P11-paraphrased. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=95 → b=83 → a+b=130+c → d+2*c=a+b → d=k
```

## P11-shuffled. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, b=83 → d+2*c=a+b → a+b=130+c → a=95 → d=k
```

## P11-renamed. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u y z w : Nat, u=95 → y=83 → u+y=130+z → w+2*z=u+y → w=k
```

## P11-distractors. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a=95 → b=83 → a+b=130+c → d+2*c=a+b → r=48 → d=k
```

## P12-canonical. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=240 → a=2*b → 20*c=a → 8*d=b → c+d=k
```

## P12-paraphrased. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=240 → a=2*b → 20*c=a → 8*d=b → c+d=k
```

## P12-shuffled. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, 20*c=a → a=2*b → a+b=240 → 8*d=b → c+d=k
```

## P12-renamed. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x u z w : Nat, x+u=240 → x=2*u → 20*z=x → 8*w=u → z+w=k
```

## P12-distractors. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b=240 → a=2*b → 20*c=a → 8*d=b → r=48 → c+d=k
```

## P13-canonical. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=180 → a=2*b → c+d=a → c=30 → 100*d=k*a
```

## P13-paraphrased. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=180 → a=2*b → c+d=a → c=30 → 100*d=k*a
```

## P13-shuffled. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, c=30 → c+d=a → a+b=180 → a=2*b → 100*d=k*a
```

## P13-renamed. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z v y u : Nat, z+v=180 → z=2*v → y+u=z → y=30 → 100*u=k*z
```

## P13-distractors. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b=180 → a=2*b → c+d=a → c=30 → r=48 → 100*d=k*a
```

## P14-canonical. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=100 → a+b=60 → a+c=55 → d=20 → b+c=k
```

## P14-paraphrased. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=100 → a+b=60 → a+c=55 → d=20 → b+c=k
```

## P14-shuffled. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, d=20 → a+c=55 → a+b+c+d=100 → a+b=60 → b+c=k
```

## P14-renamed. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v z y x : Nat, v+z+y+x=100 → v+z=60 → v+y=55 → x=20 → z+y=k
```

## P14-distractors. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b+c+d=100 → a+b=60 → a+c=55 → d=20 → r=48 → b+c=k
```

## P15-canonical. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=96 → b=a+4 → c=2*a → d=b+3 → a+c=k
```

## P15-paraphrased. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=96 → b=a+4 → c=2*a → d=b+3 → a+c=k
```

## P15-shuffled. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, b=a+4 → c=2*a → a+b+c+d=96 → d=b+3 → a+c=k
```

## P15-renamed. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x v y w : Nat, x+v+y+w=96 → v=x+4 → y=2*x → w=v+3 → x+y=k
```

## P15-distractors. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b+c+d=96 → b=a+4 → c=2*a → d=b+3 → r=48 → a+c=k
```

## D11-canonical. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=14 → d=48 → 2*b=d → a+c=b+2 → c=k
```

## D11-paraphrased. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=14 → d=48 → 2*b=d → a+c=b+2 → c=k
```

## D11-shuffled. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=14 → 2*b=d → a+c=b+2 → d=48 → c=k
```

## D11-renamed. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v w x u : Nat, v=14 → u=48 → 2*w=u → v+x=w+2 → x=k
```

## D11-distractors. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a=14 → d=48 → 2*b=d → a+c=b+2 → r=48 → c=k
```

## D12-canonical. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → c=26 → d=41 → 2*a+5*b=2*d → b=k
```

## D12-paraphrased. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → c=26 → d=41 → 2*a+5*b=2*d → b=k
```

## D12-shuffled. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, 2*a+5*b=2*d → a+b=c → d=41 → c=26 → b=k
```

## D12-renamed. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z v y u : Nat, z+v=y → y=26 → u=41 → 2*z+5*v=2*u → v=k
```

## D12-distractors. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b=c → c=26 → d=41 → 2*a+5*b=2*d → r=48 → b=k
```

## D13-canonical. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=4 → b=7 → c=2*a+b → d=c+3*b → d=k
```

## D13-paraphrased. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=4 → b=7 → c=2*a+b → d=c+3*b → d=k
```

## D13-shuffled. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, d=c+3*b → a=4 → c=2*a+b → b=7 → d=k
```

## D13-renamed. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z v y w : Nat, z=4 → v=7 → y=2*z+v → w=y+3*v → w=k
```

## D13-distractors. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a=4 → b=7 → c=2*a+b → d=c+3*b → r=48 → d=k
```

## D14-canonical. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=50 → a=b+8 → c=3*a → d=5*b → c+d=k
```

## D14-paraphrased. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=50 → a=b+8 → c=3*a → d=5*b → c+d=k
```

## D14-shuffled. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, d=5*b → c=3*a → a=b+8 → a+b=50 → c+d=k
```

## D14-renamed. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u x w v : Nat, u+x=50 → u=x+8 → w=3*u → v=5*x → w+v=k
```

## D14-distractors. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b=50 → a=b+8 → c=3*a → d=5*b → r=48 → c+d=k
```

## D15-canonical. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → 2*a+3*b=d → c=31 → d=79 → b=k
```

## D15-paraphrased. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → 2*a+3*b=d → c=31 → d=79 → b=k
```

## D15-shuffled. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, d=79 → c=31 → a+b=c → 2*a+3*b=d → b=k
```

## D15-renamed. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z v u x : Nat, z+v=u → 2*z+3*v=x → u=31 → x=79 → v=k
```

## D15-distractors. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d r : Nat, a+b=c → 2*a+3*b=d → c=31 → d=79 → r=48 → b=k
```

## P16-canonical. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=600 → a=100 → 10*c=9*a → 20*d=b → e=c+d → 23*c=k*e
```

## P16-paraphrased. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=600 → a=100 → 10*c=9*a → 20*d=b → e=c+d → 23*c=k*e
```

## P16-shuffled. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, 20*d=b → 10*c=9*a → a=100 → a+b=600 → e=c+d → 23*c=k*e
```

## P16-renamed. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y u x w v : Nat, y+u=600 → y=100 → 10*x=9*y → 20*w=u → v=x+w → 23*x=k*v
```

## P16-distractors. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+b=600 → a=100 → 10*c=9*a → 20*d=b → e=c+d → r=48 → 23*c=k*e
```

## P17-canonical. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=210 → a=b+30 → 8*c=a → 6*d=b → c+d=e → 100*c=k*e
```

## P17-paraphrased. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=210 → a=b+30 → 8*c=a → 6*d=b → c+d=e → 100*c=k*e
```

## P17-shuffled. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, 8*c=a → c+d=e → a=b+30 → 6*d=b → a+b=210 → 100*c=k*e
```

## P17-renamed. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u y x v z : Nat, u+y=210 → u=y+30 → 8*x=u → 6*v=y → x+v=z → 100*x=k*z
```

## P17-distractors. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+b=210 → a=b+30 → 8*c=a → 6*d=b → c+d=e → r=48 → 100*c=k*e
```

## P18-canonical. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=112 → b=91 → 5*d=200 → a+b+d=200+c → e+2*c=a+b → e=k
```

## P18-paraphrased. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=112 → b=91 → 5*d=200 → a+b+d=200+c → e+2*c=a+b → e=k
```

## P18-shuffled. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=112 → 5*d=200 → b=91 → e+2*c=a+b → a+b+d=200+c → e=k
```

## P18-renamed. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x z y w v : Nat, x=112 → z=91 → 5*w=200 → x+z+w=200+y → v+2*y=x+z → v=k
```

## P18-distractors. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a=112 → b=91 → 5*d=200 → a+b+d=200+c → e+2*c=a+b → r=48 → e=k
```

## P19-canonical. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+e=320 → a=3*e → b+c+d=e → b=2*c → c=3*d → b+d=k
```

## P19-paraphrased. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+e=320 → a=3*e → b+c+d=e → b=2*c → c=3*d → b+d=k
```

## P19-shuffled. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=3*e → b+c+d=e → c=3*d → b=2*c → a+e=320 → b+d=k
```

## P19-renamed. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u x v z w : Nat, u+w=320 → u=3*w → x+v+z=w → x=2*v → v=3*z → x+z=k
```

## P19-distractors. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+e=320 → a=3*e → b+c+d=e → b=2*c → c=3*d → r=48 → b+d=k
```

## P20-canonical. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=270 → 2*a=b → c+d=b → 2*c=d → 12*e=d → e=k
```

## P20-paraphrased. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=270 → 2*a=b → c+d=b → 2*c=d → 12*e=d → e=k
```

## P20-shuffled. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, 12*e=d → c+d=b → 2*a=b → a+b=270 → 2*c=d → e=k
```

## P20-renamed. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x u z v w : Nat, x+u=270 → 2*x=u → z+v=u → 2*z=v → 12*w=v → w=k
```

## P20-distractors. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+b=270 → 2*a=b → c+d=b → 2*c=d → 12*e=d → r=48 → e=k
```

## D16-canonical. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=c → 3*a+4*b=2*d → e+c=d+2 → e=12 → d=22 → a=k
```

## D16-paraphrased. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=c → 3*a+4*b=2*d → e+c=d+2 → e=12 → d=22 → a=k
```

## D16-shuffled. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, 3*a+4*b=2*d → a+b=c → d=22 → e=12 → e+c=d+2 → a=k
```

## D16-renamed. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ w x v z u : Nat, w+x=v → 3*w+4*x=2*z → u+v=z+2 → u=12 → z=22 → w=k
```

## D16-distractors. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+b=c → 3*a+4*b=2*d → e+c=d+2 → e=12 → d=22 → r=48 → a=k
```

## D17-canonical. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b+c=d → 2*a+3*b=e → e+1=d → d=43 → a=2*b → c=k
```

## D17-paraphrased. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b+c=d → 2*a+3*b=e → e+1=d → d=43 → a=2*b → c=k
```

## D17-shuffled. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b+c=d → 2*a+3*b=e → d=43 → a=2*b → e+1=d → c=k
```

## D17-renamed. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ w z y u v : Nat, w+z+y=u → 2*w+3*z=v → v+1=u → u=43 → w=2*z → y=k
```

## D17-distractors. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a+b+c=d → 2*a+3*b=e → e+1=d → d=43 → a=2*b → r=48 → c=k
```

## D18-canonical. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=5 → b=8 → c=a+b → d=b+c → e=c+d → e=k
```

## D18-paraphrased. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=5 → b=8 → c=a+b → d=b+c → e=c+d → e=k
```

## D18-shuffled. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, c=a+b → a=5 → d=b+c → e=c+d → b=8 → e=k
```

## D18-renamed. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v z x u y : Nat, v=5 → z=8 → x=v+z → u=z+x → y=x+u → y=k
```

## D18-distractors. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a=5 → b=8 → c=a+b → d=b+c → e=c+d → r=48 → e=k
```

## D19-canonical. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=40 → d=24 → e=3*a → b+c=d → 4*b+6*c=e → c=k
```

## D19-paraphrased. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=40 → d=24 → e=3*a → b+c=d → 4*b+6*c=e → c=k
```

## D19-shuffled. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, 4*b+6*c=e → a=40 → d=24 → e=3*a → b+c=d → c=k
```

## D19-renamed. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x w z u v : Nat, x=40 → u=24 → v=3*x → w+z=u → 4*w+6*z=v → z=k
```

## D19-distractors. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a=40 → d=24 → e=3*a → b+c=d → 4*b+6*c=e → r=48 → c=k
```

## D20-canonical. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=144 → 4*b=a → b+c=a → 3*d=c → d+e=c → e=k
```

## D20-paraphrased. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=144 → 4*b=a → b+c=a → 3*d=c → d+e=c → e=k
```

## D20-shuffled. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, b+c=a → a=144 → 4*b=a → 3*d=c → d+e=c → e=k
```

## D20-renamed. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ y x z u w : Nat, y=144 → 4*x=y → x+z=y → 3*u=z → u+w=z → w=k
```

## D20-distractors. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e r : Nat, a=144 → 4*b=a → b+c=a → 3*d=c → d+e=c → r=48 → e=k
```

## P21-canonical. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b+c=600 → a=2*b → b=3*c → 12*d=a → 10*e=b → 5*f=c → d+e+f=k
```

## P21-paraphrased. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b+c=600 → a=2*b → b=3*c → 12*d=a → 10*e=b → 5*f=c → d+e+f=k
```

## P21-shuffled. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=2*b → 10*e=b → 5*f=c → 12*d=a → a+b+c=600 → b=3*c → d+e+f=k
```

## P21-renamed. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ w u x z y v : Nat, w+u+x=600 → w=2*u → u=3*x → 12*z=w → 10*y=u → 5*v=x → z+y+v=k
```

## P21-distractors. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b+c=600 → a=2*b → b=3*c → 12*d=a → 10*e=b → 5*f=c → r=48 → d+e+f=k
```

## P22-canonical. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=400 → 3*a=2*b → 4*c=a → 3*d=b → e=c+d → 5*f=4*e → f=k
```

## P22-paraphrased. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=400 → 3*a=2*b → 4*c=a → 3*d=b → e=c+d → 5*f=4*e → f=k
```

## P22-shuffled. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 4*c=a → 3*a=2*b → 3*d=b → a+b=400 → e=c+d → 5*f=4*e → f=k
```

## P22-renamed. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ z y u x v w : Nat, z+y=400 → 3*z=2*y → 4*u=z → 3*x=y → v=u+x → 5*w=4*v → w=k
```

## P22-distractors. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b=400 → 3*a=2*b → 4*c=a → 3*d=b → e=c+d → 5*f=4*e → r=48 → f=k
```

## P23-canonical. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=70 → b=60 → c=50 → d=68 → e=12 → f+d=a+b+c+e → f=k
```

## P23-paraphrased. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=70 → b=60 → c=50 → d=68 → e=12 → f+d=a+b+c+e → f=k
```

## P23-shuffled. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, c=50 → b=60 → f+d=a+b+c+e → e=12 → a=70 → d=68 → f=k
```

## P23-renamed. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ x u y z v w : Nat, x=70 → u=60 → y=50 → z=68 → v=12 → w+z=x+u+y+v → w=k
```

## P23-distractors. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a=70 → b=60 → c=50 → d=68 → e=12 → f+d=a+b+c+e → r=48 → f=k
```

## P24-canonical. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=1000 → 3*a=2*b → 8*c=a → 20*d=b → e=c+d → e+f=1000 → f=k
```

## P24-paraphrased. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=1000 → 3*a=2*b → 8*c=a → 20*d=b → e=c+d → e+f=1000 → f=k
```

## P24-shuffled. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 20*d=b → 8*c=a → 3*a=2*b → e+f=1000 → e=c+d → a+b=1000 → f=k
```

## P24-renamed. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u y z v w x : Nat, u+y=1000 → 3*u=2*y → 8*z=u → 20*v=y → w=z+v → w+x=1000 → x=k
```

## P24-distractors. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b=1000 → 3*a=2*b → 8*c=a → 20*d=b → e=c+d → e+f=1000 → r=48 → f=k
```

## P25-canonical. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=360 → a=b+40 → 5*c=3*a → 4*d=b → e=c+d → 4*f=3*d → 80*f=k*e
```

## P25-paraphrased. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=360 → a=b+40 → 5*c=3*a → 4*d=b → e=c+d → 4*f=3*d → 80*f=k*e
```

## P25-shuffled. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 4*f=3*d → a+b=360 → e=c+d → 5*c=3*a → 4*d=b → a=b+40 → 80*f=k*e
```

## P25-renamed. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v x w y u z : Nat, v+x=360 → v=x+40 → 5*w=3*v → 4*y=x → u=w+y → 4*z=3*y → 80*z=k*u
```

## P25-distractors. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b=360 → a=b+40 → 5*c=3*a → 4*d=b → e=c+d → 4*f=3*d → r=48 → 80*f=k*e
```

## D21-canonical. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=420 → b+c=a → 4*b=3*c → 9*d=b → 12*e=c → f+d+e=a → f=k
```

## D21-paraphrased. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=420 → b+c=a → 4*b=3*c → 9*d=b → 12*e=c → f+d+e=a → f=k
```

## D21-shuffled. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 4*b=3*c → a=420 → f+d+e=a → 9*d=b → 12*e=c → b+c=a → f=k
```

## D21-renamed. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v y x z u w : Nat, v=420 → y+x=v → 4*y=3*x → 9*z=y → 12*u=x → w+z+u=v → w=k
```

## D21-distractors. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a=420 → b+c=a → 4*b=3*c → 9*d=b → 12*e=c → f+d+e=a → r=48 → f=k
```

## D22-canonical. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=c → c=18 → a=2*b → d=5*a → e=7*b → f+c=d+e → f=k
```

## D22-paraphrased. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=c → c=18 → a=2*b → d=5*a → e=7*b → f+c=d+e → f=k
```

## D22-shuffled. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, e=7*b → d=5*a → c=18 → a+b=c → f+c=d+e → a=2*b → f=k
```

## D22-renamed. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ w z u v x y : Nat, w+z=u → u=18 → w=2*z → v=5*w → x=7*z → y+u=v+x → y=k
```

## D22-distractors. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b=c → c=18 → a=2*b → d=5*a → e=7*b → f+c=d+e → r=48 → f=k
```

## D23-canonical. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=5 → b=4 → c=2*a+b → d=a+2*b → e=2*c+d → f=c+2*d → e+2*f=k
```

## D23-paraphrased. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=5 → b=4 → c=2*a+b → d=a+2*b → e=2*c+d → f=c+2*d → e+2*f=k
```

## D23-shuffled. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, e=2*c+d → d=a+2*b → f=c+2*d → b=4 → c=2*a+b → a=5 → e+2*f=k
```

## D23-renamed. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u w v z x y : Nat, u=5 → w=4 → v=2*u+w → z=u+2*w → x=2*v+z → y=v+2*z → x+2*y=k
```

## D23-distractors. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a=5 → b=4 → c=2*a+b → d=a+2*b → e=2*c+d → f=c+2*d → r=48 → e+2*f=k
```

## D24-canonical. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=4 → b=8 → 3*a+4*b=2*c → a+b+f=c+2 → d+e=f → 3*d+4*e=2*c → e=k
```

## D24-paraphrased. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=4 → b=8 → 3*a+4*b=2*c → a+b+f=c+2 → d+e=f → 3*d+4*e=2*c → e=k
```

## D24-shuffled. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 3*a+4*b=2*c → a+b+f=c+2 → 3*d+4*e=2*c → d+e=f → a=4 → b=8 → e=k
```

## D24-renamed. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ v u y z x w : Nat, v=4 → u=8 → 3*v+4*u=2*y → v+u+w=y+2 → z+x=w → 3*z+4*x=2*y → x=k
```

## D24-distractors. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a=4 → b=8 → 3*a+4*b=2*c → a+b+f=c+2 → d+e=f → 3*d+4*e=2*c → r=48 → e=k
```

## D25-canonical. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=90 → a=2*b → c=3*a → d=5*b → e+f=54 → 5*e+8*f=c+d → f=k
```

## D25-paraphrased. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=90 → a=2*b → c=3*a → d=5*b → e+f=54 → 5*e+8*f=c+d → f=k
```

## D25-shuffled. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, 5*e+8*f=c+d → c=3*a → d=5*b → a=2*b → e+f=54 → a+b=90 → f=k
```

## D25-renamed. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ u y v x w z : Nat, u+y=90 → u=2*y → v=3*u → x=5*y → w+z=54 → 5*w+8*z=v+x → z=k
```

## D25-distractors. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f r : Nat, a+b=90 → a=2*b → c=3*a → d=5*b → e+f=54 → 5*e+8*f=c+d → r=48 → f=k
```
