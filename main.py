"""The End Is Nigh entry: writes the doomsday prediction to entry.txt."""
import os

# The entry is assembled from parts, one piece per edit.
PARTS = [
    "The world ends March 2, 2030,",
    "on 03/02/2030 — a date that reads the same backwards,",
    "so the universe flags reality as a duplicate",
    "and deletes the original.",
]

ENTRY = " ".join(PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
