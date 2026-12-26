"""These tests run the real Lean, which is downloaded on first use."""

from pathlib import Path

import pytest

from tools.lean import check

EXPERIMENTS = Path(__file__).resolve().parent.parent / "experiments"


@pytest.mark.parametrize("path", sorted(EXPERIMENTS.rglob("*.lean")), ids=str)
def test_every_proof_in_the_repository(path):
    assert check(path) == []


def check_source(folder, source):
    path = folder / "Example.lean"
    path.write_text(source, encoding="utf-8")
    return check(path)


@pytest.mark.parametrize(
    "source",
    [
        "theorem t (a b : Nat) : a + b = b + a := by omega",
        "theorem t (p : Prop) : p ∨ ¬p := Classical.em p",
        "/- a /- nested -/ theorem old : False := sorry -/\ntheorem t : True := trivial",
    ],
    ids=["omega", "classical", "commented-out"],
)
def test_accepts_a_proof(tmp_path, source):
    assert check_source(tmp_path, source) == []


@pytest.mark.parametrize(
    "source, reason",
    [
        ("theorem t : 1 = 2 := rfl", "Lean failed"),
        ("theorem t : 1 = 2 := sorry", "t uses sorry"),
        ("theorem t : 2 ^ 64 % 7 = 2 := by native_decide", "t rests on non-standard axioms"),
        ("def x := 1", "no theorem found"),
        (
            "theorem Good.t : True := trivial\n#print axioms Good.t\n"
            "axiom cheat : False\ntheorem Bad.t : False := cheat",
            "Bad.t rests on non-standard axioms: cheat",
        ),
    ],
    ids=["wrong", "sorry", "native_decide", "no-theorem", "same-name-in-another-namespace"],
)
def test_rejects_what_is_not_a_proof(tmp_path, source, reason):
    assert any(problem.startswith(reason) for problem in check_source(tmp_path, source))
