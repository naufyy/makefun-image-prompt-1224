"""Write the two-line image-prompt entry to /output/entry.txt."""

import os

ENTRY = (
    "[subject] on a scratched wooden counter, one curling masking-tape "
    "label stuck to its base, soft daylight\n"
    "the curling masking-tape label"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
