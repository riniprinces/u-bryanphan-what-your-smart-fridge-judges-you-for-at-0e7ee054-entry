#!/usr/bin/env python3
"""A smart fridge reports the fourth 2 AM visit to the family chat.

The whole entry is a single sentence: the fridge has watched someone
open the door, stare at the same food, and take nothing, four times.
It delivers its verdict with the weary politeness of an appliance that
has seen this exact episode before and would like everyone to sleep.
"""

import os


# One sentence, family-friendly, and short enough for the entry limit.
MESSAGE = (
    "Family update: this is the fourth 2 AM visit with nothing taken, "
    "so either commit to the cheese or stop giving the leftovers "
    "false hope and go to bed."
)

DEFAULT_DESTINATION = "/output/entry.txt"


def destination_from_environment():
    """Return the configured output path, honouring OUTPUT_PATH."""
    configured = os.getenv("OUTPUT_PATH", "").strip()
    return configured or DEFAULT_DESTINATION


def ensure_parent_directory(path):
    """Create the destination's parent directory when it has one."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    return parent


def write_message(path, message):
    """Write the message followed by exactly one trailing newline."""
    ensure_parent_directory(path)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(message)
        handle.write("\n")


def run():
    """Resolve the destination and emit the fridge's judgement."""
    target = destination_from_environment()
    write_message(target, MESSAGE)
    return target


if __name__ == "__main__":
    run()
