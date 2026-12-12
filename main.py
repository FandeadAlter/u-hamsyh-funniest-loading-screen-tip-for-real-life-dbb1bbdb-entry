"""Print one loading-screen tip for real life and write it to /output/entry.txt."""

import os

TIP = (
    "Tip: Keep that spare IKEA screw; discarding it "
    "is how you learn it was load-bearing."
)


def main() -> None:
    print(TIP)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TIP + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
