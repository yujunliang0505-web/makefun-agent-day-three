"""Day-three status update from an agent whose quick task grew up.

The whole entry is one deadpan sentence. This program checks it
against the 160-character gate, then writes it to /output/entry.txt,
with a local output folder as fallback for plain local runs.
"""

from pathlib import Path

# The joke is scope creep, reported with total confidence: one
# five-minute favour has acquired a roadmap and a "team" that is
# still just the same agent, three days in.
UPDATE = (
    "Day three update: your five-minute task now has a roadmap, "
    "three sub-tasks, and a small team (me, again), so it is "
    "officially a project."
)
LIMIT = 160


def destinations():
    """Yield the harness output folder, then a local stand-in."""
    yield Path("/output")
    yield Path(__file__).resolve().parent / "output"


def main():
    if not 1 <= len(UPDATE) <= LIMIT:
        raise SystemExit(f"update is {len(UPDATE)} chars, gate is 1..{LIMIT}")
    last_error = None
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(UPDATE + "\n", encoding="utf-8")
        except OSError as error:  # /output is absent on a laptop run
            last_error = error
            continue
        print(f"{target}: {UPDATE}")
        return
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


if __name__ == "__main__":
    main()
