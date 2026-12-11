"""Entry for make.fun bounty: Your Session Has Expired.

Writes one line -- the 'your session has expired, please log in
again' notice, rewritten as funny and as painful as possible -- to
/output/entry.txt (the harness output directory), as the bounty
rules require. No dependencies, no network, deterministic.
"""

import os

LINE = (
    "Your session has expired. That essay you wrote at 2 a.m.? "
    "It never existed. Log in again and pretend it didn't hurt."
)
# Three beats, in order: the announcement, the specific loss
# (an essay written at 2 a.m.), then the denial. Comic timing
# first, then originality and economy of words -- as the judge
# weighs them. No profanity, no politics.


def output_dir() -> str:
    """Resolve the harness output directory, with a local fallback."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: keeps the file exactly one line of
    # 116 characters, well under the 199-character limit.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
