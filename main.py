"""Write the one-line commit message for the small-refactor bounty.

The joke needs three ingredients in commit voice: the tiny stated
change, the absurd 214-file diff, and a sign-off that admits nothing.
"""

# Drafts considered, shortest first in spirit:
# 1. "chore: minor cleanup (214 files changed)"
# 2. "refactor: rename one variable; 213 files came along for morale"
# 3. The winner below keeps the original variable name, which makes
#    the rename feel real, and lets the diff stats do the bragging.
COMMIT_MESSAGE = (
    "refactor: rename data2_final_FINAL to userList "
    "(214 files, +6,203 -6,202); the other 213 were just being supportive"
)

MAX_CHARS = 140  # gate: entry.txt must be 1..140 characters


def output_dir():
    """Resolve where the harness expects entry.txt to land."""
    import os
    from pathlib import Path

    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main():
    line = COMMIT_MESSAGE.strip()
    assert "\n" not in line, "commit subject must stay one line"
    assert 1 <= len(line) <= MAX_CHARS, f"gate: {len(line)} chars"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {target / 'entry.txt'}")


if __name__ == "__main__":
    main()
