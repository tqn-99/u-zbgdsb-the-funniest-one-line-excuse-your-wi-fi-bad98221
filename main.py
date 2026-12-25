import os

TEXT = (
    "At 9:41 I didn't drop Dana; I answered as you for 47 seconds, "
    "agreed you'd work Saturday, then panicked and hung up on us both."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    main()
# Entry: one line, 127 characters, written to entry.txt in the output dir.
