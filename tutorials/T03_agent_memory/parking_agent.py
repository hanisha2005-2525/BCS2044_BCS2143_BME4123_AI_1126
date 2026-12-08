"""T03: a parking-lot agent that remembers between runs.

The agent controls the sign at the car park entrance. Each time it runs it:

  1. reads one sensor reading (a JSON file in readings/),
  2. loads what it remembered from its last run,
  3. works out which bays changed,
  4. updates the sign,
  5. saves the new reading as its memory, then stops.

The model-based vacuum agent in T01 kept its memory in self.state, which is
lost when the program stops. This agent keeps its memory in a JSON file, so
the next run can still use it.

You complete load_memory, save_memory and diff. The rest is done for you.

Run it:   python tutorials/T03_agent_memory/parking_agent.py tutorials/T03_agent_memory/readings/run1.json
"""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent
MEMORY_FILE = HERE / "parking_memory.json"


def load_memory(path: Path) -> dict | None:
    """Return the snapshot saved on the last run, or None if there is no memory yet.

    A snapshot looks like the files in readings/:
        {"observed_at": "...", "bays": {"B1": "taken", "B2": "free", ...}}
    """
    # TODO: if the file at path does not exist, return None.
    #       Hint: Path objects have an .exists() method.
    # TODO: otherwise open it with `with open(path, encoding="utf-8") as f:`
    #       and return json.load(f).
    raise NotImplementedError("Complete load_memory")


def save_memory(path: Path, snapshot: dict) -> None:
    """Write the snapshot to path as JSON, replacing any earlier memory."""
    # TODO: open path for writing ("w", encoding="utf-8") with `with open`,
    #       then json.dump(snapshot, f, indent=2).
    raise NotImplementedError("Complete save_memory")


def diff(old: dict | None, new: dict) -> list[tuple[str, str | None, str]]:
    """Return the bays whose status changed since the last run.

    Each change is a tuple (bay, old_status, new_status), and the list is
    sorted by bay name, for example:
        [("B2", "free", "taken"), ("B5", "free", "taken")]

    Rules:
      - If old is None (first run), there is nothing to compare: return [].
      - Look at every bay in the NEW reading. Sensors always report every bay.
      - A bay that is not in the old reading counts as a change, with
        old_status None, for example ("B7", None, "free").
      - Do not change old or new.
    """
    # TODO: handle the first run (old is None).
    # TODO: get the two "bays" dictionaries.
    # TODO: loop over the bays in the new reading in sorted order and collect
    #       a tuple for each bay whose status differs. dict.get() returns None
    #       for a missing key.
    # TODO: return the list.
    raise NotImplementedError("Complete diff")


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def sign_text(snapshot: dict) -> str:
    """What the entrance sign shows: 'FULL', or the number of free bays."""
    free = sum(1 for status in snapshot["bays"].values() if status == "free")
    return "FULL" if free == 0 else f"{free} FREE"


def run(reading_path: Path, memory_path: Path = MEMORY_FILE) -> None:
    """One run of the agent: sense, remember, compare, act, save."""
    with open(reading_path, encoding="utf-8") as f:
        reading = json.load(f)                       # 1. sense
    print(f"Run at {reading['observed_at']}")

    memory = load_memory(memory_path)                # 2. remember
    if memory is None:
        print("No memory yet: this is my first run.")
    else:
        print(f"Last run was at {memory['observed_at']}")

    changes = diff(memory, reading)                  # 3. compare
    if changes:
        print("Changes since last run:")
        for bay, before, after in changes:
            print(f"  {bay}: {before} -> {after}")
    elif memory is not None:
        print("No changes since last run.")

    old_sign = sign_text(memory) if memory else None # 4. act
    new_sign = sign_text(reading)
    if new_sign == old_sign:
        print(f"Sign stays: {new_sign}")
    else:
        print(f"Sign set to: {new_sign}")

    save_memory(memory_path, reading)                # 5. save
    print("Memory saved.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the parking agent once.")
    parser.add_argument("reading", type=Path, help="a sensor reading, e.g. readings/run1.json")
    parser.add_argument("--memory", type=Path, default=MEMORY_FILE, help="where the agent keeps its memory")
    args = parser.parse_args()
    run(args.reading, args.memory)
