import os

TEXT = (
    "Dear colleague, heroically dodging the beep at 0:01 is understood. "
    "Kindly press Clear, so Dana's lunch needn't begin in your countdown. Thank you!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
