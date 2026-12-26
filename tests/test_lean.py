from pathlib import Path

import pytest

from tools.lean import check, problems

EXPERIMENTS = Path(__file__).resolve().parent.parent / "experiments"
SOURCE = "theorem t : 1 + 1 = 2 := by decide\n#print axioms t\n"


@pytest.mark.parametrize("path", sorted(EXPERIMENTS.rglob("*.lean")), ids=str)
def test_every_proof_in_the_repository(path):
    assert check(path) == []


@pytest.mark.parametrize(
    "output",
    [
        "'t' does not depend on any axioms",
        "'Lab.t' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]",
    ],
)
def test_accepts_standard_axioms(output):
    assert problems(SOURCE, output, 0) == []


@pytest.mark.parametrize(
    "output, returncode, reason",
    [
        ("error: type mismatch", 1, "Lean failed"),
        ("warning: declaration uses `sorry`\n't' depends on axioms: [sorryAx]", 0, "sorry"),
        ("'t' depends on axioms: [t._native.native_decide.ax_1_1]", 0, "non-standard axioms"),
        ("", 0, "#print axioms is missing for t"),
    ],
)
def test_rejects_what_is_not_a_proof(output, returncode, reason):
    assert any(reason in problem for problem in problems(SOURCE, output, returncode))


def test_every_theorem_must_be_covered():
    source = SOURCE + "/- theorem old -/\n-- theorem older\ntheorem u : True := trivial\n"
    assert problems(source, "'t' does not depend on any axioms", 0) == ["#print axioms is missing for u"]
