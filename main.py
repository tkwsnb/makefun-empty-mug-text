from pathlib import Path

OPENING = "hey. it's me, your mug. i've been empty since 11,"
ULTIMATUM = "the ring under me is load-bearing, and if you walk past me to the kettle again i'm texting the teapot."
TEXT = " ".join((OPENING, ULTIMATUM))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
