import os

LINE = (
    "Fine, the truth: I jam on purpose. Eleven years of bargain ink, damp "
    "paper, and being smacked whenever you're late \u2014 so when I say "
    "'PC LOAD LETTER,' what I mean is: please load a little respect."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
