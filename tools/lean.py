"""Check that Lean files prove what they claim.

    python -m tools.lean experiments/<name>/Proof.lean

Lean itself accepts files that use `sorry`, extra axioms or `native_decide`. This compiles the
file, asks Lean which axioms every declaration in it rests on, and rejects all but the standard ones.
The first run downloads Lean (575 MB, 2.8 GB unpacked) to a cache outside the repository.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

import zstandard

VERSION = "4.33.0"
SHA256 = "4b3fb03c29a1e0a253fb1d11f9bae3725f19a0dc6fc09b3ea16d2c9df3349e2c"
URL = f"https://releases.lean-lang.org/lean4/v{VERSION}/lean-{VERSION}-linux.tar.zst"
CACHE = Path.home() / ".cache" / "debatt-ai-mathematics"
STANDARD_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}

# Prints one JSON line per declaration in Checked.lean: [name, [is it a theorem, its axioms]].
INSPECT = """import Lean
open Lean

instance : MonadEnv (StateM Environment) := ⟨get, modify⟩

def main (arguments : List String) : IO Unit := do
  initSearchPath arguments.head!
  let env ← importModules #[{ module := `Checked }] {}
  let some index := env.getModuleIdx? `Checked | throw <| IO.userError "module not found"
  for name in env.header.moduleData[index.toNat]!.constNames do
    let some constant := env.find? name | continue
    let axioms := (collectAxioms name : StateM Environment (Array Name)).run' env
    let isTheorem := constant matches .thmInfo _
    IO.println (toJson (name.toString, isTheorem, axioms.map (·.toString))).compress
"""


def install():
    home = CACHE / f"lean-{VERSION}-linux"
    done = home / ".complete"
    if not done.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        archive = CACHE / "lean.tar.zst"
        urllib.request.urlretrieve(URL, archive)
        with archive.open("rb") as file:
            if hashlib.file_digest(file, "sha256").hexdigest() != SHA256:
                raise RuntimeError("the Lean download does not match its checksum")
            file.seek(0)
            with tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(file), mode="r|") as tar:
                tar.extractall(CACHE, filter="tar")
        archive.unlink()
        done.touch()
    return home / "bin" / "lean"


def report(path):
    """Compile a file and return (error, {declaration: [is it a theorem, its axioms]})."""
    lean = install()
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(path, Path(folder, "Checked.lean"))
        Path(folder, "Inspect.lean").write_text(INSPECT, encoding="utf-8")

        def run(*arguments):
            return subprocess.run(
                [lean, *arguments], cwd=folder, env={**os.environ, "LEAN_PATH": folder},
                capture_output=True, text=True, timeout=900,
            )

        compiled = run("-o", "Checked.olean", "Checked.lean")
        if compiled.returncode:
            return compiled.stdout + compiled.stderr, {}
        inspected = run("--run", "Inspect.lean", str(lean.parent.parent))
        if inspected.returncode:
            raise RuntimeError(f"could not inspect {path}:\n{inspected.stdout}{inspected.stderr}")
        return None, dict(map(json.loads, inspected.stdout.splitlines()))


def problems(error, declarations):
    if error is not None:
        return [f"Lean failed:\n{error}"]
    found = []
    if not any(is_theorem for is_theorem, _ in declarations.values()):
        found.append("no theorem found")
    for name, (_, axioms) in sorted(declarations.items()):
        if "sorryAx" in axioms:
            found.append(f"{name} uses sorry")
        if extra := set(axioms) - STANDARD_AXIOMS - {"sorryAx"}:
            found.append(f"{name} rests on non-standard axioms: {', '.join(sorted(extra))}")
    return found


def check(path):
    return problems(*report(path))


def main():
    failed = False
    for path in sys.argv[1:] or sys.exit(__doc__):
        found = check(path)
        failed |= bool(found)
        print(f"{path}: {'; '.join(found) or 'ok'}")
    sys.exit(failed)


if __name__ == "__main__":
    main()
