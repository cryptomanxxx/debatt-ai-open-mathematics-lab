"""Find the order of the shortest recurrence for independent sets on an m x n grid.

    python experiments/2026-12-29-independent-sets-strip/recurrence.py [largest width]
"""

import sys

from flint import fmpz_mat, nmod_mat

PRIME = 2**61 - 1
EXACT_LIMIT = 10
MODULAR_LIMIT = 14


def columns(m):
    """All m-bit columns without two adjacent ones, the empty column first."""
    return [s for s in range(1 << m) if s & (s >> 1) == 0]


def reflect(s, m):
    return int(format(s, f"0{m}b")[::-1], 2)


def quotient(m):
    """The transfer matrix on columns up to reflection. Index 0 is the empty column."""
    states = columns(m)
    representatives = [s for s in states if s <= reflect(s, m)]
    index = {s: i for i, s in enumerate(representatives)}
    orbit = {s: index[min(s, reflect(s, m))] for s in states}
    rows = [[0] * len(representatives) for _ in representatives]
    for i, s in enumerate(representatives):
        for t in states:
            if s & t == 0:
                rows[i][orbit[t]] += 1
    return rows


def terms(matrix, vector, count):
    """a(0), ..., a(count - 1), where `matrix` is Q and `vector` is all ones."""
    found = []
    for _ in range(count):
        found.append(int(vector[0, 0]))
        vector = matrix * vector
    return found


def exact_terms(m, count):
    rows = quotient(m)
    return terms(fmpz_mat(rows), fmpz_mat([[1] for _ in rows]), count)


def hankel(sequence, size):
    return [[sequence[i + j] for j in range(size)] for i in range(size)]


def exact_rank(m):
    size = len(quotient(m))
    return fmpz_mat(hankel(exact_terms(m, 2 * size), size)).rank()


def modular_ranks(m):
    """The ranks of the Hankel matrix and of Q modulo PRIME."""
    rows = quotient(m)
    size = len(rows)
    matrix = nmod_mat(rows, PRIME)
    sequence = terms(matrix, nmod_mat([[1] for _ in rows], PRIME), 2 * size)
    return nmod_mat(hankel(sequence, size), PRIME).rank(), matrix.rank()


def factor_degrees(m):
    """Degrees of the irreducible factors of the characteristic polynomial, with multiplicity."""
    _, factors = fmpz_mat(quotient(m)).charpoly().factor()
    return sorted(f.degree() for f, power in factors for _ in range(power))


def width_six_vector():
    """An eigenvector of Q for m = 6 with eigenvalue 1 and entry 0 at the empty column."""
    values = {0b000101: -1, 0b001010: 1, 0b010010: -1, 0b100001: 1}
    return [values.get(s, 0) for s in columns(6) if s <= reflect(s, 6)]


def width_six_recurrence():
    """Coefficients of the characteristic polynomial divided by x - 1, constant term first."""
    _, factors = fmpz_mat(quotient(6)).charpoly().factor()
    return [int(c) for c in max((f for f, _ in factors), key=lambda f: f.degree())]


def main(limit=MODULAR_LIMIT):
    print("m columns K(m) exact_rank rank_mod_p rank_Q_mod_p factor_degrees")
    for m in range(1, limit + 1):
        exact = m <= EXACT_LIMIT
        print(
            m, len(columns(m)), len(quotient(m)), exact_rank(m) if exact else "-",
            *modular_ranks(m), factor_degrees(m) if exact else "-", flush=True,
        )
    print("width 6, coefficients from the constant term up:", width_six_recurrence())


if __name__ == "__main__":
    main(*map(int, sys.argv[1:2]))
