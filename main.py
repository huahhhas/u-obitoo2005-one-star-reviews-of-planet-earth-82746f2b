"""One-Star Reviews of Planet Earth.

Writes one funny one-line 1-star review of planet Earth to /output/entry.txt.
Gate: UTF-8 text, 1-159 characters, not only whitespace.
"""

import os

ENTRY = (
    "One star. Gorgeous sunsets, but the landlord never fixes the gravity, "
    "the neighbours do fireworks at 3am, and checkout is literally death."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
