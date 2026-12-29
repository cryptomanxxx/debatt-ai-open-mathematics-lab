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

The success criterion was met: the exact order is settled for every m from 1 to 10. The hypothesis is **refuted**, by width 6 alone.

| m | possible columns | K(m) | shortest order |
| --- | --- | --- | --- |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 2 | 2 |
| 3 | 5 | 4 | 4 |
| 4 | 8 | 5 | 5 |
| 5 | 13 | 9 | 9 |
| **6** | **21** | **12** | **11** |
| 7 | 34 | 21 | 21 |
| 8 | 55 | 30 | 30 |
| 9 | 89 | 51 | 51 |
| 10 | 144 | 76 | 76 |
| 11 | 233 | 127 | 127 |
| 12 | 377 | 195 | 195 |
| 13 | 610 | 322 | 322 |
| 14 | 987 | 504 | 504 |

- `proven (informal)`: the orders in the table are exact, by the argument below. It is computer-assisted and has not been formally verified. For m from 11 to 14 the modular rank was full, which is enough to settle those widths too.
- `proven (informal)`: for m = 6 the shortest recurrence, valid for every n ≥ 0, is

  a(n+11) = 8a(n+10) + 62a(n+9) − 78a(n+8) − 375a(n+7) + 300a(n+6) + 486a(n+5) − 385a(n+4) − 30a(n+3) + 52a(n+2) − 2a(n+1) − a(n).
- `numerical evidence`: a_m(n) agrees with direct enumeration of all subsets of the cells for every grid with m, n ≤ 6 and at most 12 cells, and a_m(n) = a_n(m) for m and n from 1 to 10.

### The argument

Write v for the all-ones vector and e for the empty column, so a_m(n) is the e-entry of Qⁿv.

**At most K(m).** Q is a K(m) × K(m) matrix, so its characteristic polynomial gives a recurrence of order K(m) (Cayley–Hamilton).

**At least K(m), for m ≠ 6.** A recurrence of order r < K(m), valid from n = 0, makes the columns of H linearly dependent. The computed rank of H modulo 2⁶¹ − 1 is K(m), so its determinant is not zero and no such recurrence exists.

**Width 6.** The characteristic polynomial of Q is (x − 1)g(x), where g is irreducible of degree 11. The eigenvalue 1 is simple. It has an eigenvector u that is zero except at four columns, counted up to reflection:

| column | 000101 | 001010 | 010010 | 100001 |
| --- | --- | --- | --- | --- |
| entry of u | −1 | 1 | −1 | 1 |

In particular u is 0 at the empty column. Since (Q − 1)g(Q)v = 0, the vector g(Q)v is a multiple of u, and so is Qⁿg(Q)v for every n. Its e-entry is therefore 0, which says that g gives a recurrence of order 11. A shorter one is impossible, because the exact rank of H is 11.

**Recurrences that start later.** Q is invertible in every case (full rank modulo the prime), so the recurrence of length K(m) can also be run backwards. A recurrence that holds from some point on then holds from n = 0, so none of the orders can be lowered by skipping initial terms.

### Factorisation, as planned under step 6

For m from 1 to 10 the characteristic polynomial of Q is irreducible over the rationals, except for m = 6. Irreducibility alone implies order K(m): the shortest recurrence's polynomial divides the characteristic polynomial. This confirms the table for those widths in a second way.

### Comparison with the OEIS

**The orders are already known.** [A089935](https://oeis.org/A089935) lists the order of the recurrence for widths 1 to 23, and all values here agree with it. Its page, opened on 2026-12-29, says that width 6 is the only known case below the upper bound, which it gives as a(n) ≤ A001224(n+1). That entry was found only after the run, so it did not influence the plan. The backlog hypothesis was thus already contradicted by published data. What this report adds is a checkable argument for each width and an explanation of the drop at width 6. We do not know whether that explanation has been published.

K(m) agrees with [A001224](https://oeis.org/A001224). Searches with computed terms led to A051736 and A051737 (widths 3 and 4) and A089936 to A089938 (widths 5 to 7). All are in the local copy of the OEIS.

### To reproduce

From the repository root with the setup in [docs/tools.md](../../docs/tools.md) (Python 3.13.18, python-flint 0.9.0, no random numbers):

```bash
python experiments/2026-12-29-independent-sets-strip/recurrence.py
```

The output is in [results.txt](results.txt). As an addition after the plan, the same script with the argument `17` also gave full rank for widths 15 to 17: see [results-to-17.txt](results-to-17.txt).

## Limitations

- The orders are a reproduction of known values, and A089935 goes further, to width 23.
- The proof relies on the script and on python-flint for ranks and factorisation. Only the small eigenvector for width 6 can easily be checked by hand.
- Nothing is proven for all widths at once. That 6 is the only exception remains open here.
- The literature search was short: a few arXiv queries and one web search, which found no paper on the shortest order. Related papers on counting independent sets in grids were listed but not read.

## Next step

MA-007 in the backlog: test whether the characteristic polynomial stays irreducible for larger widths, and look for the reason behind the eigenvector at width 6.
