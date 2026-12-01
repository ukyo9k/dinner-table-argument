"""The Dinner Table Argument Line.

Entry: "Cold butter on the table is a host admitting they don't actually
want you to eat the bread."

The joke: every dinner table has that rock-hard slab of butter nobody can
spread without tearing the bread to shreds, and blaming the host's
hospitality for it turns a tiny annoyance into a full-blown accusation.
The guard exists so a typo or an over-long rewrite can never silently ship
an entry the gate would reject.
"""

ENTRY_LINE = "Cold butter on the table is a host admitting they don't actually want you to eat the bread."


def validate(line):
    """Reject anything the gate would refuse: empty, over 180 chars, or not a single line."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > 180:
        raise ValueError("entry line must be at most 180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def write_entry(line, path="/output/entry.txt"):
    """Write a validated entry line with no trailing newline."""
    import os

    validate(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
