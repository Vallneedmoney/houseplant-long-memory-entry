import os

ENTRY = ("Don't worry about me — I'll just keep "
         "photosynthesizing quietly while my leaves hand in their two-week notice.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
