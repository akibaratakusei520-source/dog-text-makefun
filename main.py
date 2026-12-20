"""Funniest text your dog would send you."""
import os

LINE = (
    "human. the bowl is empty, the squirrel is unionizing, and I have eaten "
    "exactly one (1) of your socks. come home, we need to talk treats."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
