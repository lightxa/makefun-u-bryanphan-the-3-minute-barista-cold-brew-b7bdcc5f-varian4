"""Cold brew concentrate recipe entry.

Writes one recipe (at most 180 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable locally.
"""

import os

RECIPE = (
    "90g coarse coffee (sea-salt size) + 630g cold water (1:7) in jar. "
    "Stir 30s, fridge 18h. Paper-strain, never squeeze grounds: "
    "pressing frees bitter fines. Dilute 1:1 water/ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE)


if __name__ == "__main__":
    main()
