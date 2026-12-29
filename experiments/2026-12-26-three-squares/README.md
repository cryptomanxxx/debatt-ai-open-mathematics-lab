# Numbers that are not sums of three squares

Question MA-001 in the [research backlog](../../docs/research-backlog.md).

## Question

Can the easy direction of the three-square theorem be proven in core Lean, without Mathlib: that no number of the form 4^a(8b + 7) is a sum of three squares?

## Hypothesis

Yes, with only the standard axioms. This is a classical result, so nothing here is new mathematics.

Before this plan was written, the case a = 0 had already been proven in a feasibility check while the backlog was prepared. The step from a to a + 1 had not been tried.

## Method

1. `Proof.lean` states and proves the theorem for all natural numbers a, b, x, y and z. Squares leave remainder 0, 1 or 4 modulo 8, which settles a = 0. If x² + y² + z² is divisible by 4, then x, y and z are all even, which gives the induction step.
2. `check.py` lists every n up to 10,000 that is not a sum of three squares, by enumeration, and compares the list with the numbers of the form 4^a(8b + 7). This tests that the formal statement describes the intended numbers.

Success criterion, fixed before the run: `tools/lean.py` prints `ok` for the full statement, and the two lists are identical. If either fails, the result is reported as negative or inconclusive.

## Results

The success criterion was met.

- `proven (Lean)`: for all natural numbers a, b, x, y and z, x² + y² + z² ≠ 4^a(8b + 7). The theorem is `not_sum_of_three_squares` in [Proof.lean](Proof.lean). It compiles in Lean 4.33.0 and rests only on Lean's standard axioms.
- `numerical evidence`: for n from 0 to 10,000, the numbers that are not sums of three squares are exactly those of the form 4^a(8b + 7). There are 1,665 of them. The search is exhaustive in this range.

The formal statement matches the question directly: it uses natural numbers and writes each square as a product. Allowing negative integers would change nothing, since x and −x have the same square.

As a check added after the plan, the same proof was tried with 7 replaced by 6. Lean rejected it, as it should: 6 = 1 + 1 + 4 is a sum of three squares.

The list matches [A004215](https://oeis.org/A004215) in the local copy of the OEIS, searched with the terms from 7 to 63.

To reproduce, from the repository root with the setup in [docs/tools.md](../../docs/tools.md) (Python 3.13, no random numbers):

```bash
python -m tools.lean experiments/2026-12-26-three-squares/Proof.lean
python experiments/2026-12-26-three-squares/check.py
```

`python figure.py`, run in this folder, draws the [cover image](../../research/article-images/ma-001-results.png) for an article with Matplotlib 3.11.2. It was added on 2026-12-29 and changes no result.

## Limitations

- The result is classical. The contribution is a short, self-contained formal proof that needs no library.
- Only one direction is proven. That every other number is a sum of three squares is the hard direction. Here it is supported only by the enumeration up to 10,000, which is not a proof.
- No search was made for earlier Lean proofs of the same statement.

## Next step

MA-003 in the backlog: prove a recurrence about sets that are counted, where the definition itself has to be justified. The hard direction of this theorem is out of reach without a library such as Mathlib.
