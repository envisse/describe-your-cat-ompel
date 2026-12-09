"""Entry for make.fun's "Describe Your Cat in One Line": writes one line about Ompel."""
import os

LINE = (
    "Ompel: a chonky tuxedo cat in full formal wear who skips every gala "
    "to drill his whole head into your armpit and fall asleep there, "
    "like it's the only warm burrow left on Earth."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
