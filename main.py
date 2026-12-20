"""Write a one-line out-of-office auto-reply to /output/entry.txt."""

import os

LINE = (
    "I'm out of office until Monday, somewhere with no signal and "
    "excellent gas-station sandwiches; for urgent matters, please try again "
    "with less urgency."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
