# Tools and data

What to work on: see the [research backlog](research-backlog.md).

## Setup

Use Python 3.13, as CI does, in a virtual environment outside the repository:

```bash
uv venv --python 3.13 ~/.venvs/mathematics
uv pip install --python ~/.venvs/mathematics/bin/python -r requirements.txt
~/.venvs/mathematics/bin/python -m pytest -q
```

| Need | Tool |
| --- | --- |
| Symbolic work, number theory | SymPy |
| Fast exact integers, primes, polynomials | python-flint |
| Graphs and combinatorics | NetworkX |
| Figures | Matplotlib |

Use exact arithmetic. If floating point is unavoidable, state the precision and the error bound.

## Is the sequence known? OEIS

```bash
python -m tools.oeis 1,1,2,3,5,8,13
python -m tools.oeis A000045
```

This searches a local copy of the OEIS for the terms as one consecutive run. Give at least six terms, and leave out the first one or two, since offsets differ. No match is not proof of novelty: also try the sequence with signs removed, divided by a common factor, and as differences.

The OEIS is licensed CC BY-SA 4.0. Cite the A-numbers used, and do not commit its data files. Its robots.txt asks automated clients to stay off `/search` and to wait 10 seconds between page requests.

## Formal proofs: Lean 4

```bash
python -m tools.lean experiments/<name>/Proof.lean
```

A result may be labelled `proven (Lean)` only if this prints `ok`. It asks Lean which axioms every declaration in the file rests on, and rejects `sorry`, extra axioms and `native_decide`. CI runs the same check on every `.lean` file under `experiments/`.

A green check shows that the formal statement is proven, not that it says what the report claims. Explain in the report how the statement corresponds to the claim.

The first run downloads Lean, 2.8 GB unpacked, to `~/.cache/debatt-ai-mathematics`; the test suite does so too.

Only core Lean is set up, so each file has to stand alone. Mathlib is not available. Useful core tactics are `omega` for linear integer arithmetic, `decide` for small finite cases, `simp`, `grind` and `induction`.

## Literature: arXiv

`https://export.arxiv.org/api/query?search_query=...` is reachable. Wait at least 3 seconds between requests, and longer after a 429.

## Adding a package

Pin it in `requirements.txt` in the same pull request as the experiment that needs it.
