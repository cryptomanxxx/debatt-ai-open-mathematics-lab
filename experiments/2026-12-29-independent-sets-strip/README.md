# The shortest recurrence for independent sets on a grid strip

Question MA-002 in the [research backlog](../../docs/research-backlog.md).

## Question

Let a_m(n) be the number of independent sets in the m × n grid graph: the ways to choose cells so that no two chosen cells share a side. For a fixed width m, how long is the shortest linear recurrence with constant coefficients that a_m satisfies?

## Hypothesis

The shortest order equals K(m), the number of possible columns counted up to reflection. A possible column is a string of m bits without two adjacent ones.

## Method

1. Build the K(m) × K(m) matrix Q exactly. Rows and columns stand for columns of the grid up to reflection, and an entry counts the ways to place the second next to a fixed representative of the first. Then a_m(n) is the entry of Qⁿ·(1, …, 1) for the empty column, with a_m(0) = 1.
2. Upper bound: by the Cayley–Hamilton theorem the characteristic polynomial of Q gives a recurrence of order K(m).
3. Lower bound: form the K(m) × K(m) Hankel matrix H with entries a_m(i + j). If the shortest order is below K(m), the determinant of H is zero. A non-zero determinant modulo one prime is therefore enough to rule out a shorter recurrence. The determinant of Q is checked in the same way, to rule out a shorter recurrence that only starts to hold later.
4. For m from 1 to 10, compute the rank of H over the integers. For m from 1 to 14, compute it modulo the prime 2⁶¹ − 1.
5. Checks: compare a_m(n) with direct enumeration on small grids, and compare the terms and K(m) with the OEIS.
6. Secondary: factor the characteristic polynomial of Q for m up to 10. This can show what a proof for every m would need. It does not affect the outcome.

Success criterion, fixed before the run: the exact order is settled for every m from 1 to 10. The hypothesis is supported if the order is K(m) each time, and refuted if it is lower for any m. A width where only the modular rank is deficient, for m from 11 to 14, is reported as unsettled unless an exact computation settles it.

## Results

Not run yet.

## Limitations

To be written after the run.

## Next step

To be written after the run.
