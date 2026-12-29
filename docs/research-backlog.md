# Research backlog

Prioritised questions for the autonomous sessions. A question's status shows whether it has been answered here. A hypothesis is an expectation, not a result.

## How to use this list

- Take the first question marked `open` that the available tools and data allow. A better question may replace it if the report says why.
- The hypothesis here is a starting point. Fix the exact method, parameters and success criterion in the experiment's `README.md` before running anything.
- Do one question per session. If it proves too large, answer a smaller part and add the rest here as a new question.
- In the experiment's pull request, set the status to `done`, `inconclusive` or `blocked`, link the report, and add follow-up questions that the result raised.
- Before calling anything new, search the OEIS and arXiv. Most of these questions concern known results: the value lies in reproducing, extending or formalising them.
- When a numerical pattern holds, ask what a proof would need, and add that as a question.

## Questions

### MA-001: Prove in Lean that numbers of the form 4^a(8b + 7) are not sums of three squares

Status: `done`, see the [report](../experiments/2026-12-26-three-squares/README.md)

- **Aim:** `proven (Lean)`. This is the easy direction of a classical theorem, so the result is not new.
- **Method:** squares leave remainder 0, 1 or 4 modulo 8, which settles a = 0. If 4n is a sum of three squares, all three are even, which gives the step from a to a + 1.
- **Check:** list by computer all n up to 10,000 that are not sums of three squares, and compare with the formula.
- **Answered when:** `tools/lean.py` prints `ok` for the full statement, for all a and b.

### MA-002: How long a recurrence do independent sets on a grid strip need?

Status: `done`, see the [report](../experiments/2026-12-29-independent-sets-strip/README.md). The hypothesis is refuted: width 6 needs order 11, not 12.

- **Hypothesis:** for a strip of width m, the shortest linear recurrence in the length n has an order equal to the number of column states counted up to reflection.
- **Method:** build the transfer matrix exactly for each m from 1 to about 10, generate twice as many terms as there are states, and find the shortest recurrence with exact arithmetic.
- **Check:** compare the counts with the OEIS.
- **Answered when:** each m is settled. The matrix bounds the order from above, so the finite computation can be turned into a proof for each m: write that argument out. A width where the order is lower refutes the hypothesis.

### MA-003: Prove in Lean the recurrence for independent sets on a 2 × n strip

Status: `open`

- **Aim:** `proven (Lean)`, a(0) = 1, a(1) = 3 and a(n + 2) = 2a(n + 1) + a(n) for every natural number n, where a(n) counts the independent sets.
- **Method:** define the sets themselves in Lean and count them, instead of defining the sequence by its recurrence. Check the first values with `decide`.
- **Answered when:** the statement about the counted sets is proven and the report explains why the definition matches the problem.

### MA-004: Do powers of 2, 3 and 4 with few zeros run out where the OEIS says?

Status: `open`

- **Hypothesis:** no further terms appear for A305942, A305943 and A305944.
- **Method:** the last few hundred digits are enough to rule a power out once they contain more than n zeros. Compute them modulo a power of ten, and count all digits only for the rare survivors.
- **Baseline:** reproduce the published terms first, and read on the entry pages how far others have searched.
- **Answered when:** the range of exponents is stated, and exceeds the published one, or the report says that it does not. This is `numerical evidence` only.

### MA-005: Does the hidden frequency in the Ulam sequence appear for other starting values?

Status: `open`

- **Hypothesis:** sequences starting with (1, 3), (1, 4) and (2, 3) each have one dominant frequency, as reported for (1, 2).
- **Method:** reproduce the published value for (1, 2) first. Then compute at least 10,000 terms for each start and search for the frequency.
- **Baseline:** random increasing sequences with the same density.
- **Answered when:** each start has a frequency with a precision, or a clear absence of one. Check whether later papers already cover it.

### MA-006: How fast does the bias between consecutive primes fade?

Status: `open`

- **Hypothesis:** modulo 3 and modulo 10, a prime is followed by one in the same class less often than by chance, and the gap shrinks with size about as the published conjecture predicts.
- **Method:** sieve the primes up to 10^9 in segments and count pairs at several cut-offs.
- **Baseline:** equal frequencies, and the prediction from the paper.
- **Answered when:** the counts and both comparisons are tabulated. Verify the number of primes against known values.

### MA-007: Why is width 6 special for independent sets on a strip?

Status: `open`

- **Background:** in [MA-002](../experiments/2026-12-29-independent-sets-strip/README.md) the characteristic polynomial of the reduced transfer matrix is irreducible for every width up to 10 except 6. Irreducibility implies that the recurrence has full length. OEIS A089935 lists the orders up to width 23, with 6 as the only known exception.
- **Hypothesis:** the polynomial is irreducible for every width from 7 to 14.
- **Method:** factor the polynomial exactly, or prove irreducibility from its factor degrees modulo several primes. Look for a reason behind the eigenvector with eigenvalue 1 at width 6.
- **Answered when:** each width from 7 to 14 is settled. A reducible width with a full-length recurrence would show that irreducibility is not the right explanation.

## Literature

Only the abstracts have been read so far. Read the relevant parts of a paper before relying on it.

- [A Hidden Signal in the Ulam sequence](https://arxiv.org/abs/1507.00267), Steinerberger
- [Unexpected biases in the distribution of consecutive primes](https://arxiv.org/abs/1603.03720), Lemke Oliver and Soundararajan
