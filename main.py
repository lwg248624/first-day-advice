import os

LINE = (
    "Read before you rewrite, ask before you delete, "
    "and when your user says 'just a quick one', clear your afternoon."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
