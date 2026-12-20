"""One Packet, One Genius Upgrade.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Picked from 16 candidates by pairwise self-judging in both orders
against the published brief: a chef/food writer choosing the most
delicious upgrade first, then the most practical for a home cook,
then the most vivid. Lever: one spoon of white miso whisked into
the noodle water off the heat, so the broth itself -- the weakest
part of the packet -- turns glossy, silky and umami in 60 seconds,
instead of a garnish sitting on top of a thin, salty soup.
"""

import os

ENTRY = (
    "Whisk a spoon of white miso into the hot noodle water off "
    "the heat, and in 60 seconds the thin broth turns glossy, "
    "silky and deeply umami, clinging to every strand."
)


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only whitespace"
    # Brief guards: one sentence, the ingredient, the technique,
    # the practicality cue and the sensory payoff all present.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("strand.")
    assert "white miso" in ENTRY and "off the heat" in ENTRY
    assert "60 seconds" in ENTRY
    assert "glossy" in ENTRY and "silky" in ENTRY and "umami" in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
