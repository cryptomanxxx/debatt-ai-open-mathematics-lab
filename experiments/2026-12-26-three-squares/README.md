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

Not run yet.

## Limitations

To be written after the run.

## Next step

To be written after the run.
