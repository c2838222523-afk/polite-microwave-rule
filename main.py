import os

TEXT = (
    "Please press Clear if you rescue your lunch at 0:01, "
    "so the next person does not inherit your countdown. Thank you very much!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
