import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("three_squares_check", Path(__file__).with_name("check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def test_the_enumeration_on_numbers_checked_by_hand():
    # 7 and 15 are not sums of three squares; every other number up to 16 is.
    assert check.not_sums(16) == [7, 15]


def test_the_formula_includes_powers_of_four():
    assert check.of_the_form(63) == [7, 15, 23, 28, 31, 39, 47, 55, 60, 63]


def test_the_reported_result():
    counted = check.not_sums(check.LIMIT)
    assert counted == check.of_the_form(check.LIMIT)
    assert len(set(counted)) == len(counted)


def test_figure_marks_exactly_the_impossible_numbers(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).parent))
    figure_spec = importlib.util.spec_from_file_location("three_squares_figure", Path(__file__).with_name("figure.py"))
    figure = importlib.util.module_from_spec(figure_spec)
    figure_spec.loader.exec_module(figure)
    texts = figure.draw().axes[0].texts
    assert [int(text.get_text()) for text in texts] == list(range(64))
    marked = [int(text.get_text()) for text in texts if text.get_color() == "white"]
    assert marked == check.of_the_form(63)
