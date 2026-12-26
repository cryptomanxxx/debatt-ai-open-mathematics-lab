"""Look up integer sequences in a local copy of the OEIS.

    python -m tools.oeis 1,1,2,3,5,8,13
    python -m tools.oeis A000045

The OEIS asks robots not to use its search page, so this downloads the bulk files it
publishes instead (about 45 MB, cached outside the repository for a week).
"""

import argparse
import gzip
import re
import shutil
import sys
import time
import urllib.request
from pathlib import Path

CACHE = Path.home() / ".cache" / "debatt-ai-mathematics"
MAX_AGE = 7 * 24 * 3600


def lines(name):
    path = CACHE / name
    if not path.exists() or time.time() - path.stat().st_mtime > MAX_AGE:
        CACHE.mkdir(parents=True, exist_ok=True)
        partial = path.with_suffix(".part")
        # The OEIS refuses Python's default client name.
        request = urllib.request.Request(f"https://oeis.org/{name}", headers={"User-Agent": "python-oeis-bulk/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response, partial.open("wb") as file:
            shutil.copyfileobj(response, file)
        partial.replace(path)
    with gzip.open(path, "rt", encoding="utf-8") as file:
        yield from (line.rstrip("\n") for line in file if line.startswith("A"))


def matches(rows, terms):
    """Return the ids of the sequences that hold the terms as one consecutive run."""
    wanted = "," + ",".join(str(int(term)) for term in terms) + ","
    return [row[:7] for row in rows if wanted in row]


def names(ids):
    ids = set(ids)
    return {row[:7]: row[8:] for row in lines("names.gz") if row[:7] in ids}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query", help="comma-separated terms, or an A-number")
    # Without "--", argparse would read a query such as -1,1,-1 as an option.
    arguments = sys.argv[1:]
    query = parser.parse_args(["--", *arguments] if re.match(r"-\d", "".join(arguments[:1])) else arguments).query
    if re.fullmatch(r"A\d{6}", query):
        found = [query]
        print(next((row for row in lines("stripped.gz") if row.startswith(query)), f"{query} not found"))
    else:
        found = matches(lines("stripped.gz"), query.split(","))
        print(f"{len(found)} sequences contain these terms")
    for number, name in names(found[:20]).items():
        print(f"https://oeis.org/{number}  {name}")


if __name__ == "__main__":
    main()
