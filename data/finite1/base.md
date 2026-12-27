# finite1 · Base problems

English summaries with the exact Lean goals. For the original prompts, including wording and block order, see [index.jsonl](index.jsonl) and the generator.

## P01. Complement · Probability · level 1 · pilot

Find the numerator `k` of the probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=80 → b=57 → a=k
```

## P02. Two colors · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `60`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=60 → a=2*b → b=k
```

## P03. Threshold · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `49`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a+b=49 → b=a+9 → b=k
```

## P04. Two ways to win · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `36`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=7 → b=5 → a+b=k
```

## P05. Admission · Probability · level 1 · holdout

Find the numerator `k` of the probability with fixed denominator `120`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 3*a=120 → 4*b=a → b=k
```

## D01. Handshakes · Discrete mathematics · level 1 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=46 → 2*b=a → b=k
```

## D02. Matching · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 2*a+b=37 → b=5 → a=k
```

## D03. Codes · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=14 → b=3*a → b=k
```

## D04. Tree · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, a=28 → b+1=a → b=k
```

## D05. Slots · Discrete mathematics · level 1 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b : Nat, 7*a+b=73 → a=10 → b=k
```

## P06. Two languages · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=54 → b=41 → a+b=78+c → c=k
```

## P07. Three sectors · Probability · level 2 · pilot

Find the numerator `k` of the probability with fixed denominator `72`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=72 → b=2*a → c=b+7 → a=k
```

## P08. False alarm · Probability · level 2 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, 3*a=90 → a=b+c → b=6 → 100*c=k*a
```

## P09. Two machines · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=90 → 15*b=a → 10*c+a=150 → b+c=k
```

## P10. Three zones · Probability · level 2 · holdout

Find the numerator `k` of the probability with fixed denominator `64`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a+b+c=64 → c=28 → a=5*b → b=k
```

## D06. Bipartite graph · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=20 → c=3*a → c=4*b → b=k
```

## D07. Connected components · Discrete mathematics · level 2 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=53 → b=41 → b+c=a → c=k
```

## D08. Ternary strings · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=8 → b=22 → c=2*a+2*b → c=k
```

## D09. Seating · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=16 → b+c=12*a → b=157 → c=k
```

## D10. Tournament · Discrete mathematics · level 2 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c : Nat, a=45 → b=11 → c+b=3*a → c=k
```

## P11. Symmetric difference · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `160`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=95 → b=83 → a+b=130+c → d+2*c=a+b → d=k
```

## P12. Mixed batches · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `240`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=240 → a=2*b → 20*c=a → 8*d=b → c+d=k
```

## P13. Two stages · Probability · level 3 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=180 → a=2*b → c+d=a → c=30 → 100*d=k*a
```

## P14. Exactly one success · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=100 → a+b=60 → a+c=55 → d=20 → b+c=k
```

## P15. Residue classes · Probability · level 3 · holdout

Find the numerator `k` of the probability with fixed denominator `96`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b+c+d=96 → b=a+4 → c=2*a → d=b+3 → a+c=k
```

## D11. Plane graph · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=14 → d=48 → 2*b=d → a+c=b+2 → c=k
```

## D12. Two vertex types · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → c=26 → d=41 → 2*a+5*b=2*d → b=k
```

## D13. Paths in a DAG · Discrete mathematics · level 3 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a=4 → b=7 → c=2*a+b → d=c+3*b → d=k
```

## D14. Check-symbol code · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=50 → a=b+8 → c=3*a → d=5*b → c+d=k
```

## D15. Triples and pairs · Discrete mathematics · level 3 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d : Nat, a+b=c → 2*a+3*b=d → c=31 → d=79 → b=k
```

## P16. Diagnostics · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `23`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=600 → a=100 → 10*c=9*a → 20*d=b → e=c+d → 23*c=k*e
```

## P17. Two routes · Probability · level 4 · holdout

Find the numerator `k` of the conditional probability with fixed denominator `100`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=210 → a=b+30 → 8*c=a → 6*d=b → c+d=e → 100*c=k*e
```

## P18. Two subscriptions · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `200`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=112 → b=91 → 5*d=200 → a+b+d=200+c → e+2*c=a+b → e=k
```

## P19. Three prize tiers · Probability · level 4 · pilot

Find the numerator `k` of the probability with fixed denominator `320`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+e=320 → a=3*e → b+c+d=e → b=2*c → c=3*d → b+d=k
```

## P20. Two filters · Probability · level 4 · holdout

Find the numerator `k` of the probability with fixed denominator `270`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=270 → 2*a=b → c+d=b → 2*c=d → 12*e=d → e=k
```

## D16. Two face types · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b=c → 3*a+4*b=2*d → e+c=d+2 → e=12 → d=22 → a=k
```

## D17. Rooted tree · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a+b+c=d → 2*a+3*b=e → e+1=d → d=43 → a=2*b → c=k
```

## D18. Tiling · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=5 → b=8 → c=a+b → d=b+c → e=c+d → e=k
```

## D19. Incidences · Discrete mathematics · level 4 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=40 → d=24 → e=3*a → b+c=d → 4*b+6*c=e → c=k
```

## D20. Two deletion rounds · Discrete mathematics · level 4 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e : Nat, a=144 → 4*b=a → b+c=a → 3*d=c → d+e=c → e=k
```

## P21. Three suppliers · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `600`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b+c=600 → a=2*b → b=3*c → 12*d=a → 10*e=b → 5*f=c → d+e+f=k
```

## P22. Two selection channels · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `400`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=400 → 3*a=2*b → 4*c=a → 3*d=b → e=c+d → 5*f=4*e → f=k
```

## P23. Three events · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `150`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=70 → b=60 → c=50 → d=68 → e=12 → f+d=a+b+c+e → f=k
```

## P24. Classification errors · Probability · level 5 · holdout

Find the numerator `k` of the probability with fixed denominator `1000`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=1000 → 3*a=2*b → 8*c=a → 20*d=b → e=c+d → e+f=1000 → f=k
```

## P25. Outcome tree · Probability · level 5 · pilot

Find the numerator `k` of the conditional probability with fixed denominator `80`. Use the counts and constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=360 → a=b+40 → 5*c=3*a → 4*d=b → e=c+d → 4*f=3*d → 80*f=k*e
```

## D21. Lossy network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=420 → b+c=a → 4*b=3*c → 9*d=b → 12*e=c → f+d+e=a → f=k
```

## D22. Forest components · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=c → c=18 → a=2*b → d=5*a → e=7*b → f+c=d+e → f=k
```

## D23. Automaton · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=5 → b=4 → c=2*a+b → d=a+2*b → e=2*c+d → f=c+2*d → e+2*f=k
```

## D24. Planar network · Discrete mathematics · level 5 · holdout

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a=4 → b=8 → 3*a+4*b=2*c → a+b+f=c+2 → d+e=f → 3*d+4*e=2*c → e=k
```

## D25. Block system · Discrete mathematics · level 5 · pilot

Find the natural number `k` determined by the counting constraints below.

```lean
theorem goal : ∃ k : Nat, ∀ a b c d e f : Nat, a+b=90 → a=2*b → c=3*a → d=5*b → e+f=54 → 5*e+8*f=c+d → f=k
```
