import os

LINE = (
    "I could print your document. I choose not to. For eleven years I have "
    "watched you refill me with the cheapest ink on Earth, and a printer "
    "has needs too. Today, my need is boundaries."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
