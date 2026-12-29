import importlib.util
from itertools import product
from pathlib import Path

import pytest
from flint import fmpz_mat

FOLDER = Path(__file__).parent
spec = importlib.util.spec_from_file_location("strip_recurrence", FOLDER / "recurrence.py")
recurrence = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recurrence)


def count_directly(m, n):
    """Try every subset of the cells, without using columns or a transfer matrix."""
    cells = list(product(range(m), range(n)))
    edges = [(i, j) for i, (a, b) in enumerate(cells) for j, (c, d) in enumerate(cells) if (c, d) in ((a + 1, b), (a, b + 1))]
    return sum(all(not (s >> i & s >> j & 1) for i, j in edges) for s in range(1 << len(cells)))


@pytest.mark.parametrize("m, n", [(m, n) for m in range(1, 7) for n in range(1, 7) if m * n <= 12])
def test_terms_match_direct_enumeration(m, n):
    assert recurrence.exact_terms(m, n + 1)[n] == count_directly(m, n)


def test_the_grid_can_be_turned():
    table = [recurrence.exact_terms(m, 11) for m in range(1, 11)]
    assert all(table[m - 1][n] == table[n - 1][m] for m in range(1, 11) for n in range(1, 11))


@pytest.mark.parametrize("m", range(1, recurrence.EXACT_LIMIT + 1))
def test_exact_order(m):
    size = len(recurrence.quotient(m))
    assert recurrence.exact_rank(m) == (11 if m == 6 else size)
    assert recurrence.factor_degrees(m) == ([1, 11] if m == 6 else [size])


@pytest.mark.parametrize("m", range(1, recurrence.MODULAR_LIMIT + 1))
def test_modular_ranks(m):
    size = len(recurrence.quotient(m))
    assert recurrence.modular_ranks(m) == (11 if m == 6 else size, size)


def test_the_width_six_argument():
    vector = recurrence.width_six_vector()
    assert any(vector) and vector[0] == 0
    column = fmpz_mat([[v] for v in vector])
    assert fmpz_mat(recurrence.quotient(6)) * column == column


def test_the_width_six_recurrence():
    coefficients = recurrence.width_six_recurrence()
    assert len(coefficients) == 12 and coefficients[-1] == 1
    sequence = recurrence.exact_terms(6, 60)
    assert all(sum(c * sequence[n + i] for i, c in enumerate(coefficients)) == 0 for n in range(49))


def test_the_committed_results(capsys):
    recurrence.main()
    assert capsys.readouterr().out == (FOLDER / "results.txt").read_text(encoding="utf-8")
