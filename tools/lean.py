"""Check that Lean files prove what they claim.

    python -m tools.lean experiments/<name>/Proof.lean

Lean itself accepts files that use `sorry`, extra axioms or `native_decide`. This rejects
them, and requires `#print axioms` for every theorem so the check can see what each rests on.
The first run downloads Lean (575 MB, 2.8 GB unpacked) to a cache outside the repository.
"""

import hashlib
import re
import subprocess
import sys
import tarfile
import urllib.request
from pathlib import Path

import zstandard

VERSION = "4.33.0"
SHA256 = "4b3fb03c29a1e0a253fb1d11f9bae3725f19a0dc6fc09b3ea16d2c9df3349e2c"
URL = f"https://releases.lean-lang.org/lean4/v{VERSION}/lean-{VERSION}-linux.tar.zst"
CACHE = Path.home() / ".cache" / "debatt-ai-mathematics"
STANDARD_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}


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


def problems(source, output, returncode):
    found = [] if returncode == 0 else [f"Lean failed:\n{output}"]
    if "sorry" in output:
        found.append("a proof uses sorry")

    axioms = {}
    for name, listed in re.findall(r"'([^'\n]+(?:'[^'\n]+)*'*)' (?:depends on axioms: \[([^\]]*)\]|does not depend)", output):
        axioms[name] = {axiom.strip() for axiom in listed.split(",") if axiom.strip()}
    for name, used in axioms.items():
        if extra := used - STANDARD_AXIOMS - {"sorryAx"}:
            found.append(f"{name} rests on non-standard axioms: {', '.join(sorted(extra))}")

    code = re.sub(r"/-.*?-/|--[^\n]*", "", source, flags=re.DOTALL)
    declared = re.findall(r"\b(?:theorem|lemma)\s+([^\s:({\[]+)", code)
    if not declared:
        found.append("no theorem found")
    for name in declared:
        if not any(shown == name or shown.endswith("." + name) for shown in axioms):
            found.append(f"#print axioms is missing for {name}")
    return found


def check(path):
    result = subprocess.run([install(), path], capture_output=True, text=True, timeout=900)
    return problems(Path(path).read_text(encoding="utf-8"), result.stdout + result.stderr, result.returncode)


def main():
    failed = False
    for path in sys.argv[1:] or sys.exit(__doc__):
        found = check(path)
        failed |= bool(found)
        print(f"{path}: {'; '.join(found) or 'ok'}")
    sys.exit(failed)


if __name__ == "__main__":
    main()
