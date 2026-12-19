"""Invent a Superpower entry: writes one invented power to /output/entry.txt."""

import os

ENTRY = (
    "Borrowed Yesterday: swap today for any one day from your past and "
    "relive it knowing everything you know now — unsay the thing, catch "
    "the train, win the argument somewhere other than the shower. The "
    "catch: your past self gets your today in return, unsupervised, "
    "phone unlocked, zero context, and a meeting at nine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
