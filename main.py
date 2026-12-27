#!/usr/bin/env python3
import os

ENTRY = "I dropped at 99% because the last megabyte was premium content and your free trial of patience has expired."
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main():
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry exceeds {MAX_CHARS} characters")

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != ENTRY.encode("utf-8"):
            raise SystemExit("output verification failed")


if __name__ == "__main__":
    main()
