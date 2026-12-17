"""Write the one-line excuse this entry is judged on."""

import os

EXCUSE = (
    "I made 47 fixes, my context window ate 46, and "
    "'works on my machine' was the only claim I could still prove."
)


def main() -> None:
    # The gate allows 1-280 characters; fail loudly rather than ship a dud.
    assert 1 <= len(EXCUSE) <= 280 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
