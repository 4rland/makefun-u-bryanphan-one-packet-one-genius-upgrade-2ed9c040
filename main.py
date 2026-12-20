#!/usr/bin/env python3
"""Write the single entry sentence for One Packet, One Genius Upgrade."""

import os

SENTENCE = (
    "Stir a spoonful of white miso into the steaming broth and thin soup "
    "turns silky, deeply savoury and faintly sweet, coating each springy "
    "strand like slow-simmered restaurant ramen."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
    except OSError:
        pass
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
