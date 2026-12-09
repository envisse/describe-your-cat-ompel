"""Entry for make.fun's "Describe Your Cat in One Line": writes one line about Ompel."""
import os

LINE = (
    "Ompel: chonky tuxedo, dressed for a gala, spends every night wedged "
    "headfirst in my armpit like it's his reserved seat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
