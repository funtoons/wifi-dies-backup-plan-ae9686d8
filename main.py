"""Write the one-sentence entry for the Wi-Fi backup-plan bounty."""

import os

LINE = (
    "When the Wi-Fi dies, I read the router's 214-page manual out loud "
    "from page one, because by page nine it always comes back just to "
    "make me stop."
)


def main() -> None:
    # Gate: one sentence, 1-240 characters, no links or references.
    assert 1 <= len(LINE) <= 240
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
