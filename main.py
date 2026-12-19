"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt (or to the path
given as the first command-line argument, for local testing).
"""

import os
import sys

# The rescue, in order: lift the clean rice away from the scorch,
# let its steam escape so the grains stay separate, then let a slice
# of bread draw off the burnt smell before serving.
STEPS = (
    "Off heat, don't stir: spoon pale top rice into a bowl, "
    "leaving crust and a layer above it.",
    "Spread thin, fluff with a fork; let steam escape 2 minutes "
    "for separate grains.",
    "Lay bread on top, cover 5 minutes to absorb burnt smell; "
    "toss it, serve like nothing happened.",
)


def render(steps):
    """Number the steps, one per line."""
    return "\n".join(
        f"{number}. {step}" for number, step in enumerate(steps, start=1)
    )


def check(text):
    """Hold the entry to the brief: three steps, short enough to judge."""
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) == 3, f"expected exactly 3 steps, got {len(lines)}"
    assert all(
        line.startswith(f"{number}. ")
        for number, line in enumerate(lines, start=1)
    ), "steps must be numbered 1 to 3 in order"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    return text


def main(argv):
    text = check(render(STEPS))
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
