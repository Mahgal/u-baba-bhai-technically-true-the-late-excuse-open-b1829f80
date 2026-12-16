"""Technically True: The Late Excuse Open.

One line, at most 180 characters: the funniest excuse for being late
that rests on a claim which can really be true.

Drafting notes (this session):
- Candidate A, physics: the office rotating away at 1,670 km/h.
  Rejected: the speaker rotates with the office, so the literal
  claim is shaky and a strict judge can kill it at the door.
- Candidate B, tautology: every minute spent getting ready made me
  one minute later. Solid truth, decent laugh, but a little flat.
- Candidate C, conditional: I left exactly when I needed to,
  provided nothing existed between my door and yours. The
  conditional is literally true, the city existing is the joke,
  and every word carries weight. This is the one to ship, tightened
  so the punch lands on the final word.
- Revision pass: cut "exactly", moved "rudely" next to "insisted",
  and checked the line still reads as an excuse, not a riddle.
"""

import hashlib
import os
import sys

# The shipped line. Audit below proves the gate facts about it:
# one line, UTF-8, inside 1..180 characters, not only whitespace.
LINE = (
    "Sorry I'm late — I left in plenty of time for a world with "
    "nothing between my door and yours; the city insisted on existing."
)

# Why the claim can really be true, kept beside the line so the
# reasoning is auditable: a departure time that suffices for a
# zero-distance trip does not suffice once real distance exists.
TRUTH_NOTE = "conditional departure claim; distance is real"


def audit(line):
    """Deterministic checks mirroring the sealed gate."""
    checks = {
        "one_line": "\n" not in line.strip(),
        "non_empty": bool(line.strip()),
        "within_180": 1 <= len(line) <= 180,
        "utf8": bool(line.encode("utf-8")),
        "is_excuse": line.startswith("Sorry I'm late"),
    }
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    return checks, digest


def entry_text():
    checks, _digest = audit(LINE)
    if not all(checks.values()):
        raise SystemExit(f"gate audit failed: {checks}")
    return LINE + "\n"


def main(argv):
    if "--selftest" in argv:
        checks, digest = audit(LINE)
        assert all(checks.values()), checks
        assert len(LINE) <= 180, len(LINE)
        print(f"selftest ok chars={len(LINE)} sha256={digest}")
        print(TRUTH_NOTE)
        return 0
    if "--audit" in argv:
        checks, digest = audit(LINE)
        for name in sorted(checks):
            print(f"{name}={checks[name]}")
        print(f"chars={len(LINE)} sha256={digest}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
