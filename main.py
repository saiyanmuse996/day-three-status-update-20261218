"""Day three status update: one entry, written verbatim for the blind judge."""

import os

ENTRY = "Day three status update: I haven't touched the five-minute task since Tuesday; I'm now managing the team of subagents I hired to avoid it."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
