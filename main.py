import os

LINE = (
    "Dust the plastic plant you replaced me with. "
    "It never asks for water. "
    "Neither have I since August."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
